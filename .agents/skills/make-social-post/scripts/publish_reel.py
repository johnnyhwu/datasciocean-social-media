"""將外部 Short（handoff.json）透過官方 API 發布到 IG Reels 與 Threads Video。

設計目標：
- 零新增 submodule：只接收外部傳入的 handoff.json 路徑（由 datasciocean-video 產出）。
- 憑證與日誌集中：複用本 repo 的 .env（IG_* / THREADS_*）與 state/*-publish-log.jsonl。
- 影片不進 git：透過公開中轉 repo（預設 johnnyhwu/datasciocean-video-staging）的 GitHub Release
  暫時託管 MP4 取得公開 HTTPS URL，發布完成（或異常中斷）後立即刪除該 Release 與 tag。
- 預設 dry-run：只有明確加 --confirm 才執行上傳暫存與正式發文。

用法：
    uv run python .agents/skills/make-social-post/scripts/publish_reel.py \\
        --handoff /abs/path/to/videos/<id>/short/handoff.json [--platform all|ig|threads] [--confirm]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cardlib as W  # noqa: E402
import ig_api  # noqa: E402
import publish_common as pc  # noqa: E402
import threads_api  # noqa: E402

DEFAULT_STAGING_REPO = "johnnyhwu/datasciocean-video-staging"
IG_LOG = W.ROOT / "state" / "ig-publish-log.jsonl"
THREADS_LOG = W.ROOT / "state" / "threads-publish-log.jsonl"
MAX_VIDEO_MB = 300


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def append_jsonl(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def already_published(log_path: Path, video_id: str) -> dict | None:
    for rec in load_jsonl(log_path):
        if rec.get("kind") in ("reel", "short_video") and rec.get("video_id") == video_id and rec.get("permalink"):
            return rec
    return None


def resolve_mp4(handoff_path: Path, mp4_field: str) -> Path:
    p = Path(mp4_field)
    if p.is_absolute():
        return p
    # handoff.json 位於 <video-repo>/videos/<id>/short/handoff.json，mp4_path 常相對於 <video-repo> 根目錄
    video_repo_root = handoff_path.resolve().parents[3]
    cand = video_repo_root / p
    if cand.exists():
        return cand
    return (handoff_path.parent / p).resolve()


def stage_mp4(mp4: Path, staging_repo: str, tag: str) -> str:
    """用 gh release 建立暫存 release 並上傳 MP4，回傳公開直連下載網址。"""
    cmd = [
        "gh", "release", "create", tag, str(mp4),
        "--repo", staging_repo,
        "--title", f"staging {tag}",
        "--notes", "Temporary Short MP4 for IG Reels / Threads API ingest (auto-cleaned).",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gh release create 失敗：{res.stderr.strip() or res.stdout.strip()}")
    return f"https://github.com/{staging_repo}/releases/download/{quote(tag)}/{quote(mp4.name)}"


def cleanup_stage(staging_repo: str, tag: str) -> str | None:
    """刪除暫存 release 與遠端 tag。回傳錯誤訊息或 None（成功）。"""
    cmd = [
        "gh", "release", "delete", tag,
        "--repo", staging_repo,
        "--yes", "--cleanup-tag",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return res.stderr.strip() or res.stdout.strip()
    return None


def validate_handoff(handoff_path: Path, platforms: set[str]) -> tuple[dict, Path, list[str], list[str]]:
    problems: list[str] = []
    warnings: list[str] = []
    if not handoff_path.exists():
        return {}, Path(), [f"找不到 handoff 檔案：{handoff_path}"], warnings
    data = json.loads(handoff_path.read_text(encoding="utf-8"))
    vid = data.get("video_id", "")
    if not vid:
        problems.append("handoff.json 缺少 video_id")
    mp4_raw = data.get("mp4_path", "")
    mp4 = resolve_mp4(handoff_path, mp4_raw) if mp4_raw else Path()
    if not mp4_raw or not mp4.exists():
        problems.append(f"找不到 MP4 檔案：{mp4}")
    else:
        size_mb = mp4.stat().st_size / 1048576
        if size_mb > MAX_VIDEO_MB:
            problems.append(f"MP4 檔案過大（{size_mb:.1f} MB > {MAX_VIDEO_MB} MB）")
    dur = data.get("duration_sec")
    if isinstance(dur, (int, float)) and dur > 60:
        warnings.append(f"影片長度 {dur:.1f} 秒超過 60 秒，可能影響完播率或平台限制")

    if "ig" in platforms:
        if not data.get("ig_caption"):
            problems.append("缺少 ig_caption")
        elif vid:
            import utm as UTM
            data["ig_caption"] = UTM.tag_text_urls(
                data["ig_caption"], source="instagram", medium="reel_caption", campaign=vid
            )
        prev = already_published(IG_LOG, vid)
        if prev:
            problems.append(f"IG Reels 已發布過 {vid}：{prev.get('permalink')}")
    if "threads" in platforms:
        import utm as UTM
        t_text = data.get("threads_text", "")
        if t_text and vid:
            t_text = UTM.tag_text_urls(t_text, source="threads", medium="post", campaign=vid)
            data["threads_text"] = t_text
        if not t_text:
            problems.append("缺少 threads_text")
        elif len(t_text) > threads_api.TEXT_MAX:
            problems.append(f"threads_text 超過 {threads_api.TEXT_MAX} 字（目前 {len(t_text)}）")
        r_text = data.get("threads_reply_text", "")
        if r_text and vid:
            r_text = UTM.tag_text_urls(r_text, source="threads", medium="video_reply", campaign=vid)
            data["threads_reply_text"] = r_text
        if r_text and len(r_text) > threads_api.TEXT_MAX:
            problems.append(f"threads_reply_text 超過 {threads_api.TEXT_MAX} 字（目前 {len(r_text)}）")
        prev = already_published(THREADS_LOG, vid)
        if prev:
            problems.append(f"Threads Video 已發布過 {vid}：{prev.get('permalink')}")
    return data, mp4, problems, warnings


def main() -> None:
    ap = argparse.ArgumentParser(description="Publish Short MP4 to IG Reels and/or Threads Video")
    ap.add_argument("--handoff", required=True, help="handoff.json 路徑")
    ap.add_argument("--platform", choices=["all", "ig", "threads"], default="all")
    ap.add_argument("--staging-repo", default=DEFAULT_STAGING_REPO)
    ap.add_argument("--confirm", action="store_true", help="真的上傳暫存並發布（預設為 dry-run）")
    a = ap.parse_args()

    handoff_path = Path(a.handoff).expanduser().resolve()
    platforms = {"ig", "threads"} if a.platform == "all" else {a.platform}
    data, mp4, problems, warnings = validate_handoff(handoff_path, platforms)

    env = pc.load_env()
    if "ig" in platforms and (not env.get("IG_ACCESS_TOKEN") or not env.get("IG_USER_ID")):
        problems.append("缺少 IG_ACCESS_TOKEN 或 IG_USER_ID（請檢查 .env）")
    if "threads" in platforms and not env.get("THREADS_ACCESS_TOKEN"):
        problems.append("缺少 THREADS_ACCESS_TOKEN（請檢查 .env）")

    import utm as UTM
    utm_urls = sorted(set(
        UTM.URL_RE.findall(
            "\n".join(filter(None, [data.get("ig_caption"), data.get("threads_text"), data.get("threads_reply_text")]))
        )
    ))

    summary = {
        "mode": "CONFIRM" if a.confirm else "DRY-RUN",
        "video_id": data.get("video_id"),
        "mp4": str(mp4),
        "mp4_mb": round(mp4.stat().st_size / 1048576, 2) if mp4.exists() else None,
        "platforms": sorted(platforms),
        "staging_repo": a.staging_repo,
        "ig_caption_preview": (data.get("ig_caption") or "")[:160],
        "threads_text_preview": (data.get("threads_text") or "")[:160],
        "threads_reply_preview": data.get("threads_reply_text") or "",
        "utm_urls": utm_urls,
        "warnings": warnings,
        "problems": problems,
    }

    if problems or not a.confirm:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        sys.exit(1 if problems else 0)

    vid = data["video_id"]
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    tag = f"tmp-{vid}-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d%H%M%S')}"
    results: dict = {"video_id": vid, "staging_tag": tag, "published": {}, "warnings": warnings}

    video_url = stage_mp4(mp4, a.staging_repo, tag)
    results["staging_url"] = video_url
    try:
        if "ig" in platforms:
            ig = ig_api.IGClient(env["IG_ACCESS_TOKEN"], env["IG_USER_ID"])
            results["warnings"].extend(pc.ensure_token_fresh(ig, env))
            cid = ig.create_reel_container(video_url=video_url, caption=data["ig_caption"], share_to_feed=True)
            ig.wait_finished(cid, interval=20, max_attempts=18)
            mid = ig.publish(cid)
            info = ig.media_info(mid)
            rec = {
                "at": now_iso,
                "kind": "reel",
                "video_id": vid,
                "media_id": mid,
                "permalink": info.get("permalink", ""),
                "timestamp": info.get("timestamp", ""),
            }
            append_jsonl(IG_LOG, rec)
            results["published"]["ig"] = rec

        if "threads" in platforms:
            th = threads_api.ThreadsClient(env["THREADS_ACCESS_TOKEN"], env.get("THREADS_USER_ID"))
            results["warnings"].extend(
                pc.ensure_token_fresh(th, env, token_key="THREADS_ACCESS_TOKEN", ts_key="THREADS_TOKEN_REFRESHED_AT")
            )
            cid = th.create_post(media_type="VIDEO", text=data["threads_text"], video_url=video_url)
            th.wait_ready(cid, initial_wait=30, interval=15, max_attempts=16)
            mid = th.publish(cid)
            info = th.media_info(mid)
            reply_id = None
            if data.get("threads_reply_text"):
                rcid = th.create_post(media_type="TEXT", text=data["threads_reply_text"], reply_to_id=mid)
                th.wait_ready(rcid, initial_wait=10, interval=5, max_attempts=6)
                reply_id = th.publish(rcid)
            rec = {
                "at": now_iso,
                "kind": "short_video",
                "video_id": vid,
                "media_id": mid,
                "reply_id": reply_id,
                "permalink": info.get("permalink", ""),
                "timestamp": info.get("timestamp", ""),
            }
            append_jsonl(THREADS_LOG, rec)
            results["published"]["threads"] = rec
    finally:
        cleanup_err = cleanup_stage(a.staging_repo, tag)
        results["staging_cleaned"] = cleanup_err is None
        if cleanup_err:
            results["warnings"].append(f"暫存 Release 清理失敗（請手動刪除 {a.staging_repo} tag {tag}）：{cleanup_err}")

    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

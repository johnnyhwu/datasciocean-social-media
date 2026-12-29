"""將外部 Short（handoff.json）透過官方 API 發布到 IG Reels 與 Threads Video。

設計目標：
- 零新增 submodule：只接收外部傳入的 handoff.json 路徑（由 datasciocean-video 產出，契約見根目錄 docs/contracts.md 契約 2）。
- 憑證與日誌集中：複用本 repo 的 .env（IG_* / THREADS_*）與 state/*-publish-log.jsonl。
- 影片不進 git：透過公開中轉 repo（預設 johnnyhwu/datasciocean-video-staging）的 GitHub Release
  暫時託管 MP4 取得公開 HTTPS URL，發布完成（或異常中斷）後立即刪除該 Release 與 tag。
- 預設 dry-run：只有明確加 --confirm 才執行上傳暫存與正式發文；dry-run 印出要送出的完整文字。
- IG Reels 發布後自動留第一則留言（Short 片尾口播說「連結放在留言區」）：文字優先用 handoff 的
  ig_comment_text，沒有就由 long_video_url 或 threads_reply_text 組出。留言失敗（例如缺
  instagram_business_manage_comments 權限）只記 warning，不影響已成功的 Reel。
- 試用 Reel（--trial，預設關閉）：只給非追蹤者看，用來測影片開頭。一次只發 IG（要加 --platform ig）。
- 已發出的 Reel 補留言：--backfill-ig-comment（同樣預設 dry-run）。

流程與規則：references/reel-publish.md。

用法：
    uv run python .agents/skills/make-social-post/scripts/publish_reel.py \\
        --handoff /abs/path/to/videos/<id>/short/handoff.json [--platform all|ig|threads] [--no-ig-comment] [--confirm]
    uv run python .agents/skills/make-social-post/scripts/publish_reel.py \\
        --handoff /abs/path/to/videos/<id>/short/handoff.json --backfill-ig-comment [--confirm]
    uv run python .agents/skills/make-social-post/scripts/publish_reel.py \\
        --handoff /abs/path/to/videos/<id>/short/handoff.json --platform ig --trial [SS_PERFORMANCE|MANUAL] [--confirm]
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
import utm as UTM  # noqa: E402

DEFAULT_STAGING_REPO = "johnnyhwu/datasciocean-video-staging"
IG_LOG = W.ROOT / "state" / "ig-publish-log.jsonl"
THREADS_LOG = W.ROOT / "state" / "threads-publish-log.jsonl"
MAX_VIDEO_MB = 300
IG_CAPTION_MAX = 2200
IG_COMMENT_MAX = 2200
DEFAULT_COMMENT_PREFIX = "完整動畫解說看這裡："


# ---------------------------------------------------------------- 紀錄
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
        if rec.get("kind") in ("reel", "short_video") and rec.get("video_id") == video_id and (rec.get("permalink") or rec.get("media_id")):
            return rec
    return None


def ig_comment_done(video_id: str) -> str | None:
    """這支 Reel 已經留過第一則留言了嗎？回傳 comment id 或 None。"""
    for rec in load_jsonl(IG_LOG):
        if rec.get("video_id") != video_id:
            continue
        if rec.get("kind") == "reel" and rec.get("comment_id"):
            return rec["comment_id"]
        if rec.get("kind") == "reel_comment" and rec.get("comment_id"):
            return rec["comment_id"]
    return None


# ---------------------------------------------------------------- 暫存託管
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


# ---------------------------------------------------------------- 文字
def build_ig_comment(data: dict) -> str:
    """IG 第一則留言：ig_comment_text ＞ long_video_url ＞ threads_reply_text。都沒有回傳空字串。"""
    text = (data.get("ig_comment_text") or "").strip()
    if text:
        return text
    url = (data.get("long_video_url") or "").strip()
    if url:
        return f"{DEFAULT_COMMENT_PREFIX}\n{url}"
    return (data.get("threads_reply_text") or "").strip()


def load_handoff(handoff_path: Path) -> tuple[dict, list[str]]:
    if not handoff_path.exists():
        return {}, [f"找不到 handoff 檔案：{handoff_path}"]
    try:
        return json.loads(handoff_path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as e:
        return {}, [f"handoff.json 不是合法 JSON：{e}"]


def validate_handoff(handoff_path: Path, platforms: set[str], ig_comment: bool = True
                     ) -> tuple[dict, Path, list[str], list[str]]:
    warnings: list[str] = []
    data, problems = load_handoff(handoff_path)
    if problems:
        return data, Path(), problems, warnings
    vid = data.get("video_id", "")
    if not vid:
        problems.append("handoff.json 缺少 video_id")
    mp4_raw = data.get("mp4_path", "")
    mp4 = resolve_mp4(handoff_path, mp4_raw) if mp4_raw else Path()
    if not mp4_raw or not mp4.exists():
        problems.append(f"找不到 MP4 檔案：{mp4}")
    else:
        if mp4.name != "short-social.mp4":
            warnings.append(f"MP4 檔名是 {mp4.name}，契約 2 要求送無 YouTube 箭頭片尾的 short-social.mp4")
        size_mb = mp4.stat().st_size / 1048576
        if size_mb > MAX_VIDEO_MB:
            problems.append(f"MP4 檔案過大（{size_mb:.1f} MB > {MAX_VIDEO_MB} MB）")
    dur = data.get("duration_sec")
    if isinstance(dur, (int, float)) and dur > 60:
        warnings.append(f"影片長度 {dur:.1f} 秒超過 60 秒，可能影響完播率或平台限制")

    raw = dict(data)          # 留言文案由原始欄位組（UTM 依各自平台另外附加）
    data["ig_comment_text"] = ""
    if "ig" in platforms:
        cap = data.get("ig_caption") or ""
        if not cap:
            problems.append("缺少 ig_caption")
        else:
            if vid:
                cap = UTM.tag_text_urls(cap, source="instagram", medium="reel_caption", campaign=vid)
            data["ig_caption"] = cap
            if len(cap) > IG_CAPTION_MAX:
                problems.append(f"ig_caption 超過 {IG_CAPTION_MAX} 字（目前 {len(cap)}）")
        prev = already_published(IG_LOG, vid) if vid else None
        if prev:
            problems.append(f"IG Reels 已發布過 {vid}：{prev.get('permalink')}")
        if ig_comment:
            comment = build_ig_comment(raw)
            if comment and vid:
                comment = UTM.tag_text_urls(comment, source="instagram", medium="reply", campaign=vid)
            data["ig_comment_text"] = comment
            if not comment:
                warnings.append("沒有 ig_comment_text、long_video_url 或 threads_reply_text，IG Reels 不會留第一則留言")
            elif len(comment) > IG_COMMENT_MAX:
                problems.append(f"IG 留言超過 {IG_COMMENT_MAX} 字（目前 {len(comment)}）")
    if "threads" in platforms:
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
        prev = already_published(THREADS_LOG, vid) if vid else None
        if prev:
            problems.append(f"Threads Video 已發布過 {vid}：{prev.get('permalink')}")
    return data, mp4, problems, warnings


# ---------------------------------------------------------------- 客戶端（測試會替換）
def make_ig_client(env: dict) -> ig_api.IGClient:
    return ig_api.IGClient(env["IG_ACCESS_TOKEN"], env["IG_USER_ID"])


def make_threads_client(env: dict) -> threads_api.ThreadsClient:
    return threads_api.ThreadsClient(env["THREADS_ACCESS_TOKEN"], env.get("THREADS_USER_ID"))


def env_problems(env: dict, platforms: set[str]) -> list[str]:
    out = []
    if "ig" in platforms and (not env.get("IG_ACCESS_TOKEN") or not env.get("IG_USER_ID")):
        out.append("缺少 IG_ACCESS_TOKEN 或 IG_USER_ID（請檢查 .env）")
    if "threads" in platforms and not env.get("THREADS_ACCESS_TOKEN"):
        out.append("缺少 THREADS_ACCESS_TOKEN（請檢查 .env）")
    return out


def post_ig_comment(ig, media_id: str, message: str) -> tuple[str | None, str | None]:
    """留言；回傳 (comment_id, 錯誤訊息)。失敗不丟例外，讓已成功的 Reel 不受影響。"""
    try:
        return ig.create_comment(media_id, message), None
    except ig_api.IGError as e:
        hint = "（可能缺 instagram_business_manage_comments 權限：重新產生 token 時勾選）" if e.code in (10, 200, 3) else ""
        return None, f"IG 第一則留言失敗{hint}：{e}"
    except Exception as e:   # 網路等非預期錯誤也不可中斷
        return None, f"IG 第一則留言失敗：{type(e).__name__}: {e}"


TRIAL_NOTES = {
    "SS_PERFORMANCE": "試用 Reel：先只給非追蹤者看；表現好時平台會自動轉成一般 Reel 給追蹤者看，不會再問一次",
    "MANUAL": "試用 Reel：只給非追蹤者看；要給追蹤者看，由人在 IG app 手動轉",
}


def trial_error(e: ig_api.IGError, publishing: bool, token: str) -> str:
    """試用 Reel 失敗時的說明。絕不自動改發一般 Reel：那會直接推給追蹤者。"""
    if publishing:
        what = "送出發佈時失敗，不能確定有沒有發出去：先到 IG 帳號看，確認沒有才重跑"
    else:
        what = "沒有發出。常見方向：帳號可能不能用試用 Reels（官方 API 頁沒寫資格），或 IG_API_VERSION 太舊不認得 trial_params；程式不會改發成一般 Reel"
    return ig_api.scrub(f"試用 Reel 失敗，{what}｜{e}｜{e.hint()}".rstrip("｜"), token)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


# ---------------------------------------------------------------- 補留言
def backfill_ig_comment(handoff_path: Path, confirm: bool, env: dict) -> int:
    data, problems = load_handoff(handoff_path)
    warnings: list[str] = []
    vid = data.get("video_id", "")
    if not problems and not vid:
        problems.append("handoff.json 缺少 video_id")
    reel = already_published(IG_LOG, vid) if vid else None
    if vid and not reel:
        problems.append(f"找不到 {vid} 的 IG Reels 發布紀錄（state/ig-publish-log.jsonl），無從補留言")
    done = ig_comment_done(vid) if vid else None
    if done:
        problems.append(f"{vid} 已留過第一則留言（comment id {done}），不重複留")
    comment = build_ig_comment(data) if data else ""
    if comment and vid:
        comment = UTM.tag_text_urls(comment, source="instagram", medium="reply", campaign=vid)
    if not problems and not comment:
        problems.append("沒有 ig_comment_text、long_video_url 或 threads_reply_text，組不出留言")
    if len(comment) > IG_COMMENT_MAX:
        problems.append(f"IG 留言超過 {IG_COMMENT_MAX} 字（目前 {len(comment)}）")
    problems += env_problems(env, {"ig"})

    ig = None
    if not problems and reel:
        ig = make_ig_client(env)
        try:   # 唯讀查重：帳號底下已經有一模一樣的留言就不留
            mine = [c for c in ig.list_comments(reel["media_id"]) if (c.get("text") or "").strip() == comment]
            if mine:
                problems.append(f"這支 Reel 底下已有相同留言（comment id {mine[0].get('id')}），不重複留")
        except ig_api.IGError as e:
            warnings.append(f"讀不到既有留言，無法查重：{e}")

    summary = {
        "mode": "CONFIRM" if confirm else "DRY-RUN",
        "action": "backfill_ig_comment",
        "video_id": vid,
        "reel_media_id": (reel or {}).get("media_id"),
        "reel_permalink": (reel or {}).get("permalink"),
        "ig_comment_text": comment,
        "warnings": warnings,
        "problems": problems,
    }
    if problems or not confirm:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if problems else 0

    warnings.extend(pc.ensure_token_fresh(ig, env))
    cid, err = post_ig_comment(ig, reel["media_id"], comment)
    if err:
        summary["problems"].append(err)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1
    rec = {"at": now_iso(), "kind": "reel_comment", "video_id": vid, "media_id": reel["media_id"], "comment_id": cid}
    append_jsonl(IG_LOG, rec)
    summary["comment"] = rec
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


# ---------------------------------------------------------------- 主流程
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Publish Short MP4 to IG Reels and/or Threads Video")
    ap.add_argument("--handoff", required=True, help="handoff.json 路徑")
    ap.add_argument("--platform", choices=["all", "ig", "threads"], default="all")
    ap.add_argument("--staging-repo", default=DEFAULT_STAGING_REPO)
    ap.add_argument("--no-ig-comment", action="store_true", help="IG Reels 發布後不留第一則留言")
    ap.add_argument("--backfill-ig-comment", action="store_true", help="對已發出的 IG Reel 補第一則留言（不重發影片）")
    ap.add_argument("--confirm", action="store_true", help="真的上傳暫存並發布（預設為 dry-run）")
    ap.add_argument("--trial", nargs="?", const="SS_PERFORMANCE", default=None, choices=ig_api.TRIAL_STRATEGIES,
                    help="發成 IG 試用 Reel，先只給非追蹤者看（預設關閉；要搭配 --platform ig）。只寫 --trial 等於 SS_PERFORMANCE："
                         "表現好時平台自動轉成一般 Reel；MANUAL：由人在 IG app 手動轉")
    a = ap.parse_args(argv)
    if a.trial and a.backfill_ig_comment:
        ap.error("--trial 不能和 --backfill-ig-comment 一起用（補留言不會重發影片）")
    if a.trial and a.platform != "ig":
        ap.error("--trial 只適用 IG Reels，要加 --platform ig（否則測試影片會同時公開發到 Threads）")

    handoff_path = Path(a.handoff).expanduser().resolve()
    env = pc.load_env()
    if a.backfill_ig_comment:
        return backfill_ig_comment(handoff_path, a.confirm, env)

    platforms = {"ig", "threads"} if a.platform == "all" else {a.platform}
    data, mp4, problems, warnings = validate_handoff(handoff_path, platforms, ig_comment=not a.no_ig_comment)
    problems += env_problems(env, platforms)

    utm_urls = sorted(set(UTM.URL_RE.findall("\n".join(filter(None, [
        data.get("ig_caption"), data.get("ig_comment_text"), data.get("threads_text"), data.get("threads_reply_text")])))))

    summary = {
        "mode": "CONFIRM" if a.confirm else "DRY-RUN",
        "video_id": data.get("video_id"),
        "mp4": str(mp4),
        "mp4_mb": round(mp4.stat().st_size / 1048576, 2) if mp4.is_file() else None,
        "platforms": sorted(platforms),
        "staging_repo": a.staging_repo,
        **({"ig_trial": a.trial, "ig_trial_note": TRIAL_NOTES[a.trial]} if a.trial else {}),
        "ig_caption": data.get("ig_caption") if "ig" in platforms else None,
        "ig_comment_text": data.get("ig_comment_text") or None,
        "threads_text": data.get("threads_text") if "threads" in platforms else None,
        "threads_reply_text": (data.get("threads_reply_text") or None) if "threads" in platforms else None,
        "utm_urls": utm_urls,
        "warnings": warnings,
        "problems": problems,
    }

    if problems or not a.confirm:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if problems else 0

    vid = data["video_id"]
    at = now_iso()
    tag = f"tmp-{vid}-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d%H%M%S')}"
    results: dict = {"video_id": vid, "staging_tag": tag, "published": {}, "warnings": warnings}

    video_url = stage_mp4(mp4, a.staging_repo, tag)
    results["staging_url"] = video_url
    publishing = False
    try:
        if "ig" in platforms:
            ig = make_ig_client(env)
            results["warnings"].extend(pc.ensure_token_fresh(ig, env))
            cid = ig.create_reel_container(video_url=video_url, caption=data["ig_caption"], share_to_feed=True,
                                         trial_strategy=a.trial)
            ig.wait_finished(cid, interval=20, max_attempts=18)
            publishing = True
            mid = ig.publish(cid)
            rec = {"at": at, "kind": "reel", "video_id": vid, "media_id": mid, "permalink": "", "timestamp": ""}
            if a.trial:
                rec["trial"] = a.trial
            try:
                info = ig.media_info(mid)
                rec.update(permalink=info.get("permalink", ""), timestamp=info.get("timestamp", ""))
            except ig_api.IGError as e:
                results["warnings"].append(f"Reel 已發布（media {mid}），但讀不到 permalink：{e}")
            if data.get("ig_comment_text"):
                comment_id, err = post_ig_comment(ig, mid, data["ig_comment_text"])
                if comment_id:
                    rec["comment_id"] = comment_id
                else:
                    rec["comment_error"] = err
                    results["warnings"].append(err + "；之後可用 --backfill-ig-comment 補留言")
            append_jsonl(IG_LOG, rec)
            results["published"]["ig"] = rec

        if "threads" in platforms:
            th = make_threads_client(env)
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
                "at": at,
                "kind": "short_video",
                "video_id": vid,
                "media_id": mid,
                "reply_id": reply_id,
                "permalink": info.get("permalink", ""),
                "timestamp": info.get("timestamp", ""),
            }
            append_jsonl(THREADS_LOG, rec)
            results["published"]["threads"] = rec
    except ig_api.IGError as e:
        if not a.trial:
            raise
        results["error"] = trial_error(e, publishing, env["IG_ACCESS_TOKEN"])
    finally:
        cleanup_err = cleanup_stage(a.staging_repo, tag)
        results["staging_cleaned"] = cleanup_err is None
        if cleanup_err:
            results["warnings"].append(f"暫存 Release 清理失敗（請手動刪除 {a.staging_repo} tag {tag}）：{cleanup_err}")

    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 1 if results.get("error") else 0


if __name__ == "__main__":
    sys.exit(main())

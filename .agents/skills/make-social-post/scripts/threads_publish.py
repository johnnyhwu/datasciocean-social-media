"""把發布包用 Threads 官方 API 發成一串（正文 → 每則附圖的串文 → 最後一則附連結）。

**預設是 dry-run**：只驗證並印出將送出的請求，不發文。要實際發佈必須加 --confirm，而且要先經人確認。
憑證只放 .env：THREADS_ACCESS_TOKEN、THREADS_USER_ID（可由 whoami 取得）；token 不會出現在任何輸出。
設定與限制見 references/threads-publish.md。

串文做法（spec 的 threads.mode 沒寫或是 chain）：正文是根貼文，之後每一則都用 reply_to_id 回覆**前一則**（就是 app 裡的「新增到串文」）。
每一則發完就把 id 寫進 _build/threads-progress.json；中途失敗，修好後再執行同一個指令會從下一則繼續，
不會重複發。
輪播做法（threads.mode: carousel，2026-10-12）：根貼文是一則輪播（正文＋全部投影片，與 IG 同順序，最多 20 張），
最後一則文字回覆它（帶連結預覽、系列其他則）；只有 2 則，沒有逐張串文。
標籤（選填，spec 的 threads.topic_tag）：每則最多 1 個，只放在根貼文；dry-run 會預覽與檢查格式，發布後回讀確認平台有沒有丟掉。
想整串撤掉：rollback --confirm（用 DELETE /{id}，需要 threads_delete 權限）。

用法（repo 根目錄）：
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py whoami [--no-write]
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py limit
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py token-status | token-info [--write] | refresh-token | exchange-token
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py publish out/<series>/<concept> [--confirm] [--no-record] [--crossreshare-to-ig]
      --crossreshare-to-ig（選填，預設關閉；對照實驗 E6）：根貼文發佈時同時分享成 IG 限時動態（官方 crossreshare_to_ig）。
      需要 threads_share_to_instagram 權限與已連結的 IG 帳號；dry-run 會查權限。限時動態是另一個公開發布，要人另外同意
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py rollback out/<series>/<concept> [--confirm]
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py backfill [--confirm]
      回補（2026-10-10）：state/backfill.md 列的每則已發布串文，在它**最後一則**下面接一則回覆，列出之後才發布的同系列貼文（標題＋Threads 連結）；
      一則串文缺幾則就合成一則回覆。預設 dry-run；--confirm 才發，成功後自動標記已回補（IG 不回補）
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py link-post out/<series>/<concept> [--confirm] [--summary]
      第二波「原生文字＋連結卡」（2026-12-27，對照實驗 E3）：輪播發布 24～48 小時後，另發一則純文字貼文，文章放 link_attachment
      （自動加 utm_medium=post）。文字在 spec 的 threads.link_post。預設 dry-run；發布後回讀連結卡、寫發佈紀錄（format=threads_link_post）
  uv run python .agents/skills/make-social-post/scripts/threads_publish.py delete <media_id> ... [--confirm]
輸出一律是 JSON。
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import cardlib as W
import hosting
import ig_api
import publish_common as PC
import series_links as SL
import state as ST
import threads_api as TA

PROGRESS_NAME = "threads-progress.json"       # 已發佈的各則 id（在 _build/，不進 git）
PUBLISH_LOG = W.ROOT / "state" / "threads-publish-log.jsonl"
WARN_DAYS = PC.WARN_DAYS


LINK_POST_FORMAT = "threads_link_post"
LINK_POST_HOURS = (24, 48)      # 第二波連結卡：輪播發布後幾小時內發（growth/experiments.md 的 E3）
threads_len = TA.text_len


def plan_thread(pack: Path, host: hosting.Host) -> dict:
    d = W.untex(json.loads((pack / "_build" / "spec.json").read_text(encoding="utf-8")))      # LaTeX 轉純文字
    th = d["threads"]
    problems = []
    if th.get("mode") == "carousel":
        # 一則輪播貼文（正文＋全部投影片，順序與 IG 相同），最後一則回覆放連結與系列
        children = []
        for n in range(1, len(d["slides"]) + 1):
            jpg = pack / "ig" / "jpg" / f"{n:02d}.jpg"
            if not jpg.exists():
                problems.append(f"第 {n} 張的 JPEG 不存在：先對這個發布包執行 ig_publish.py prepare 並 push")
                continue
            problems += PC.validate_jpeg(jpg)
            children.append({"slide": n, "image_url": host.upload(jpg), "jpg": str(jpg)})
        if not TA.CAROUSEL_MIN <= len(children) <= TA.CAROUSEL_MAX and not problems:
            problems.append(f"輪播要 {TA.CAROUSEL_MIN}～{TA.CAROUSEL_MAX} 張，目前 {len(children)} 張")
        posts = [{"kind": "root-carousel", "media_type": "CAROUSEL", "text": th["body"]["text"], "children": children}]
        if th.get("last"):      # 沒有文章連結的獨立貼文：只發輪播，不發回覆
            last = th["last"]
            posts.append({"kind": "last", "media_type": "TEXT", "text": last["text"], "link_attachment": last.get("link")})
        return _finish_plan(d, posts, problems)
    posts = [{"kind": "root", "media_type": "TEXT", "text": th["body"]["text"]}]
    for it in th["items"]:
        n = it["slide"]
        jpg = pack / "ig" / "jpg" / f"{n:02d}.jpg"
        if not jpg.exists():
            problems.append(f"第 {n} 張的 JPEG 不存在：先對這個發布包執行 ig_publish.py prepare 並 push")
            continue
        problems += PC.validate_jpeg(jpg)
        posts.append({"kind": f"item-slide{n}", "media_type": "IMAGE", "text": it["text"], "image_url": host.upload(jpg), "jpg": str(jpg)})
    last = th["last"]
    posts.append({"kind": "last", "media_type": "TEXT", "text": last["text"], "link_attachment": last.get("link")})
    return _finish_plan(d, posts, problems)


def topic_tag_warnings(concept: str, tag: str | None, inline: list[str]) -> list[str]:
    """標籤和 growth/experiments.md「對照實驗 E1」的分組對不上，或正文的 # 會變成標籤：發布前要停下來處理。"""
    group = PC.topic_tag_experiment().get(concept)
    if group == "有" and tag is None:
        return ["對照實驗 E1：這則分在「有標籤」組，但 spec 沒有 threads.topic_tag（建議標籤見 growth/experiments.md）"]
    if group == "無" and tag is not None:
        return [f"對照實驗 E1：這則分在「無標籤」組，但 spec 有 topic_tag {tag!r}"]
    if inline and tag is None:
        return [f"正文有 #{inline[0]}，平台會自動把它當成這則的標籤" + ("（對照實驗 E1 的「無標籤」組會被污染）" if group else "")]
    return []


def verify_topic_tag(client: TA.ThreadsClient, media_id: str, want: str, attempts: int = 3, interval: int = 5) -> dict:
    """發布後回讀標籤。貼文已經發出去了，所以這裡絕不丟例外，也不影響發布結果。
    status：kept（有，大小寫不計）／changed（變成別的）／dropped（平台丟掉了）／unknown（讀不到，不能當成有或沒有）。"""
    got, err = None, None
    for i in range(attempts):
        if i:
            client.sleep(interval)
        try:
            got, err = client.media_topic_tag(media_id), None
        except Exception as e:       # noqa: BLE001
            err = ig_api.scrub(str(e), client.token)
        if got:
            break
    if got:
        status = "kept" if got.strip().casefold() == want.strip().casefold() else "changed"
    else:
        status = "unknown" if err else "dropped"
    return {"requested": want, "actual": got, "status": status, **({"error": err} if status == "unknown" else {})}


TAG_NOTES = {"changed": "平台把標籤改成別的", "dropped": "平台沒有保留標籤（默默丟棄）",
             "unknown": "回讀失敗，不知道標籤有沒有生效；insights.py pull 會再讀一次"}


def crossreshare_checks(concept: str, client: TA.ThreadsClient | None) -> tuple[list[str], list[str]]:
    """--crossreshare-to-ig 的發布前檢查（唯讀）→ (problems, warnings)。"""
    problems, warnings = [], []
    if concept not in PC.crossreshare_experiment():
        warnings.append("這則沒有登記在 growth/experiments.md 的 E6「跨發」組：先登記或確認真的要發限時動態")
    if client is None:
        return problems, warnings + ["沒有 token，無法檢查 threads_share_to_instagram 權限"]
    try:
        scopes = client.debug_token().get("scopes") or []
    except ig_api.IGError as e:
        return problems, warnings + [f"查不到 token 權限，無法確認有沒有 {TA.CROSSRESHARE_SCOPE}：{e}"]
    if TA.CROSSRESHARE_SCOPE not in scopes:
        problems.append(f"token 沒有 {TA.CROSSRESHARE_SCOPE} 權限，不能跨發 IG 限時動態：在 App 的 Threads 設定頁加入後重新產生 token，或拿掉 --crossreshare-to-ig")
    return problems, warnings


CROSS_NOTES = {"FAILED": "IG 限時動態沒有分享成功", "unknown": "回應裡沒有跨發結果，不能確認限時動態有沒有出現，請到 IG 看"}


def campaign_of(d: dict) -> str:
    return f"{d.get('series') or 'standalone'}-{d['concept']}"


def _finish_plan(d: dict, posts: list[dict], problems: list[str]) -> dict:
    import utm as UTM
    campaign = campaign_of(d)
    for p in posts:
        medium = "post" if p["kind"].startswith("root") else "reply"
        p["text"] = UTM.tag_text_urls(p["text"], source="threads", medium=medium, campaign=campaign)
        if p.get("link_attachment"):
            p["link_attachment"] = UTM.append_utm(p["link_attachment"], source="threads", medium=medium, campaign=campaign)
    tag = d["threads"].get("topic_tag")
    problems += TA.topic_tag_problems(tag)
    inline = TA.inline_tags(posts[0]["text"])
    if tag is not None:
        posts[0]["topic_tag"] = tag
        if inline:
            problems.append(f"正文有 #{inline[0]}，平台會自動當成標籤，和 topic_tag 衝突：把正文的 # 拿掉")
    for i, p in enumerate(posts, 1):
        n = threads_len(p["text"])
        if n > TA.TEXT_MAX:
            problems.append(f"第 {i} 則（{p['kind']}）{n} 字，超過 {TA.TEXT_MAX}")
        if not p["text"].strip():
            problems.append(f"第 {i} 則（{p['kind']}）沒有文字")
    try:
        stale = SL.stale(d)
    except (OSError, KeyError, AttributeError):      # 沒有系列檔（獨立貼文、測試）就不檢查
        stale = []
    for t in stale:
        problems.append(f"最後一則還寫「{t}（尚未發布）」，但它已經發布：先跑 series_links.py <spec.json> --write 補上網址，再重跑 check_a.py 與 build_package.py")
    return {"concept": d["concept"], "series": d.get("series"), "hook_style": d["hook"]["style"], "posts": posts, "problems": problems,
            "topic_tag": tag, "warnings": topic_tag_warnings(d["concept"], tag, inline)}


def fingerprint(plan: dict, version: str, user_id: str | None) -> str:
    h = hashlib.sha256()
    for p in plan["posts"]:
        for j in [p] + p.get("children", []):
            if j.get("jpg"):
                h.update(Path(j["jpg"]).read_bytes())
    h.update(json.dumps([[p["kind"], p["media_type"], p["text"], p.get("image_url"), p.get("link_attachment"),
                          [c["image_url"] for c in p.get("children", [])]] for p in plan["posts"]],
                        ensure_ascii=False).encode())
    if plan.get("topic_tag") is not None:      # 沒有標籤時指紋和以前相同，發到一半的舊進度檔照樣能續發
        h.update(json.dumps(["topic_tag", plan["topic_tag"]], ensure_ascii=False).encode())
    if plan.get("crossreshare_to_ig"):         # 同上：沒開跨發時指紋不變
        h.update(b"crossreshare_to_ig")
    h.update(json.dumps([version, user_id]).encode())
    return h.hexdigest()[:16]


def load_progress(pack: Path) -> dict | None:
    f = pack / "_build" / PROGRESS_NAME
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def save_progress(pack: Path, prog: dict) -> None:
    (pack / "_build" / PROGRESS_NAME).write_text(json.dumps(prog, ensure_ascii=False, indent=2), encoding="utf-8")


def describe(plan: dict, version: str) -> list[dict]:
    out = []
    for i, p in enumerate(plan["posts"], 1):
        params = {"media_type": p["media_type"], "text": p["text"]}
        if p.get("image_url"):
            params["image_url"] = p["image_url"]
        if p.get("children"):
            params["children"] = [f"<子項 container：第 {c['slide']} 張 {c['image_url']}>" for c in p["children"]]
        if p.get("link_attachment"):
            params["link_attachment"] = p["link_attachment"]
        if p.get("topic_tag") is not None:
            params["topic_tag"] = p["topic_tag"]
        if p.get("crossreshare_to_ig"):
            params["crossreshare_to_ig"] = True
        if i > 1:
            params["reply_to_id"] = "<前一則的 id>"
        out.append({"step": f"第 {i} 則（{p['kind']}）", "chars": threads_len(p["text"]),
                    "POST": f"/{version}/<THREADS_ID>/threads", "params": params,
                    "then": "等約 30 秒、確認 container 完成，再 POST threads_publish"})
    return out


def log_publish(entry: dict, path: Path = PUBLISH_LOG) -> None:
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def publish_thread(pack: Path, confirm: bool, env: dict, client: TA.ThreadsClient | None, host: hosting.Host,
                   fetch=hosting.urllib.request.urlopen, now=None, record: bool = True,
                   crossreshare_to_ig: bool = False) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    plan = plan_thread(pack, host)
    version = env.get("THREADS_API_VERSION") or TA.API_VERSION
    problems = list(plan["problems"])
    if crossreshare_to_ig:
        plan["crossreshare_to_ig"] = plan["posts"][0]["crossreshare_to_ig"] = True      # 只有根貼文
        bad, warn = crossreshare_checks(plan["concept"], client)
        problems += bad
        plan["warnings"] = plan["warnings"] + warn
    url_checks = []
    for p in plan["posts"]:
        for j in [p] + p.get("children", []):
            if j.get("image_url"):
                ok, why = hosting.check_public(j["image_url"], opener=fetch)
                url_checks.append({"url": j["image_url"], "ok": ok, "detail": why})
                if not ok:
                    problems.append(f"圖片網址不能用：{j['image_url']}｜{why}")
    if ST.load(plan["concept"])["formats"].get("threads_thread", {}).get("status") == "published":
        problems.append("state 顯示這則的 Threads 串文已發布過；不重複發佈")
    fp = fingerprint(plan, version, client.user_id if client else env.get("THREADS_USER_ID"))
    prog = load_progress(pack)
    resume_from = 0
    if prog:
        if prog.get("fingerprint") != fp:
            problems.append("_build/threads-progress.json 的內容與目前的發布包不一致（上次發到一半、之後內容又改了）："
                            "先 rollback 刪掉已發的幾則，或確認後手動處理（續發時 --crossreshare-to-ig 要和上次一樣有或沒有）")
        else:
            resume_from = len(prog["published"])
    result = {"ok": False, "mode": "publish" if confirm else "dry-run", "concept": plan["concept"], "post_count": len(plan["posts"]),
              "problems": problems, "warnings": list(plan["warnings"]), "topic_tag": plan["topic_tag"], "crossreshare_to_ig": crossreshare_to_ig,
              "requests": describe(plan, version), "url_checks": url_checks,
              "resume_from": resume_from, "already_published_ids": (prog or {}).get("published", [])}
    if client:
        try:
            result["publishing_limit"] = client.publishing_limit()
        except ig_api.IGError as e:
            result["limit_note"] = f"額度查詢失敗（端點官方頁沒寫清楚，不影響發佈）：{e}"
    if not confirm:
        result["note"] = "dry-run：沒有送出任何發文請求。要實際發佈請先經人確認，再加 --confirm。"
        result["ok"] = not problems
        return result
    if problems:
        result["error"] = "有問題，沒有發佈"
        return result
    if not client:
        result["error"] = "沒有 token，無法發佈"
        return result
    prog = prog or {"fingerprint": fp, "started_at": now.isoformat(timespec="seconds"), "published": []}
    try:
        for i in range(len(prog["published"]), len(plan["posts"])):
            p = plan["posts"][i]
            prev = prog["published"][-1] if prog["published"] else None
            kids = None
            if p.get("children"):                          # 輪播：先建每一張的子項 container（不發佈），再建輪播本體
                kids = []
                for c in p["children"]:
                    k = client.create_post("IMAGE", image_url=c["image_url"], carousel_item=True)
                    client.wait_ready(k, initial_wait=0, interval=3)
                    kids.append(k)
            cid = client.create_post(p["media_type"], text=p["text"], image_url=p.get("image_url"),
                                     link_attachment=p.get("link_attachment"), reply_to_id=prev, children=kids, topic_tag=p.get("topic_tag"),
                                     crossreshare_to_ig=bool(p.get("crossreshare_to_ig")))
            client.wait_ready(cid)
            body = client.publish_full(cid)
            prog["published"].append(body["id"])
            if p.get("crossreshare_to_ig"):                # 結果只在這個回應裡，先存進進度檔，後面幾則失敗也不會弄丟
                prog["crossreshare_to_ig_status"] = body.get("crossreshare_to_ig_status") or "unknown"
            save_progress(pack, prog)
    except ig_api.IGError as e:
        result.update(error=str(e), published_so_far=len(prog["published"]), published_ids=prog["published"],
                      hint=f"已發佈 {len(prog['published'])}/{len(plan['posts'])} 則。修好問題後再執行同一個指令會從下一則繼續；"
                           "或用 rollback --confirm 把已發的刪掉。")
        if crossreshare_to_ig and not prog["published"]:
            result["hint"] += "這次有開跨發：官方在帳號沒有連結 IG 時會拒絕建立 container，可檢查連結與權限，或拿掉 --crossreshare-to-ig 只發 Threads。"
        if prog.get("crossreshare_to_ig_status"):
            result["crossreshare_to_ig_status"] = prog["crossreshare_to_ig_status"]
        return result
    root_id = prog["published"][0]
    info = client.media_info(root_id)
    when = info.get("timestamp") or now.isoformat(timespec="seconds")
    if record:
        with contextlib.redirect_stdout(sys.stderr):      # record 會印訊息；stdout 只留 JSON
            ST.record(plan["concept"], "threads_thread", info.get("permalink", ""), when, plan["series"], plan["hook_style"], [])
    entry = {"time": when, "concept": plan["concept"], "format": "threads_thread", "root_id": root_id,
             "permalink": info.get("permalink"), "post_ids": prog["published"]}
    if plan["topic_tag"] is not None:
        chk = verify_topic_tag(client, root_id, plan["topic_tag"])
        result["topic_tag_check"] = chk
        entry.update(topic_tag_requested=chk["requested"], topic_tag=chk["actual"], topic_tag_status=chk["status"])
        if chk["status"] != "kept":
            result["warnings"].append(f"topic_tag {chk['requested']!r}：{TAG_NOTES[chk['status']]}（實際：{chk['actual']!r}）。貼文已發布，不要重發")
    if crossreshare_to_ig:
        st = prog.get("crossreshare_to_ig_status") or "unknown"
        result["crossreshare_to_ig_status"] = entry["crossreshare_to_ig_status"] = st
        if st != "SUCCESS":
            result["warnings"].append(f"跨發 IG：{CROSS_NOTES.get(st, f'平台回報 {st}')}。Threads 貼文已發布，不要重發")
    log_publish(entry)
    (pack / "_build" / PROGRESS_NAME).unlink(missing_ok=True)
    result.update(ok=True, root_id=root_id, permalink=info.get("permalink"), published_at=when, post_ids=prog["published"])
    return result


# ---------------------------------------------------------------- 第二波：原生文字＋連結卡（E3）
def link_posted(concept: str, path: Path | None = None) -> dict | None:
    """發佈紀錄裡這個觀念已經發過的連結卡（最近一筆）；沒有就是 None。"""
    path = path or PUBLISH_LOG
    if not path.exists():
        return None
    hits = [e for e in map(json.loads, filter(str.strip, path.read_text(encoding="utf-8").splitlines()))
            if e.get("concept") == concept and e.get("format") == LINK_POST_FORMAT]
    return hits[-1] if hits else None


def check_article(url: str, opener=hosting.urllib.request.urlopen) -> tuple[bool, str]:
    """連結卡指向的文章抓得到（用沒有 UTM 的網址，不影響流量統計）。"""
    try:
        with opener(hosting.urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
            r.read(1)
        return True, "OK"
    except hosting.urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except (hosting.urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
        return False, f"連不上：{e}"


def verify_link(client: TA.ThreadsClient, media_id: str, want: str, attempts: int = 3, interval: int = 5) -> dict:
    """發布後回讀連結卡；和 verify_topic_tag 一樣絕不丟例外。status：kept／changed／dropped／unknown。"""
    got, err = None, None
    for i in range(attempts):
        if i:
            client.sleep(interval)
        try:
            got, err = client.media_link(media_id), None
        except Exception as e:       # noqa: BLE001
            err = ig_api.scrub(str(e), client.token)
        if got:
            break
    status = ("kept" if got == want else "changed") if got else ("unknown" if err else "dropped")
    return {"requested": want, "actual": got, "status": status, **({"error": err} if status == "unknown" else {})}


LINK_NOTES = {"changed": "平台上的連結和送出的不同，UTM 可能對不起來", "dropped": "平台沒有保留連結卡", "unknown": "回讀失敗，不知道連結卡有沒有生效"}


def plan_link_post(pack: Path, now: dt.datetime, log_path: Path | None = None) -> dict:
    """連結卡的內容、問題（擋下發布）與警告（停下來問人）。輪播要先發布，而且滿 24 小時。"""
    import utm as UTM
    d = W.untex(json.loads((pack / "_build" / "spec.json").read_text(encoding="utf-8")))
    concept, problems, warnings = d["concept"], [], []
    lp = TA.link_post_of(d["threads"])
    if lp is None:
        problems.append("spec 沒有 threads.link_post：先寫好文字、跑 check_a.py 並審查（references/spec-json.md「threads」）")
        lp = {"text": "", "link": None}
    else:
        problems += TA.link_post_problems(d["threads"], W.load_params()["thread_desc_overlap_max"])
    link = lp["link"]
    if link and not problems:
        link = UTM.append_utm(link, source="threads", medium="post", campaign=campaign_of(d))
    if (old := link_posted(concept, log_path)):
        problems.append(f"這則的連結卡已經發過（{old.get('permalink') or old.get('media_id')}）；不重複發佈")
    hours = None
    post = next((p for p in reversed(ST.load(concept).get("posts") or []) if p.get("format") == "threads_thread" and p.get("published_at")), None)
    if not post:
        problems.append("這則的 Threads 輪播還沒發布：連結卡是第二波，要等輪播發布 24 小時後")
    else:
        try:
            t0 = dt.datetime.fromisoformat(str(post["published_at"]))
            hours = round((now - (t0 if t0.tzinfo else t0.replace(tzinfo=dt.timezone.utc))).total_seconds() / 3600, 1)
        except ValueError:
            problems.append(f"看不懂輪播的發布時間 {post['published_at']!r}，算不出隔了多久")
    if hours is not None and hours < LINK_POST_HOURS[0]:
        problems.append(f"輪播才發布 {hours} 小時，還沒滿 {LINK_POST_HOURS[0]} 小時")
    elif hours is not None and hours > LINK_POST_HOURS[1]:
        warnings.append(f"輪播已發布 {hours} 小時，超過 {LINK_POST_HOURS[1]} 小時：這一對不計入 E3 的配對判讀")
    if concept not in PC.link_post_experiment():
        warnings.append("這則沒有登記在 growth/experiments.md 的 E3：先登記或確認真的要發")
    return {"concept": concept, "campaign": campaign_of(d), "text": lp["text"], "article": lp["link"], "link": link,
            "hours_after_carousel": hours, "carousel_url": (post or {}).get("url"), "problems": problems, "warnings": warnings}


def publish_link_post(pack: Path, confirm: bool, env: dict, client: TA.ThreadsClient | None,
                      fetch=hosting.urllib.request.urlopen, now=None, log_path: Path | None = None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    plan = plan_link_post(pack, now, log_path)
    problems = list(plan["problems"])
    if plan["article"] and not TA.link_attachment_problems(plan["article"]):
        ok, why = check_article(plan["article"], fetch)
        if not ok:
            problems.append(f"文章網址不能用：{plan['article']}｜{why}")
    version = env.get("THREADS_API_VERSION") or TA.API_VERSION
    result = {"ok": False, "mode": "publish" if confirm else "dry-run", "concept": plan["concept"], "format": LINK_POST_FORMAT,
              "hours_after_carousel": plan["hours_after_carousel"], "carousel_url": plan["carousel_url"], "problems": problems, "warnings": list(plan["warnings"]),
              "requests": [{"step": "第二波連結卡（獨立貼文，不是回覆）", "chars": threads_len(plan["text"]), "POST": f"/{version}/<THREADS_ID>/threads",
                            "params": {"media_type": "TEXT", "text": plan["text"], "link_attachment": plan["link"]},
                            "then": "等約 30 秒、確認 container 完成，再 POST threads_publish"}]}
    if not confirm:
        result["note"] = "dry-run：沒有送出任何發文請求。要實際發佈請先經人確認，再加 --confirm。"
        result["ok"] = not problems
        return result
    if problems:
        result["error"] = "有問題，沒有發佈"
        return result
    if not client:
        result["error"] = "沒有 token，無法發佈"
        return result
    cid = None
    try:
        cid = client.create_post("TEXT", text=plan["text"], link_attachment=plan["link"])
        client.wait_ready(cid)
        media_id = client.publish(cid)
    except ig_api.IGError as e:
        result.update(error=str(e), hint="還沒有寫發佈紀錄。先到帳號確認這則有沒有出現，沒有才再執行一次（網路中斷時可能其實已經發出）" if cid else "沒有發出，修好後可以重跑")
        return result
    info = {}
    try:
        info = client.media_info(media_id)
    except Exception as e:       # noqa: BLE001 — 已經發出去了，讀不到網址也要留下紀錄
        result["warnings"].append(f"已發布，但讀不到網址：{ig_api.scrub(str(e), client.token)}")
    when = info.get("timestamp") or now.strftime("%Y-%m-%dT%H:%M:%S%z")
    chk = verify_link(client, media_id, plan["link"])
    if chk["status"] != "kept":
        result["warnings"].append(f"連結卡：{LINK_NOTES[chk['status']]}（實際：{chk['actual']!r}）。貼文已發布，不要重發")
    # 用 media_id、不用 root_id／post_ids：insights.py 與 rollback 靠那兩個欄位找輪播，混用會把輪播蓋掉
    log_publish({"time": when, "concept": plan["concept"], "format": LINK_POST_FORMAT, "media_id": media_id, "permalink": info.get("permalink"),
                 "campaign": plan["campaign"], "link": plan["link"], "link_status": chk["status"], "hours_after_carousel": plan["hours_after_carousel"]},
                **({"path": log_path} if log_path else {}))
    result.update(ok=True, media_id=media_id, permalink=info.get("permalink"), published_at=when, link_check=chk)
    return result


def last_logged_ids(concept: str, path: Path | None = None) -> list[str]:
    """整串發完後進度檔會刪除；這時改讀發佈紀錄裡該貼文最近一次的各則 id。"""
    path = path or PUBLISH_LOG
    if not path.exists():
        return []
    ids: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e.get("concept") == concept and e.get("post_ids"):
            ids = e["post_ids"]
    return ids


def rollback(pack: Path, confirm: bool, client: TA.ThreadsClient | None, log_path: Path | None = None) -> dict:
    prog = load_progress(pack)
    source = "進度檔"
    if not prog or not prog.get("published"):
        concept = json.loads((pack / "_build" / "spec.json").read_text(encoding="utf-8"))["concept"]
        logged = last_logged_ids(concept, log_path)
        if not logged:
            return {"ok": True, "note": "沒有可撤回的串文（沒有進度檔，發佈紀錄裡也沒有這則）"}
        prog, source = {"published": logged}, "發佈紀錄 state/threads-publish-log.jsonl"
    ids = list(reversed(prog["published"]))
    result = {"ok": False, "mode": "rollback" if confirm else "dry-run", "will_delete": ids, "source": source}
    if not confirm:
        result["note"] = "dry-run：沒有刪除任何東西。加 --confirm 才會用 DELETE 刪除（需要 threads_delete 權限）。"
        result["ok"] = True
        return result
    if not client:
        result["error"] = "沒有 token"
        return result
    deleted = []
    try:
        for i in ids:
            client.delete(i)
            deleted.append(i)
    except ig_api.IGError as e:
        result.update(error=str(e), deleted=deleted, hint="可能沒有 threads_delete 權限；已刪除的不會重複刪")
        if source == "進度檔":
            prog["published"] = [x for x in prog["published"] if x not in deleted]
            save_progress(pack, prog)
        return result
    (pack / "_build" / PROGRESS_NAME).unlink(missing_ok=True)
    result.update(ok=True, deleted=deleted)
    return result


def plan_backfill(log_path: Path | None = None) -> dict:
    """每則缺回補的已發布串文 → 一則回覆（接在該串文最後一則下面），內容是之後才發布的同系列貼文的標題與 Threads 連結。"""
    _, titles = ST.series_info()
    groups: dict[str, dict] = {}
    problems: list[str] = []
    for it in sorted(ST.backfill_items(), key=lambda x: x["target_published_at"]):
        g = groups.setdefault(it["concept"], {"concept": it["concept"], "post_url": it["url"], "targets": []})
        g["targets"].append(it["target"])
    plans = []
    for concept, g in groups.items():
        ids = last_logged_ids(concept, log_path)
        if not ids:
            problems.append(f"{concept}：發佈紀錄裡找不到這則串文的 id，無法接回覆")
            continue
        lines = ["同系列後來發布的貼文："]
        for t in g["targets"]:
            url = next((p["url"] for p in ST.load(t)["posts"] if p["format"] == "threads_thread" and p.get("url")), None)
            if not url:
                problems.append(f"{concept}：要補的 {t} 沒有 Threads 網址")
                continue
            lines += [f"・{titles.get(t, t)}", url]
        text = "\n".join(lines)
        if threads_len(text) > 500:
            problems.append(f"{concept}：回覆 {threads_len(text)} 字，超過 500")
        plans.append({"concept": concept, "reply_to_id": ids[-1], "post_url": g["post_url"], "targets": g["targets"], "text": text})
    return {"plans": plans, "problems": problems}


def backfill(confirm: bool, client: TA.ThreadsClient | None, log_path: Path | None = None, now=None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    pl = plan_backfill(log_path)
    result = {"ok": False, "mode": "backfill" if confirm else "dry-run", "problems": pl["problems"],
              "replies": [{"to": p["post_url"], "concept": p["concept"], "targets": p["targets"], "chars": threads_len(p["text"]), "text": p["text"]}
                          for p in pl["plans"]]}
    if not pl["plans"] and not pl["problems"]:
        return result | {"ok": True, "note": "沒有待回補的 Threads 串文"}
    if not confirm:
        result["note"] = "dry-run：沒有送出任何回覆。要實際發佈請先經人確認，再加 --confirm。"
        result["ok"] = not pl["problems"]
        return result
    if pl["problems"]:
        result["error"] = "有問題，沒有發佈"
        return result
    if not client:
        result["error"] = "沒有 token，無法發佈"
        return result
    done = []
    try:
        for p in pl["plans"]:
            cid = client.create_post("TEXT", text=p["text"], reply_to_id=p["reply_to_id"])
            client.wait_ready(cid)
            rid = client.publish(cid)
            log_publish({"time": now.isoformat(timespec="seconds"), "concept": p["concept"], "format": "threads_backfill",
                         "reply_id": rid, "reply_to_id": p["reply_to_id"], "targets": p["targets"]}, **({"path": log_path} if log_path else {}))
            with contextlib.redirect_stdout(sys.stderr):
                ST.mark_backfilled(p["concept"], "threads_thread", p["targets"])
            done.append({"concept": p["concept"], "reply_id": rid})
    except ig_api.IGError as e:
        result.update(error=str(e), done=done, hint="已完成的回覆已標記為已回補；修好後再執行同一個指令，只會補還沒做的")
        return result
    result.update(ok=True, done=done)
    return result


# ---------------------------------------------------------------- CLI
def emit(obj: dict) -> int:
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    return 0 if obj.get("ok", True) else 1


def make_client(env: dict) -> TA.ThreadsClient:
    if not env.get("THREADS_ACCESS_TOKEN"):
        raise SystemExit(json.dumps({"ok": False, "error": "沒有 THREADS_ACCESS_TOKEN：請照 references/threads-publish.md 把 token 放進 .env（不要貼進聊天）"}, ensure_ascii=False))
    return TA.ThreadsClient(env["THREADS_ACCESS_TOKEN"], env.get("THREADS_USER_ID"), version=env.get("THREADS_API_VERSION") or TA.API_VERSION,
                            host=env.get("THREADS_API_HOST") or TA.API_HOST)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("whoami")
    w.add_argument("--no-write", action="store_true")
    for name in ("limit", "token-status", "refresh-token", "exchange-token"):
        sub.add_parser(name)
    ti = sub.add_parser("token-info")
    ti.add_argument("--write", action="store_true", help="把 THREADS_TOKEN_REFRESHED_AT 校正成「到期時間減 60 天」（長效 token 才適用）")
    pp = sub.add_parser("publish")
    pp.add_argument("pack"); pp.add_argument("--confirm", action="store_true"); pp.add_argument("--no-record", action="store_true")
    pp.add_argument("--summary", action="store_true", help="輸出縮短版：problems、warnings、則數、每則的完整文字、額度與結果")
    pp.add_argument("--crossreshare-to-ig", action="store_true", help="根貼文同時分享成 IG 限時動態（預設關閉；需要 threads_share_to_instagram 權限，並經人另外同意）")
    lk = sub.add_parser("link-post")
    lk.add_argument("pack"); lk.add_argument("--confirm", action="store_true")
    lk.add_argument("--summary", action="store_true", help="輸出縮短版：problems、warnings、完整文字、連結與結果")
    rb = sub.add_parser("rollback")
    rb.add_argument("pack"); rb.add_argument("--confirm", action="store_true")
    bf = sub.add_parser("backfill")
    bf.add_argument("--confirm", action="store_true")
    dl = sub.add_parser("delete")
    dl.add_argument("ids", nargs="+"); dl.add_argument("--confirm", action="store_true")
    a = ap.parse_args(argv)

    env = PC.load_env()
    host = hosting.GitHubRawHost(W.ROOT)
    confirm = getattr(a, "confirm", False)
    needs_token = a.cmd in ("whoami", "limit", "token-status", "token-info", "refresh-token", "exchange-token") or confirm
    client = make_client(env) if (env.get("THREADS_ACCESS_TOKEN") or needs_token) else None
    warns = []
    if client and a.cmd not in ("token-status", "exchange-token") and (a.cmd not in ("publish", "backfill", "link-post") or confirm):
        warns = PC.ensure_token_fresh(client, env, token_key="THREADS_ACCESS_TOKEN", ts_key="THREADS_TOKEN_REFRESHED_AT")
        env = PC.load_env()
        client.token = env["THREADS_ACCESS_TOKEN"]

    if a.cmd in ("preflight", "publish") and getattr(a, "pack", None):      # 系列成員清單要在第一則發布前定案
        try:
            _spec = json.loads((Path(a.pack).resolve() / "_build" / "spec.json").read_text(encoding="utf-8"))
            _w = W.series_lock_warning(_spec.get("series"), _spec["concept"])
            if _w:
                warns.append(_w)
        except (OSError, KeyError, ValueError):
            pass

    if a.cmd == "whoami":
        try:
            me = client.me()
        except ig_api.IGError as e:
            return emit({"ok": False, "error": str(e), "hint": "沒有成功？檢查：帳號是否已加為 Threads Tester 並在 Threads 接受邀請、token 是否過期、THREADS_API_HOST 可試 graph.threads.com"})
        now_iso = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        if not a.no_write:
            if not env.get("THREADS_USER_ID") and me.get("id"):
                PC.set_env("THREADS_USER_ID", str(me["id"]))
            if not env.get("THREADS_TOKEN_REFRESHED_AT"):
                PC.set_env("THREADS_TOKEN_REFRESHED_AT", now_iso)
        out = {"ok": True, "user_id": me.get("id"), "username": me.get("username"), "warnings": warns}
        if a.no_write:
            out["suggested_THREADS_TOKEN_REFRESHED_AT"] = now_iso
            out["note"] = "--no-write：沒有修改 .env"
        return emit(out)
    if a.cmd == "limit":
        try:
            return emit({"ok": True, "limit": client.publishing_limit(), "warnings": warns})
        except ig_api.IGError as e:
            return emit({"ok": False, "error": str(e), "note": "額度查詢端點官方頁沒寫清楚；失敗不影響發佈"})
    if a.cmd == "token-info":
        try:
            info = client.debug_token()
        except ig_api.IGError as e:
            return emit({"ok": False, "error": str(e)})
        exp = info.get("expires_at")
        now = dt.datetime.now(dt.timezone.utc)
        days = None if not exp else round((dt.datetime.fromtimestamp(exp, dt.timezone.utc) - now).total_seconds() / 86400, 2)
        scopes = info.get("scopes") or []
        out = {"ok": True, "is_valid": info.get("is_valid"), "scopes": scopes, "days_left": days,
               "expires_at": None if not exp else dt.datetime.fromtimestamp(exp, dt.timezone.utc).isoformat(timespec="seconds"),
               "can_publish": "threads_content_publish" in scopes, "can_delete": "threads_delete" in scopes}
        if days is not None and days < 2:
            out["warning"] = "這是短效 token（不到 2 天就到期）；需要 THREADS_APP_SECRET 再執行 exchange-token 換成 60 天長效 token"
        elif days is not None and a.write:
            PC.set_env("THREADS_TOKEN_REFRESHED_AT", (dt.datetime.fromtimestamp(exp, dt.timezone.utc) - dt.timedelta(days=60)).isoformat(timespec="seconds"))
            out["note"] = "已把 THREADS_TOKEN_REFRESHED_AT 校正成到期時間減 60 天"
        return emit(out)
    if a.cmd == "token-status":
        left = PC.token_days_left(env, ts_key="THREADS_TOKEN_REFRESHED_AT")
        return emit({"ok": True, "days_left": None if left is None else round(left, 1),
                     "warning": None if left is None or left >= WARN_DAYS else f"剩餘效期少於 {WARN_DAYS} 天，請 refresh-token"})
    if a.cmd == "refresh-token":
        try:
            body = client.refresh_token()
        except ig_api.IGError as e:
            return emit({"ok": False, "error": str(e)})
        PC.set_env("THREADS_ACCESS_TOKEN", body["access_token"])
        PC.set_env("THREADS_TOKEN_REFRESHED_AT", dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        return emit({"ok": True, "expires_in_s": body.get("expires_in"), "note": "新 token 已寫入 .env（不會顯示）"})
    if a.cmd == "exchange-token":
        secret = env.get("THREADS_APP_SECRET")
        if not secret:
            return emit({"ok": False, "error": "沒有 THREADS_APP_SECRET：短效 token 換長效 token 需要 Threads 的 App Secret（只放 .env）"})
        try:
            body = client.exchange_token(secret)
        except ig_api.IGError as e:
            return emit({"ok": False, "error": str(e)})
        PC.set_env("THREADS_ACCESS_TOKEN", body["access_token"])
        PC.set_env("THREADS_TOKEN_REFRESHED_AT", dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        return emit({"ok": True, "expires_in_s": body.get("expires_in"), "note": "長效 token 已寫入 .env（不會顯示）"})
    if a.cmd == "publish":
        res = publish_thread(Path(a.pack).resolve(), a.confirm, env, client, host, record=not a.no_record, crossreshare_to_ig=a.crossreshare_to_ig)
        res["warnings"] = res["warnings"] + warns
        if a.confirm and res.get("ok") and not a.no_record:
            note = PC.refresh_index(Path(a.pack).resolve())
            if note:
                res["warnings"] = res["warnings"] + [note]
        return emit(PC.compact(res) if a.summary else res)
    if a.cmd == "link-post":
        res = publish_link_post(Path(a.pack).resolve(), a.confirm, env, client)
        res["warnings"] = res["warnings"] + warns
        return emit(PC.compact(res) if a.summary else res)
    if a.cmd == "rollback":
        return emit(rollback(Path(a.pack).resolve(), a.confirm, client))
    if a.cmd == "backfill":
        return emit(backfill(a.confirm, client) | {"warnings": warns})
    if a.cmd == "delete":
        res = {"ok": True, "mode": "delete" if a.confirm else "dry-run", "ids": a.ids, "deleted": []}
        if not a.confirm:
            res["note"] = "dry-run：沒有刪除。加 --confirm（需要 threads_delete 權限；每天 100 次）"
            return emit(res)
        try:
            for i in a.ids:
                client.delete(i)
                res["deleted"].append(i)
        except ig_api.IGError as e:
            res.update(ok=False, error=str(e))
        return emit(res)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""流量追蹤：用 IG 與 Threads 官方 API（唯讀）抓每則已發布貼文的成效與帳號追蹤數，存成快照。

只讀不寫：只呼叫 GET /{id}/insights、GET /{user}（追蹤數）、GET /{user}/threads_insights、
GET /{threads id}/conversation（數自己的回覆）、GET /{threads id}?fields=topic_tag。
憑證只從 .env 讀；**輸出（螢幕、檔案）一律先拿掉 token**：API 回傳的 paging 網址會夾帶 access_token
（2026-11-21 實測外洩過一次），所以回應只取需要的欄位、丟掉 paging，寫出前再用 token 字串與格式各掃一次。

用法（repo 根目錄）：
  uv run python .agents/skills/make-social-post/scripts/insights.py pull            # 抓全部、寫 growth/snapshots/<今天>.json、印表
  uv run python .agents/skills/make-social-post/scripts/insights.py pull --no-write # 只印表
  uv run python .agents/skills/make-social-post/scripts/insights.py table [快照]     # 印某個快照（預設最新）
  uv run python .agents/skills/make-social-post/scripts/insights.py align [--all] [--json]  # 只印第 3／7 天對齊表與對照實驗 E1
pull 與 table 都會固定接著印第 3／7 天對齊表（從所有快照挑發布後最接近第 3、7 天的那份，誤差 1 天內；沒有就是「—」）。
快照內容：posts（輪播＋串文，以觀念 id 為 key）與 videos（publish_reel.py 發的 IG Reels＋Threads Video，
以 video_id 為 key；根目錄 docs/contracts.md 契約 5）。欄位只增不改（舊快照沒有新欄位，讀的時候要容錯）：
  th.replies            API 原值，含自己的連結回覆與回補；th.replies_self 是自己的、th.replies_external 是扣掉之後的
  th_replies_source     api（讀整串對話數的）或 log（對話讀不到，用發佈紀錄推估）
  ig_share_rate／ig_save_rate   分享數、收藏數 ÷ 觸及（0.0123 = 1.23%；沒有觸及就沒有這兩欄）
  th_topic_tag、th_topic_tag_group   貼文實際的標籤與對照實驗 E1 的組別（只有登記在 E1 或發布時帶標籤的貼文才有）
  ig_trial              試用 Reel 的轉正方式（SS_PERFORMANCE／MANUAL；只有 publish_reel.py --trial 發的才有）：只給非追蹤者看，不和一般 Reel 混著比
  link_posts                第二波連結卡（E3，threads_publish.py link-post 發的）：每則的 th 指標、link（含 UTM）、link_clicks_28d
  account.th_views_daily   近 28 天每日 views（日期是美國太平洋時間；complete: false 是還沒過完的那天）
  account.th_clicks        連結點擊 {"7d"／"28d": {total, links}}；API 只有帳號層級，沒有單則
  account.th_demographics  追蹤者輪廓 country／city／age／gender；repo 是公開的，少於 5 人的分組併入 other
流程（什麼時候跑、怎麼變成 insight 與 action）：references/growth-loop.md。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_common as pc  # noqa: E402

ROOT = Path(__file__).resolve().parents[4]
STATE = ROOT / "state"
GROWTH = ROOT / "growth"
SNAP = GROWTH / "snapshots"
EXPERIMENTS = GROWTH / "experiments.md"

IG_METRICS = "views,reach,likes,comments,saved,shares,follows,profile_visits,total_interactions"
TH_METRICS = "views,likes,replies,reposts,quotes,shares"
# Reels 不支援 follows、profile_visits；多一個平均觀看時間。被 API 拒絕時退回基本組
REEL_METRICS = "views,reach,likes,comments,saved,shares,total_interactions,ig_reels_avg_watch_time"
REEL_METRICS_BASIC = "views,reach,likes,comments,saved,shares,total_interactions"
PULL_WORKERS = 4                  # 並行讀取數；逐則讀要 1 分鐘以上
TH_WINDOW_DAYS = 28
CLICK_WINDOWS = (7, 28)
DEMOGRAPHICS = ("country", "city", "age", "gender")
DEMO_MIN, DEMO_TOP = 5, 10        # 少於 5 人的分組不單獨列；每種最多列 10 組
ALIGN_DAYS, ALIGN_TOL = (3, 7), 1.0
E1_RATIO, E1_MIN_PER_GROUP = 1.5, 4   # 對照實驗 E1 的判讀門檻（growth/experiments.md）；每組至少 4 則有第 7 天數字才判
TOKEN_RE = re.compile(r"(IGAA|IGQV|THAA|EAA)[A-Za-z0-9_\-]{20,}")


def scrub(text: str, tokens: list[str]) -> str:
    for t in tokens:
        if t:
            text = text.replace(t, "***")
    return TOKEN_RE.sub("***", text)


def metric_values(body: dict) -> dict:
    """insights 回應 → {指標: 數值}；只取 data，丟掉 paging（paging 網址含 token）。"""
    out = {}
    for m in body.get("data", []) or []:
        v = None
        if m.get("values"):
            v = m["values"][0].get("value")
        elif isinstance(m.get("total_value"), dict):
            v = m["total_value"].get("value")
        out[m.get("name")] = v
    return out


def load_published() -> list[dict]:
    """state/*.yaml → 每個觀念一筆：系列、hook 樣態、兩個平台的發布時間與網址。"""
    import yaml
    rows = []
    for f in sorted(STATE.glob("*.yaml")):
        st = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        posts = [p for p in st.get("posts", []) or [] if isinstance(p, dict)]
        if not posts:
            continue
        r = {"concept": st.get("concept", f.stem)}
        for p in posts:
            k = "ig" if p.get("format") == "ig_carousel" else "th" if p.get("format") == "threads_thread" else None
            if not k:
                continue
            r["series"] = p.get("series_id")
            r["hook_type"] = p.get("hook_type")
            r[f"{k}_url"] = p.get("url")
            r[f"{k}_published_at"] = p.get("published_at")
        rows.append(r)
    return rows


def media_ids() -> tuple[dict, dict]:
    """發佈紀錄 → {觀念: IG media_id}、{觀念: Threads root_id}（後寫的蓋前面；--no-record 的測試發文沒有觀念，不列入）。"""
    ig, th = {}, {}
    for path, key, d in ((STATE / "ig-publish-log.jsonl", "media_id", ig), (STATE / "threads-publish-log.jsonl", "root_id", th)):
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                x = json.loads(line)
            except json.JSONDecodeError:
                continue
            if x.get("concept") and x.get(key):
                d[x["concept"]] = x[key]
    return ig, th


def read_jsonl(path: Path) -> list[dict]:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        try:
            x = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(x, dict):
            out.append(x)
    return out


def threads_log() -> tuple[dict[str, set], dict[str, dict]]:
    """Threads 發佈紀錄 → {根貼文 id: 自己的回覆 id}（連結回覆、逐張串文、回補、影片回覆）、{根貼文 id: 發布時的標籤欄位}。"""
    own: dict[str, set] = {}
    root_of: dict[str, str] = {}
    tags: dict[str, dict] = {}
    for x in read_jsonl(STATE / "threads-publish-log.jsonl"):
        if x.get("format") == "threads_backfill":
            root = root_of.get(x.get("reply_to_id"))
            if root and x.get("reply_id"):
                own[root].add(x["reply_id"])
            continue
        root = x.get("root_id") or x.get("media_id")
        if not root:
            continue
        ids = [i for i in x.get("post_ids") or [] if i != root] + ([x["reply_id"]] if x.get("reply_id") else [])
        own.setdefault(root, set()).update(ids)
        root_of.update({i: root for i in [root, *ids]})
        if x.get("topic_tag_requested"):
            tags[root] = x
    return own, tags


def count_self_replies(client, root: str, logged: set, max_pages: int = 20) -> tuple[int, str]:
    """整串對話裡自己帳號的回覆數。對話讀不到或讀不完就退回發佈紀錄的數量（人在 app 手動回的不會算到）。"""
    own, after = set(), None
    try:
        for _ in range(max_pages):
            q = {"fields": "id,is_reply_owned_by_me", "limit": 100, **({"after": after} if after else {})}
            body = client._call("GET", f"{root}/conversation", q, retry=False)
            own |= {x["id"] for x in body.get("data") or [] if x.get("id") and (x.get("is_reply_owned_by_me") or x["id"] in logged)}
            paging = body.get("paging") or {}
            after = (paging.get("cursors") or {}).get("after")
            if not paging.get("next") or not after:
                return len(own), "api"
    except Exception:       # noqa: BLE001 — 讀不到對話不影響其他指標
        pass
    return len(own | logged), "log"


def threads_metrics(client, root: str, logged: set) -> tuple[dict, str | None]:
    """單則 Threads 指標；有 replies 時加上 replies_self、replies_external（扣自回）。回傳 (指標, 自回數的來源)。"""
    m = metric_values(client._call("GET", f"{root}/insights", {"metric": TH_METRICS}, retry=False))
    if m.get("replies") is None:
        return m, None
    n, src = count_self_replies(client, root, logged) if m["replies"] else (0, "api")
    m["replies_self"] = min(n, m["replies"])      # 指標更新比對話慢時，不讓扣完變負的
    m["replies_external"] = m["replies"] - m["replies_self"]
    return m, src


def ig_rates(ig: dict | None) -> dict:
    """IG 分享率、收藏率：÷ 觸及（看過的帳號數）。沒有觸及或指標就不給，不當成 0。"""
    ig = ig or {}
    if not ig.get("reach"):
        return {}
    return {k: round(ig[m] / ig["reach"], 4) for k, m in (("ig_share_rate", "shares"), ("ig_save_rate", "saved")) if ig.get(m) is not None}


def threads_account(client, now: dt.datetime) -> dict:
    """Threads 帳號層級：每日 views、連結點擊、受眾輪廓。各自獨立，一個失敗不影響其他（記在 th_extra_errors）。"""
    path, out, errs = f"{client._uid()}/threads_insights", {}, {}

    def data(metric, days=None, **extra):
        q = {"metric": metric, **extra}
        if days:
            q.update(since=int((now - dt.timedelta(days=days)).timestamp()), until=int(now.timestamp()))
        for m in client._call("GET", path, q, retry=False).get("data") or []:
            if m.get("name") == metric:
                return m
        raise ValueError(f"回應裡沒有 {metric}")

    def views():
        rows = []
        for v in data("views", TH_WINDOW_DAYS).get("values") or []:
            # 欄位雖然叫 end_time，實測是那一天的起點（2026-12-24 09:01 UTC 發的貼文，瀏覽算在標 12-24T08:00 的那格）
            start = dt.datetime.strptime(v["end_time"], "%Y-%m-%dT%H:%M:%S%z")
            rows.append({"date": v["end_time"][:10], "views": v.get("value"), "complete": start + dt.timedelta(days=1) <= now})
        return rows

    def clicks():
        res = {}
        for n in CLICK_WINDOWS:
            links = [(x.get("link_url"), x.get("value") or 0) for x in data("clicks", n).get("link_total_values") or []]
            res[f"{n}d"] = {"total": sum(c for _, c in links),
                            "links": [{"url": u, "clicks": c} for u, c in sorted(links, key=lambda x: -x[1]) if c]}
        return res

    def demographics():
        res = {}
        for b in DEMOGRAPHICS:
            groups = ((data("follower_demographics", breakdown=b).get("total_value") or {}).get("breakdowns") or [{}])[0].get("results") or []
            pairs = sorted(((x["dimension_values"][0], x["value"]) for x in groups), key=lambda x: -x[1])
            keep = [(k, v) for k, v in pairs if v >= DEMO_MIN][:DEMO_TOP]
            rest = sum(v for _, v in pairs) - sum(v for _, v in keep)
            res[b] = dict(keep) | ({"other": rest} if rest else {})
        return res

    for key, fn in (("th_views_daily", views), ("th_clicks", clicks), ("th_demographics", demographics)):
        try:
            out[key] = fn()
        except Exception as e:       # noqa: BLE001
            errs[key] = str(e)[:160]
    return out | ({"th_extra_errors": errs} if errs else {})


def load_videos() -> list[dict]:
    """發佈紀錄裡 kind: reel／short_video（publish_reel.py）→ 每支影片一筆，以 video_id 為 key（後寫的蓋前面）。"""
    vids: dict[str, dict] = {}
    for path, kind, k in ((STATE / "ig-publish-log.jsonl", "reel", "ig"), (STATE / "threads-publish-log.jsonl", "short_video", "th")):
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                x = json.loads(line)
            except json.JSONDecodeError:
                continue
            vid = x.get("video_id")
            if not vid or not x.get("media_id"):
                continue
            if x.get("kind") == "reel_comment" and k == "ig":
                vids.setdefault(vid, {"video_id": vid})["ig_comment_id"] = x.get("comment_id")
                continue
            if x.get("kind") != kind:
                continue
            r = vids.setdefault(vid, {"video_id": vid})
            r[f"{k}_media_id"] = x["media_id"]
            r[f"{k}_url"] = x.get("permalink")
            r[f"{k}_published_at"] = x.get("timestamp") or None
            if k == "ig" and x.get("comment_id"):
                r["ig_comment_id"] = x["comment_id"]
            if k == "ig" and x.get("trial"):
                r["ig_trial"] = x["trial"]
    return [v for v in vids.values() if v.get("ig_media_id") or v.get("th_media_id")]


def load_link_posts() -> list[dict]:
    """發佈紀錄裡 format: threads_link_post（第二波連結卡）→ 每則一筆，以觀念 id 為 key。"""
    rows = {}
    for x in read_jsonl(STATE / "threads-publish-log.jsonl"):
        if x.get("format") == "threads_link_post" and x.get("concept") and x.get("media_id"):
            rows[x["concept"]] = {"concept": x["concept"], "media_id": x["media_id"], "th_url": x.get("permalink"), "th_published_at": x.get("time"),
                                  "campaign": x.get("campaign"), "link": x.get("link"), "hours_after_carousel": x.get("hours_after_carousel")}
    return list(rows.values())


def utm_clicks(account: dict, medium: str, campaign: str, window: str = "28d") -> int | None:
    """Threads 帳號連結點擊裡，utm_source=threads、指定 medium 與 campaign 的點擊數；沒有點擊資料是 None（不當成 0）。"""
    clicks = (account.get("th_clicks") or {}).get(window)
    if clicks is None:
        return None
    total = 0
    for x in clicks.get("links") or []:
        q = parse_qs(urlsplit(x.get("url") or "").query)
        if (q.get("utm_source"), q.get("utm_medium"), q.get("utm_campaign")) == (["threads"], [medium], [campaign]):
            total += x.get("clicks") or 0
    return total


def experiment_tags() -> dict:
    """growth/experiments.md 的「套用紀錄」表 → {觀念: [action id…]}。第一欄是觀念 id、第三欄是 action id（逗號分隔）。"""
    tags = {}
    if not EXPERIMENTS.exists():
        return tags
    sec = None
    for line in EXPERIMENTS.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sec = line[3:].strip()
            continue
        if not sec or not sec.startswith("套用紀錄") or not line.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"[a-z0-9\-]+", cells[0] or ""):
            tags[cells[0]] = [a.strip() for a in cells[2].split(",") if re.fullmatch(r"[A-Z]\d+", a.strip())]
    return tags


def spec_meta(concept: str) -> dict:
    hits = list((ROOT / "out").glob(f"*/{concept}/_build/spec.json"))
    if not hits:
        return {}
    try:
        s = json.loads(hits[0].read_text(encoding="utf-8"))
    except Exception:
        return {}
    cover = (s.get("slides") or [{}])[0]
    return {"slides": len(s.get("slides") or []),
            "cover": re.sub(r"\[\[|\]\]", "", (cover.get("title") or "")).replace("\n", ""),
            "threads_mode": (s.get("threads") or {}).get("mode")}


def age_days(ts: str | None, now: dt.datetime) -> float | None:
    if not ts:
        return None
    try:
        t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        return None
    return round((now - t).total_seconds() / 86400, 1)


def pull(ig_client, th_client, now: dt.datetime | None = None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    igm, thm = media_ids()
    tags = experiment_tags()
    own, tag_log = threads_log()
    e1 = pc.topic_tag_experiment(EXPERIMENTS)

    def post_row(r: dict) -> dict:
        c = r["concept"]
        row = {**r, **spec_meta(c), "experiments": tags.get(c, [])}
        row["ig_age_days"] = age_days(r.get("ig_published_at"), now)
        row["th_age_days"] = age_days(r.get("th_published_at"), now)
        if c in igm:
            try:
                row["ig"] = metric_values(ig_client._call("GET", f"{igm[c]}/insights", {"metric": IG_METRICS}, retry=False))
                row.update(ig_rates(row["ig"]))
            except Exception as e:
                row["ig_error"] = str(e)[:160]
        if c in thm:
            try:
                row["th"], src = threads_metrics(th_client, thm[c], own.get(thm[c], set()))
                if src:
                    row["th_replies_source"] = src
            except Exception as e:
                row["th_error"] = str(e)[:160]
            logged = tag_log.get(thm[c])
            if logged or c in e1:
                if c in e1:
                    row["th_topic_tag_group"] = e1[c]
                try:
                    row["th_topic_tag"] = th_client._call("GET", thm[c], {"fields": "id,topic_tag"}, retry=False).get("topic_tag")
                except Exception as e:
                    row["th_topic_tag_error"] = str(e)[:160]
                    if logged and logged.get("topic_tag_status") != "unknown":
                        row["th_topic_tag"] = logged.get("topic_tag")
        return row

    def video_row(v: dict) -> dict:
        row = {k: v[k] for k in v if not k.endswith("_media_id")}
        row["ig_age_days"] = age_days(v.get("ig_published_at"), now)
        row["th_age_days"] = age_days(v.get("th_published_at"), now)
        if v.get("ig_media_id"):
            try:
                try:
                    body = ig_client._call("GET", f"{v['ig_media_id']}/insights", {"metric": REEL_METRICS}, retry=False)
                except Exception:
                    body = ig_client._call("GET", f"{v['ig_media_id']}/insights", {"metric": REEL_METRICS_BASIC}, retry=False)
                row["ig"] = metric_values(body)
                row.update(ig_rates(row["ig"]))
            except Exception as e:
                row["ig_error"] = str(e)[:160]
        if v.get("th_media_id"):
            try:
                row["th"], src = threads_metrics(th_client, v["th_media_id"], own.get(v["th_media_id"], set()))
                if src:
                    row["th_replies_source"] = src
            except Exception as e:
                row["th_error"] = str(e)[:160]
        return row

    def link_row(p: dict) -> dict:
        row = {k: v for k, v in p.items() if k != "media_id"} | {"th_age_days": age_days(p["th_published_at"], now)}
        try:
            row["th"], src = threads_metrics(th_client, p["media_id"], own.get(p["media_id"], set()))
            if src:
                row["th_replies_source"] = src
        except Exception as e:
            row["th_error"] = str(e)[:160]
        return row

    with ThreadPoolExecutor(max_workers=PULL_WORKERS) as pool:      # 只是唯讀 GET；map 保持原順序
        posts = list(pool.map(post_row, load_published()))
        videos = list(pool.map(video_row, load_videos()))
        link_posts = list(pool.map(link_row, load_link_posts()))
    account = {}
    try:
        b = ig_client._call("GET", ig_client._uid(), {"fields": "followers_count,media_count"}, retry=False)
        account["ig_followers"] = b.get("followers_count")
    except Exception as e:
        account["ig_error"] = str(e)[:160]
    try:
        account["th_followers"] = metric_values(th_client._call("GET", f"{th_client._uid()}/threads_insights", {"metric": "followers_count"}, retry=False)).get("followers_count")
    except Exception as e:
        account["th_error"] = str(e)[:160]
    account.update(threads_account(th_client, now))
    for p in link_posts:      # 同一個觀念的兩條路徑：連結卡（post）與輪播下的回覆（reply）
        p["link_clicks_28d"] = {m: utm_clicks(account, m, p["campaign"] or "") for m in ("post", "reply")}
    return {"taken_at": now.strftime("%Y-%m-%dT%H:%M:%S%z"), "account": account, "posts": posts, "videos": videos, "link_posts": link_posts}


def cell(v, width: int) -> str:
    return f"{'—' if v is None else v:>{width}}"


def pct(v) -> str | None:
    return None if v is None else f"{v * 100:.1f}%"


def replies_shown(th: dict):
    """扣自回後的回覆數；舊快照沒有這個欄位，顯示原值加 *（含自回）。"""
    if th.get("replies_external") is not None:
        return th["replies_external"]
    return None if th.get("replies") is None else f"{th['replies']}*"


def account_lines(a: dict) -> list[str]:
    out = []
    days = a.get("th_views_daily") or []
    if days:
        out.append("Threads 每日 views（近 7 天，美國太平洋時間）：" + "、".join(f"{d['date'][5:]} {d['views']}{'' if d.get('complete') else '（未滿一天）'}" for d in days[-7:]))
    if a.get("th_clicks"):
        out.append("Threads 連結點擊：" + "、".join(f"近 {k[:-1]} 天 {v['total']}" for k, v in a["th_clicks"].items()))
        out += [f"  {x['clicks']:>3}  {x['url']}" for x in (a["th_clicks"].get("7d") or {}).get("links", [])[:5]]
    for k, v in (a.get("th_demographics") or {}).items():
        out.append(f"Threads 追蹤者 {k}：" + "、".join(f"{g} {n}" for g, n in list(v.items())[:6]))
    out += [f"抓不到 {k}：{e}" for k, e in (a.get("th_extra_errors") or {}).items()]
    return out


def table(snap: dict) -> str:
    a = snap.get("account", {})
    lines = [f"快照 {snap.get('taken_at')}｜IG 追蹤 {a.get('ig_followers')}｜Threads 追蹤 {a.get('th_followers')}", *account_lines(a)]

    def section(head: str, rows: list[dict], key: str, ig_keys: tuple, tail) -> None:
        lines.append(head)
        for p in sorted(rows, key=lambda p: p.get("ig_published_at") or p.get("th_published_at") or ""):
            i, t = p.get("ig") or {}, p.get("th") or {}
            if not i and not t:
                continue
            rate = ig_rates(i)      # 舊快照沒有存比率，現算
            lines.append(f"{(p.get('ig_published_at') or p.get('th_published_at') or '')[:10]:10} {p[key][:40]:40} {cell(p.get('ig_age_days'), 5)} | "
                         f"{cell(i.get('views'), 5)} {cell(i.get('reach'), 4)} " + " ".join(cell(i.get(k), 3) for k in ig_keys)
                         + f" {cell(pct(rate.get('ig_share_rate')), 6)} {cell(pct(rate.get('ig_save_rate')), 6)} | "
                         f"{cell(t.get('views'), 5)} {cell(t.get('likes'), 3)} {cell(replies_shown(t), 4)} {cell(t.get('shares'), 3)}{tail(p)}")

    th_head = f"{'TH看':>5} {'讚':>3} {'回':>4} {'享':>3}"
    section(f"{'發布日':10} {'觀念':40} {'天':>5} | {'IG看':>5} {'觸及':>4} {'讚':>3} {'藏':>3} {'享':>3} {'追':>3} {'訪':>3} {'分享率':>6} {'收藏率':>6} | {th_head} | 實驗",
            snap.get("posts", []), "concept", ("likes", "saved", "shares", "follows", "profile_visits"),
            lambda p: f" | {','.join(p.get('experiments') or [])}")
    vids = [v for v in snap.get("videos", []) if v.get("ig") or v.get("th")]
    if vids:
        lines.append("")
        section(f"{'發布日':10} {'影片（Reels／Threads Video）':40} {'天':>5} | {'IG看':>5} {'觸及':>4} {'讚':>3} {'藏':>3} {'享':>3} {'留':>3} {'分享率':>6} {'收藏率':>6} | {th_head}",
                vids, "video_id", ("likes", "saved", "shares", "comments"), lambda v: "")
    if snap.get("link_posts"):
        lines += ["", f"{'發布日':10} {'第二波連結卡（E3）':40} {'天':>5} | {th_head} | 近 28 天點擊：連結卡／輪播回覆（只算帶 UTM 的）"]
        for p in snap["link_posts"]:
            t, c = p.get("th") or {}, p.get("link_clicks_28d") or {}
            lines.append(f"{(p.get('th_published_at') or '')[:10]:10} {p['concept'][:40]:40} {cell(p.get('th_age_days'), 5)} | {cell(t.get('views'), 5)} {cell(t.get('likes'), 3)} "
                         f"{cell(replies_shown(t), 4)} {cell(t.get('shares'), 3)} | {cell(c.get('post'), 1)}／{cell(c.get('reply'), 1)}")
    lines.append("回＝Threads 回覆數，已扣掉自己的回覆；加 * 是舊快照，還含自己的回覆。分享率、收藏率＝÷ 觸及。")
    return "\n".join(lines)


# ---------------------------------------------------------------- 第 3／7 天對齊表與對照實驗 E1
def load_snapshots(current: dict | None = None) -> list[dict]:
    """所有快照（依時間）；current（剛抓的、可能沒寫檔）取代同一天的檔案。"""
    by_day = {}
    for f in sorted(SNAP.glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        by_day[s["taken_at"][:10]] = s
    if current:
        by_day[current["taken_at"][:10]] = current
    return [by_day[k] for k in sorted(by_day)]


def align(snaps: list[dict]) -> list[dict]:
    """每則貼文／影片一列：兩個平台各自挑年齡最接近第 3、7 天的快照（差 ALIGN_TOL 天內），沒有就是 None，不內插、不拿別天的充數。"""
    rows: dict[tuple, dict] = {}
    for s in snaps:
        for kind, key in (("posts", "concept"), ("videos", "video_id")):
            for p in s.get(kind) or []:
                r = rows.setdefault((kind, p[key]), {"kind": kind, "id": p[key], "ig": dict.fromkeys(ALIGN_DAYS), "th": dict.fromkeys(ALIGN_DAYS)})
                r["published"] = p.get("ig_published_at") or p.get("th_published_at") or ""
                r["th_age_days"] = p.get("th_age_days")
                if "th_topic_tag" in p:
                    r["topic_tag"] = p["th_topic_tag"]
                for plat in ("ig", "th"):
                    m, age = p.get(plat), p.get(f"{plat}_age_days")
                    if not m or age is None:
                        continue
                    for d in ALIGN_DAYS:
                        old = r[plat][d]
                        if abs(age - d) <= ALIGN_TOL and (old is None or abs(age - d) < abs(old["age"] - d)):
                            r[plat][d] = {"age": age, **m, **(ig_rates(m) if plat == "ig" else {})}
    return sorted(rows.values(), key=lambda r: (r["kind"], r["published"]))


def med(vals: list) -> float | None:
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), 4) if vals else None


ALIGN_COLS = (("ig", "views", 6), ("ig", "reach", 5), ("ig", "ig_share_rate", 6), ("ig", "ig_save_rate", 6), ("th", "views", 6), ("th", "replies", 5), ("th", "shares", 4))


def align_table(rows: list[dict], limit: int | None = 20) -> str:
    heads = ("IG看", "觸及", "分享率", "收藏率", "TH看", "回", "享")
    lines = [f"第 3／7 天對齊表（各取發布後第 3、7 天 ±{ALIGN_TOL:g} 天內最接近的快照；— 是沒有那幾天的快照）"]
    for kind, name in (("posts", "觀念"), ("videos", "影片")):
        every = [r for r in rows if r["kind"] == kind]
        if not every:
            continue
        shown = every[-limit:] if limit else every
        lines.append(f"{'發布日':10} {name:40}" + "".join(f" | 第 {d} 天 " + " ".join(f"{h:>{w}}" for h, (_, _, w) in zip(heads, ALIGN_COLS)) for d in ALIGN_DAYS))

        def fmt(get) -> str:
            out = ""
            for d in ALIGN_DAYS:
                vals = [get(plat, d, k) for plat, k, _ in ALIGN_COLS]
                out += " |        " + " ".join(cell(pct(v) if k.endswith("_rate") else v, w) for v, (_, k, w) in zip(vals, ALIGN_COLS))
            return out

        for r in shown:
            lines.append(f"{r['published'][:10]:10} {r['id'][:40]:40}" + fmt(lambda plat, d, k, r=r: replies_shown(r[plat][d] or {}) if k == "replies" else (r[plat][d] or {}).get(k)))
        lines.append(f"{'':10} {'中位數（全部 ' + str(len(every)) + ' 則有數字的）':40}"
                     + fmt(lambda plat, d, k: med([(r[plat][d] or {}).get("replies_external" if k == "replies" else k) for r in every])))
        if len(shown) < len(every):
            lines.append(f"（只列最近 {len(shown)} 則；全部用 align --all）")
    return "\n".join(lines)


def e1_summary(rows: list[dict], registry: dict[str, str]) -> dict | None:
    """對照實驗 E1（Threads topic_tag）：兩組第 7 天 Threads views 中位數與倍數。
    實際標籤和組別不符（被平台丟掉、對照組卻有標籤）或讀不到標籤的不計入，列在 excluded。"""
    if not registry:
        return None
    by_id = {r["id"]: r for r in rows if r["kind"] == "posts"}
    vals: dict[str, list] = {"有": [], "無": []}
    excluded, waiting = [], []
    for c, g in registry.items():
        r = by_id.get(c)
        if r is None or r.get("th_age_days") is None:
            waiting.append(c)
        elif "topic_tag" not in r:
            excluded.append(f"{c}（讀不到標籤）")
        elif bool(r["topic_tag"]) != (g == "有"):
            excluded.append(f"{c}（{'標籤沒有生效' if g == '有' else '對照組卻有標籤 ' + str(r['topic_tag'])}）")
        elif (r["th"][7] or {}).get("views") is not None:
            vals[g].append(r["th"][7]["views"])
        elif r["th_age_days"] > 7 + ALIGN_TOL:
            excluded.append(f"{c}（沒有第 7 天的快照）")
        else:
            waiting.append(c)
    # 第 6 天起就有「第 7 天」的數字，但還會被更接近的快照取代：等每則都滿 7 天才判
    waiting += [c for c in registry if c in by_id and c not in waiting and (by_id[c].get("th_age_days") or 0) < 7]
    m = {g: med(v) for g, v in vals.items()}
    ratio = round(m["有"] / m["無"], 2) if m["有"] is not None and m["無"] else None
    if waiting:
        verdict = "收集中"
    elif ratio is None or min(len(v) for v in vals.values()) < E1_MIN_PER_GROUP:
        verdict = "樣本不足"
    else:
        verdict = "保留" if m["有"] >= E1_RATIO * m["無"] else "不保留"
    return {"n": {g: len(v) for g, v in vals.items()}, "median_d7_views": m, "ratio": ratio, "verdict": verdict,
            "waiting": waiting, "excluded": excluded}


def e1_text(s: dict | None) -> str:
    if not s:
        return ""
    m, n = s["median_d7_views"], s["n"]
    return "\n".join([f"對照實驗 E1（Threads topic_tag，第 7 天 views 中位數）：有標籤 {cell(m['有'], 1)}（{n['有']} 則）、無標籤 {cell(m['無'], 1)}（{n['無']} 則）、"
                      f"倍數 {cell(s['ratio'], 1)}（門檻 {E1_RATIO}）→ {s['verdict']}" + (f"，還在等 {len(s['waiting'])} 則" if s["waiting"] else "")]
                     + [f"  不計入：{x}" for x in s["excluded"]])


def align_report(current: dict | None = None, limit: int | None = 20) -> str:
    rows = align(load_snapshots(current))
    return "\n".join(x for x in ("", align_table(rows, limit), "", e1_text(e1_summary(rows, pc.topic_tag_experiment(EXPERIMENTS)))) if x is not None).rstrip()


def clients():
    import ig_api
    import threads_api as TA
    env = pc.load_env()
    ig = ig_api.IGClient(env["IG_ACCESS_TOKEN"], env.get("IG_USER_ID"), version=env.get("IG_API_VERSION") or ig_api.API_VERSION)
    th = TA.ThreadsClient(env["THREADS_ACCESS_TOKEN"], env.get("THREADS_USER_ID"), version=env.get("THREADS_API_VERSION") or TA.API_VERSION)
    return ig, th, [env.get("IG_ACCESS_TOKEN", ""), env.get("THREADS_ACCESS_TOKEN", "")]


def safe_dump(obj, tokens: list[str]) -> str:
    s = json.dumps(obj, ensure_ascii=False, indent=1)
    s = scrub(s, tokens)
    if TOKEN_RE.search(s) or any(t and t in s for t in tokens):
        raise RuntimeError("輸出裡還有 token 的樣子，不寫出")
    return s


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pull")
    p.add_argument("--no-write", action="store_true")
    t = sub.add_parser("table")
    t.add_argument("snapshot", nargs="?")
    al = sub.add_parser("align")
    al.add_argument("--all", action="store_true", help="列出全部貼文（預設最近 20 則）")
    al.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "align":
        if a.json:
            rows = align(load_snapshots())
            print(safe_dump({"rows": rows, "e1": e1_summary(rows, pc.topic_tag_experiment(EXPERIMENTS))}, []))
        else:
            print(align_report(limit=None if a.all else 20))
        return 0
    if a.cmd == "table":
        f = Path(a.snapshot) if a.snapshot else max(SNAP.glob("*.json"))
        print(table(json.loads(f.read_text(encoding="utf-8"))))
        print(align_report())
        return 0
    ig, th, toks = clients()
    snap = pull(ig, th)
    text = safe_dump(snap, toks)
    if not a.no_write:
        SNAP.mkdir(parents=True, exist_ok=True)
        out = SNAP / f"{snap['taken_at'][:10]}.json"
        out.write_text(text + "\n", encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")
    clean = json.loads(text)
    print(scrub(table(clean) + "\n" + align_report(clean), toks))
    return 0


if __name__ == "__main__":
    sys.exit(main())

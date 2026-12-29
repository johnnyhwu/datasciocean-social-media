#!/usr/bin/env python3
"""insights.py 回歸測試：不連網。用假的 client 確認
1. paging 網址裡的 token 不會進輸出（2026-11-21 實際外洩過一次）
2. 指標解析（values / total_value）
3. experiments.md 的 action id 會帶進快照
4. 故意做壞：輸出裡殘留 token 樣式 → safe_dump 拒絕寫出
5. Threads 帳號層級（每日 views、clicks、輪廓）、扣自回、IG 比率、第 3／7 天對齊表、對照實驗 E1；契約 5 舊欄位不變
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/make-social-post/scripts"))
import insights as I  # noqa: E402

FAILS = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)


TOK_IG = "IGAA" + "x" * 40
TOK_TH = "THAA" + "y" * 40


class FakeIG:
    def _uid(self):
        return "111"

    def _call(self, method, path, params, retry=True):
        assert method == "GET"
        if path == "111":
            return {"followers_count": 1700, "id": "111"}
        return {"data": [{"name": "views", "values": [{"value": 99}]}, {"name": "follows", "values": [{"value": 1}]}],
                "paging": {"next": f"https://graph.instagram.com/x?access_token={TOK_IG}"}}


class FakeTH:
    def _uid(self):
        return "222"

    def _call(self, method, path, params, retry=True):
        assert method == "GET"
        if path.endswith("threads_insights"):
            return {"data": [{"name": "followers_count", "total_value": {"value": 600}}],
                    "paging": {"previous": f"https://graph.threads.net/v1.0/222/threads_insights?access_token={TOK_TH}"}}
        return {"data": [{"name": "views", "values": [{"value": 1234}]}, {"name": "shares", "values": [{"value": 7}]}],
                "paging": {"next": f"https://graph.threads.net/x?access_token={TOK_TH}"}}


class RichTH:
    """Threads 假 client：回應形狀照 2026-12-26 實際讀到的（clicks 是 link_total_values、輪廓是 breakdowns、對話有分頁）。"""

    def __init__(self, replies=5, conversation_ok=True, account_ok=True, tag=None, tag_ok=True):
        self.replies, self.conversation_ok, self.account_ok, self.tag, self.tag_ok = replies, conversation_ok, account_ok, tag, tag_ok
        self.calls = []

    def _uid(self):
        return "222"

    def _call(self, method, path, params, retry=True):
        assert method == "GET", "insights 只能讀"
        self.calls.append((path, dict(params)))
        m = params.get("metric")
        if path == "222/threads_insights":
            if m == "followers_count":
                return {"data": [{"name": m, "total_value": {"value": 600}}]}
            if not self.account_ok:
                raise RuntimeError(f"HTTP 403 access_token={TOK_TH}")
            if m == "views":
                return {"data": [{"name": m, "values": [{"value": 311, "end_time": "2026-11-09T08:00:00+0000"}, {"value": 62, "end_time": "2026-11-10T08:00:00+0000"}]}]}
            if m == "clicks":
                n = 3 if params["until"] - params["since"] > 8 * 86400 else 1
                return {"data": [{"name": m, "link_total_values": [{"value": 0, "link_url": "https://a/0"}, {"value": n, "link_url": "https://a/1"}, {"value": 4, "link_url": "https://a/4"}]}]}
            if m == "follower_demographics":
                return {"data": [{"name": m, "total_value": {"breakdowns": [{"dimension_keys": [params["breakdown"]], "results": [
                    {"dimension_values": ["GH"], "value": 1}, {"dimension_values": ["TW"], "value": 526}, {"dimension_values": ["DE"], "value": 2}]}]}}]}
        if path.endswith("/conversation"):
            if not self.conversation_ok:
                raise RuntimeError("HTTP 500")
            if "after" not in params:      # 第 1 頁：連結回覆（自己）、別人
                return {"data": [{"id": "r2", "is_reply_owned_by_me": True}, {"id": "x1", "is_reply_owned_by_me": False}],
                        "paging": {"cursors": {"after": "CUR"}, "next": f"https://graph.threads.net/x?access_token={TOK_TH}"}}
            return {"data": [{"id": "r3", "is_reply_owned_by_me": True}, {"id": "manual", "is_reply_owned_by_me": True}, {"id": "x2"}], "paging": {"cursors": {"after": "END"}}}
        if params.get("fields") == "id,topic_tag":
            if not self.tag_ok:
                raise RuntimeError("HTTP 500")
            return {"id": path, **({"topic_tag": self.tag} if self.tag else {})}
        return {"data": [{"name": "views", "values": [{"value": 100}]}, {"name": "replies", "values": [{"value": self.replies}]}]}


class RateIG(FakeIG):
    def _call(self, method, path, params, retry=True):
        if path == "111":
            return {"followers_count": 1700}
        return {"data": [{"name": k, "values": [{"value": v}]} for k, v in (("views", 300), ("reach", 80), ("saved", 2), ("shares", 1))]}


E1_HEAD = "# x\n\n## 套用紀錄\n\n| 觀念 | 發布日 | actions | 做了什麼 |\n|---|---|---|---|\n\n## 對照實驗 E1：Threads topic_tag\n\n| # | 觀念 | 預定發布日 | 組別 | 建議標籤 |\n|---|---|---|---|---|\n"


def new_metrics():
    import datetime as dt
    now = dt.datetime(2026, 11, 11, tzinfo=dt.timezone.utc)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "state").mkdir(); (d / "growth").mkdir()
        (d / "state" / "c1.yaml").write_text("concept: c1\nposts:\n- format: ig_carousel\n  url: u\n  published_at: 2026-11-01T00:00:00+0000\n- format: threads_thread\n  url: t\n  published_at: 2026-11-01T00:00:00+0000\n", encoding="utf-8")
        (d / "state" / "ig-publish-log.jsonl").write_text(json.dumps({"concept": "c1", "media_id": "m1"}) + "\n", encoding="utf-8")
        log = [{"concept": "c1", "format": "threads_thread", "root_id": "r1", "post_ids": ["r1", "r2"], "topic_tag_requested": "LLM", "topic_tag": "LLM", "topic_tag_status": "kept"},
               {"concept": "c1", "format": "threads_backfill", "reply_id": "r3", "reply_to_id": "r2", "targets": ["z"]},
               {"kind": "short_video", "video_id": "v1", "media_id": "tv1", "reply_id": "tvr"}]
        (d / "state" / "threads-publish-log.jsonl").write_text("\n".join(json.dumps(x) for x in log) + "\n", encoding="utf-8")
        (d / "growth" / "experiments.md").write_text(E1_HEAD + "| 1 | `c1` | 2026-11-01 | 有 | LLM |\n", encoding="utf-8")
        I.ROOT, I.STATE, I.GROWTH, I.SNAP, I.EXPERIMENTS = d, d / "state", d / "growth", d / "growth" / "snapshots", d / "growth" / "experiments.md"

        own, tags = I.threads_log()
        check("自己的回覆 id：連結回覆＋回補歸到根貼文、影片回覆歸到影片", own == {"r1": {"r2", "r3"}, "tv1": {"tvr"}} and list(tags) == ["r1"])
        th = RichTH(tag="LLM")
        snap = I.pull(RateIG(), th, now=now)
        text = I.safe_dump(snap, [TOK_IG, TOK_TH])
        p, a = snap["posts"][0], snap["account"]
        check("扣自回：跨頁數出 3 則自己的（含人在 app 手動回的），原值 replies 不變",
              (p["th"]["replies"], p["th"]["replies_self"], p["th"]["replies_external"], p["th_replies_source"]) == (5, 3, 2, "api"))
        check("影片也扣自回", snap["videos"][0]["th"].get("replies_external") == 2)
        check("對話分頁：用 cursor 拿第 2 頁，沒有 next 就停", [c[1].get("after") for c in th.calls if c[0] == "r1/conversation"] == [None, "CUR"])
        check("IG 分享率、收藏率＝÷ 觸及", (p["ig_share_rate"], p["ig_save_rate"]) == (0.0125, 0.025))
        check("沒有觸及 → 不給比率（不當成 0）", I.ig_rates({"shares": 1, "reach": 0}) == {} and I.ig_rates(None) == {})
        check("每日 views：日期、數值、未滿一天的標出來", a["th_views_daily"] == [{"date": "2026-11-09", "views": 311, "complete": True}, {"date": "2026-11-10", "views": 62, "complete": False}])
        check("clicks：7／28 天各自加總，只留有點擊的連結、多的在前",
              a["th_clicks"]["7d"] == {"total": 5, "links": [{"url": "https://a/4", "clicks": 4}, {"url": "https://a/1", "clicks": 1}]} and a["th_clicks"]["28d"]["total"] == 7)
        check("輪廓：四種都有，少於 5 人的併入 other（不寫出 GH、DE）", set(a["th_demographics"]) == set(I.DEMOGRAPHICS) and a["th_demographics"]["country"] == {"TW": 526, "other": 3})
        check("每則貼文實際的標籤與組別", p["th_topic_tag"] == "LLM" and p["th_topic_tag_group"] == "有")
        check("新欄位也不含 token、不含別人的回覆 id", TOK_TH not in text and "access_token" not in text and "x1" not in text)
        tbl = I.table(json.loads(text))
        check("表格印出點擊、每日 views、輪廓、比率", all(s in tbl for s in ("近 7 天 5", "11-09 311", "TW 526", "1.2%", "2.5%")))

        # 故意做壞
        p = I.pull(RateIG(), RichTH(conversation_ok=False), now=now)["posts"][0]
        check("抓得到：對話讀不到 → 退回發佈紀錄的 2 則並標 log", (p["th"]["replies_self"], p["th"]["replies_external"], p["th_replies_source"]) == (2, 3, "log"))
        p = I.pull(RateIG(), RichTH(replies=1), now=now)["posts"][0]
        check("抓得到：指標比對話慢 → 扣完不會是負的", p["th"]["replies_external"] == 0 and p["th"]["replies_self"] == 1)
        th = RichTH(replies=0)
        p = I.pull(RateIG(), th, now=now)["posts"][0]
        check("沒有回覆 → 不多打對話 API", p["th"]["replies_external"] == 0 and not [c for c in th.calls if c[0].endswith("/conversation")])
        s = I.pull(RateIG(), RichTH(account_ok=False), now=now)
        check("抓得到：帳號層級失敗 → 記在 th_extra_errors，追蹤數與貼文照樣有",
              set(s["account"]["th_extra_errors"]) == {"th_views_daily", "th_clicks", "th_demographics"} and s["account"]["th_followers"] == 600 and s["posts"][0]["th"]["views"] == 100)
        check("抓得到：錯誤訊息夾帶 token → 寫出前抹掉", TOK_TH not in I.safe_dump(s, []) and TOK_TH not in I.safe_dump(s, [TOK_TH]))
        p = I.pull(RateIG(), RichTH(tag=None), now=now)["posts"][0]
        check("抓得到：標籤後來不見了 → 以現在讀到的為準（None），不沿用發布紀錄", "th_topic_tag" in p and p["th_topic_tag"] is None)
        p = I.pull(RateIG(), RichTH(tag_ok=False), now=now)["posts"][0]
        check("標籤讀不到 → 用發布時回讀的結果，並記錯誤", p["th_topic_tag"] == "LLM" and p["th_topic_tag_error"])


def link_posts():
    """第二波連結卡（E3）：進快照、點擊依 utm_medium 分開、不影響輪播那一列。"""
    import datetime as dt
    now = dt.datetime(2026, 11, 11, tzinfo=dt.timezone.utc)
    url = lambda m, c="s-c1", s="threads": f"https://datasciocean.com/a?utm_source={s}&utm_medium={m}&utm_campaign={c}"
    acc = {"th_clicks": {"28d": {"total": 0, "links": [{"url": url("post"), "clicks": 5}, {"url": url("reply"), "clicks": 2}, {"url": url("post", "s-c2"), "clicks": 9},
                                                         {"url": url("post", s="youtube"), "clicks": 7}, {"url": "https://datasciocean.com/a", "clicks": 3}]}}}
    check("點擊分流：只算同 medium、同 campaign、來自 threads 的", (I.utm_clicks(acc, "post", "s-c1"), I.utm_clicks(acc, "reply", "s-c1"), I.utm_clicks(acc, "reply", "s-c2")) == (5, 2, 0))
    check("沒有點擊資料 → None，不當成 0", I.utm_clicks({}, "post", "s-c1") is None)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "state").mkdir()
        (d / "state" / "c1.yaml").write_text("concept: c1\nposts:\n- format: threads_thread\n  url: t\n  published_at: 2026-11-01T00:00:00+0000\n", encoding="utf-8")
        log = [{"concept": "c1", "format": "threads_thread", "root_id": "r1", "post_ids": ["r1", "r2"]},
               {"time": "2026-11-04T00:00:00+0000", "concept": "c1", "format": "threads_link_post", "media_id": "L1", "permalink": "p", "campaign": "s-c1", "link": url("post"), "hours_after_carousel": 30}]
        (d / "state" / "threads-publish-log.jsonl").write_text("\n".join(json.dumps(x) for x in log) + "\n", encoding="utf-8")
        old = I.ROOT, I.STATE, I.GROWTH, I.SNAP, I.EXPERIMENTS
        I.ROOT, I.STATE, I.GROWTH, I.SNAP, I.EXPERIMENTS = d, d / "state", d / "growth", d / "growth" / "snapshots", d / "growth" / "experiments.md"
        check("連結卡的紀錄不會蓋掉輪播的 id", I.media_ids()[1] == {"c1": "r1"})
        th = RichTH()
        snap = json.loads(I.safe_dump(I.pull(RateIG(), th, now=now), [TOK_IG, TOK_TH]))
        lp = snap["link_posts"][0]
        check("快照 link_posts：指標、年齡、連結、兩條路徑的點擊；輪播照舊在 posts",
              len(snap["link_posts"]) == 1 and lp["th"]["views"] == 100 and lp["th_age_days"] == 7.0 and lp["link"] == url("post") and lp["link_clicks_28d"] == {"post": 0, "reply": 0}
              and [p["concept"] for p in snap["posts"]] == ["c1"] and "r1/insights" in [c[0] for c in th.calls])
        check("印表有連結卡區塊；舊快照沒有 link_posts 不當機", "第二波連結卡" in I.table(snap) and "第二波連結卡" not in I.table({k: v for k, v in snap.items() if k != "link_posts"}))
        lp2 = I.pull(RateIG(), RichTH(account_ok=False), now=now)["link_posts"][0]
        check("讀不到帳號點擊 → None，指標照抓", lp2["link_clicks_28d"] == {"post": None, "reply": None} and lp2["th"]["views"] == 100)
        I.ROOT, I.STATE, I.GROWTH, I.SNAP, I.EXPERIMENTS = old


def align_and_e1():
    def snap(day, *posts):
        return {"taken_at": f"2026-11-{day:02d}T00:00:00+0000", "account": {}, "posts": list(posts), "videos": []}

    def post(c, age, views, **kw):
        return {"concept": c, "ig_published_at": "2026-11-01T00:00:00+0000", "ig_age_days": age, "th_age_days": age,
                "ig": {"views": views, "reach": 50, "saved": 1, "shares": 2}, "th": {"views": views, "replies": 3, "shares": 0}, **kw}

    rows = I.align([snap(3, post("a", 2.1, 10)), snap(4, post("a", 3.2, 20)), snap(7, post("a", 5.9, 30)), snap(9, post("a", 8.1, 40))])
    a = rows[0]
    check("對齊：第 3 天挑最接近的快照（3.2 天，不是 2.1 天）", a["th"][3]["views"] == 20 and a["ig"][3]["age"] == 3.2)
    check("抓得到：第 7 天只有 5.9 與 8.1 天 → 沒有數字，不拿別天充數", a["th"][7] is None and a["ig"][7] is None)
    check("舊快照沒有比率 → 對齊時現算", a["ig"][3]["ig_share_rate"] == 0.04)
    txt = I.align_table(rows)
    check("對齊表：舊快照的回覆數標 *（含自回）、沒有的是 —", "3*" in txt and "—" in txt and "4.0%" in txt)
    check("中位數不把含自回的舊回覆數混進來", "*" not in next(l for l in txt.splitlines() if "中位數" in l))
    check("沒有任何快照也不當機", isinstance(I.align_table(I.align([])), str))
    old = I.table(snap(3, post("a", 2.1, 10)) | {"account": {"ig_followers": 1, "th_followers": 2}})
    check("舊快照（沒有新欄位）照樣印得出來", "3*" in old and "IG 追蹤 1" in old)
    for f in sorted((ROOT / "growth" / "snapshots").glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        I.table(s); I.align([s])
    check("repo 裡所有真實快照都讀得過（契約 5 向後相容）", True)

    with tempfile.TemporaryDirectory() as d:
        I.SNAP = Path(d)
        (I.SNAP / "2026-11-03.json").write_text(json.dumps(snap(3, post("a", 2.1, 10))), encoding="utf-8")
        check("剛抓的快照取代同一天的檔案", [s["posts"][0]["th"]["views"] for s in I.load_snapshots(snap(3, post("a", 2.5, 99)))] == [99])

    # 對照實驗 E1
    reg = {f"t{i}": "有" for i in range(6)} | {f"n{i}": "無" for i in range(6)}
    def world(tv, nv, age=7.0, **over):
        ps = [post(c, age, tv if g == "有" else nv, th_topic_tag="LLM" if g == "有" else None) for c, g in reg.items()]
        for x in ps:
            x.update(over.get(x["concept"], {}))
        return I.align([snap(8, *ps)])
    s = I.e1_summary(world(150, 100), reg)
    check("E1：剛好 1.5 倍 → 保留", s["verdict"] == "保留" and s["ratio"] == 1.5 and s["n"] == {"有": 6, "無": 6})
    check("E1：1.49 倍 → 不保留", I.e1_summary(world(149, 100), reg)["verdict"] == "不保留")
    check("E1：6.5 天（還會被第 7 天的取代）→ 收集中，不提早判", I.e1_summary(world(300, 100, age=6.5), reg)["verdict"] == "收集中")
    check("E1：有貼文還沒發 → 收集中", I.e1_summary(world(300, 100)[:-1], reg)["verdict"] == "收集中")
    s = I.e1_summary(world(150, 100, t0={"th_topic_tag": None}, n0={"th_topic_tag": "engineering"}), reg)
    check("抓得到：標籤被平台丟掉、對照組卻有標籤 → 不計入並列出原因", s["n"] == {"有": 5, "無": 5} and len(s["excluded"]) == 2 and "沒有生效" in s["excluded"][0] and "engineering" in s["excluded"][1])
    s = I.e1_summary(world(150, 100, **{f"t{i}": {"th_topic_tag": None} for i in range(3)}), reg)
    check("抓得到：某組不到 4 則 → 樣本不足，不硬判", s["verdict"] == "樣本不足")
    check("沒有登記表 → 不印實驗", I.e1_summary([], {}) is None and I.e1_text(None) == "")


def main():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "state").mkdir()
        (d / "state" / "demo-concept.yaml").write_text(
            "concept: demo-concept\nposts:\n- format: ig_carousel\n  series_id: demo\n  url: https://ig/p/1\n  published_at: 2026-11-01T00:00:00+0000\n  hook_type: 讀者疑問\n"
            "- format: threads_thread\n  series_id: demo\n  url: https://th/p/1\n  published_at: 2026-11-01T00:05:00+0000\n  hook_type: 讀者疑問\n", encoding="utf-8")
        (d / "state" / "ig-publish-log.jsonl").write_text(json.dumps({"concept": "demo-concept", "media_id": "m1"}) + "\n{bad json\n"
            + json.dumps({"kind": "reel", "video_id": "v001-demo", "media_id": "rm1", "permalink": "https://ig/reel/1", "timestamp": "2026-11-05T00:00:00+0000"}) + "\n"
            + json.dumps({"kind": "reel", "video_id": "v002-trial", "media_id": "rm2", "permalink": "https://ig/reel/2", "timestamp": "2026-11-05T00:00:00+0000", "trial": "MANUAL"}) + "\n"
            + json.dumps({"kind": "reel_comment", "video_id": "v001-demo", "media_id": "rm1", "comment_id": "c9"}) + "\n", encoding="utf-8")
        (d / "state" / "threads-publish-log.jsonl").write_text(json.dumps({"concept": "demo-concept", "root_id": "r1"}) + "\n" + json.dumps({"root_id": "test-no-concept"}) + "\n"
            + json.dumps({"kind": "short_video", "video_id": "v001-demo", "media_id": "tv1", "reply_id": "r2", "permalink": "https://th/v/1", "timestamp": "2026-11-05T00:01:00+0000"}) + "\n", encoding="utf-8")
        (d / "growth").mkdir()
        (d / "growth" / "experiments.md").write_text("# x\n\n## 套用紀錄\n\n| 觀念 | 發布日 | actions | 做了什麼 |\n|---|---|---|---|\n| `demo-concept` | 2026-11-01 | A1, A3 | 測試 |\n\n## 判讀紀錄\n\n| 2026-11-21 | x | A9 | 1 | y | z |\n", encoding="utf-8")
        I.ROOT, I.STATE, I.GROWTH, I.SNAP, I.EXPERIMENTS = d, d / "state", d / "growth", d / "growth" / "snapshots", d / "growth" / "experiments.md"
        import datetime as dt
        snap = I.pull(FakeIG(), FakeTH(), now=dt.datetime(2026, 11, 11, tzinfo=dt.timezone.utc))
        text = I.safe_dump(snap, [TOK_IG, TOK_TH])
        check("輸出不含 IG token", TOK_IG not in text)
        check("輸出不含 Threads token", TOK_TH not in text)
        check("輸出沒有 paging", "paging" not in text and "access_token" not in text)
        p = snap["posts"][0]
        check("IG 指標解析", p["ig"] == {"views": 99, "follows": 1})
        check("Threads 指標解析", p["th"] == {"views": 1234, "shares": 7})
        check("帳號追蹤數（IG 欄位、Threads total_value）", {k: snap["account"].get(k) for k in ("ig_followers", "th_followers")} == {"ig_followers": 1700, "th_followers": 600})
        check("發布天數", p["ig_age_days"] == 10.0)
        check("action id 帶進快照（判讀紀錄的 A9 不算）", p["experiments"] == ["A1", "A3"])
        check("沒有觀念的測試發文不列入", I.media_ids()[1] == {"demo-concept": "r1"})
        # 契約 5：publish_reel.py 發的 Reels＋Threads Video 以 video_id 為 key 進快照
        vids = snap.get("videos") or []
        check("Reels＋Threads Video 進快照（以 video_id 為 key、一支一筆）", sorted(v["video_id"] for v in vids) == ["v001-demo", "v002-trial"])
        by = {v["video_id"]: v for v in vids}
        check("試用 Reel 進快照時標出 ig_trial；一般 Reel 沒有這個欄位", by["v002-trial"].get("ig_trial") == "MANUAL" and "ig_trial" not in by["v001-demo"])
        v = vids[0] if vids else {}
        check("影片的 IG／Threads 指標與網址", v.get("ig") == {"views": 99, "follows": 1} and v.get("th") == {"views": 1234, "shares": 7}
              and v.get("ig_url") == "https://ig/reel/1" and v.get("th_url") == "https://th/v/1")
        check("影片的補留言紀錄帶進快照", v.get("ig_comment_id") == "c9")
        check("影片不混進 posts（觀念 id）", [p["concept"] for p in snap["posts"]] == ["demo-concept"])
        check("快照不輸出內部 media id", "rm1" not in json.dumps(vids) and "tv1" not in json.dumps(vids))
        tbl = I.table(json.loads(text))
        check("表格列出影片", "v001-demo" in tbl)
        check("表格列出貼文與 action", "demo-concept" in tbl and "A1,A3" in tbl)
        # 故意做壞：有 token 樣式但不是已知 token
        bad = {"x": "THAA" + "z" * 30}
        check("scrub 會抹掉未知但像 token 的字串", "THAA" not in I.scrub(json.dumps(bad), []))
        try:
            I.safe_dump({"x": TOK_IG.lower().replace("igaa", "IGAA")}, [])
            check("safe_dump 抹掉格式相符的 token", True)
        except RuntimeError:
            check("safe_dump 抹掉格式相符的 token", False)
    new_metrics()
    link_posts()
    align_and_e1()
    print("全部通過" if not FAILS else f"{len(FAILS)} 項失敗")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

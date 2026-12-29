"""Threads 發佈（threads_api.py、threads_publish.py）的回歸測試。全部用假的 transport，**不連網、不發文**。

「故意做壞」：超過 500 字、圖片網址抓不到、已發布過、沒有 token、串文發到一半失敗（必須能從下一則繼續、不重複發）、
內容在發到一半後被改、錯誤訊息夾帶 token 或 app secret，都必須被擋下或正確處理。
用法（repo 根目錄）：uv run python tests/test_threads_publish.py
"""
import contextlib
import datetime as dt
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/make-social-post/scripts"))

from PIL import Image  # noqa: E402

import hosting  # noqa: E402
import ig_api  # noqa: E402
import threads_api as TA  # noqa: E402
import threads_publish as TP  # noqa: E402

TOKEN, SECRET = "THAAsecretTOKEN123", "appSECRET456"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  {detail}"))
    if not ok:
        FAILS.append(name)


class Fake:
    def __init__(self, fail_on_create=None, statuses=None, tags=None, link="ECHO", info_ok=True, scopes=(), cross=None):
        self.scopes, self.cross = scopes, cross      # scopes：token 權限（"ERR"＝查不到）；cross：發佈回應的 crossreshare_to_ig_status（None＝沒有這個欄位）
        self.link, self.info_ok, self.sent_link = link, info_ok, None      # link：回讀到的連結卡（"ECHO"＝和送出的一樣、None＝平台丟掉、"ERR"＝讀取失敗）
        self.tags = list(tags or [])      # 依序回讀到的標籤：字串、None（平台丟掉）、"ERR"（讀取失敗）；用完沿用最後一個
        self.calls, self.c, self.p = [], 0, 0
        self.fail_on_create, self.statuses = fail_on_create, list(statuses or [])
        self.creates = 0

    def __call__(self, method, url, params):
        self.calls.append((method, url, dict(params)))
        path = url.split("/v1.0/", 1)[-1]
        if method == "DELETE":
            return 200, {"success": True, "deleted_id": path}
        if path.endswith("/threads_publish"):
            self.p += 1
            return 200, {"id": f"P{self.p}", **({"crossreshare_to_ig_status": self.cross} if self.cross and self.p == 1 else {})}
        if path.endswith("debug_token"):
            if self.scopes == "ERR":
                return 400, {"error": {"code": 100, "message": f"nope access_token={TOKEN}"}}
            return 200, {"data": {"is_valid": True, "scopes": list(self.scopes)}}
        if path.endswith("/threads"):
            self.creates += 1
            if self.fail_on_create == self.creates:
                return 400, {"error": {"code": 100, "message": f"bad request access_token={TOKEN}"}}
            self.c += 1
            self.sent_link = params.get("link_attachment", self.sent_link)
            return 200, {"id": f"C{self.c}"}
        if path.startswith("C"):
            return 200, {"status": self.statuses.pop(0) if self.statuses else "FINISHED"}
        if path.startswith("P") and params.get("fields") == "id,topic_tag":
            t = (self.tags.pop(0) if len(self.tags) > 1 else self.tags[0]) if self.tags else None
            if t == "ERR":
                return 400, {"error": {"code": 100, "message": f"nope access_token={TOKEN}"}}
            return 200, {"id": path, **({"topic_tag": t} if t else {})}
        if path.startswith("P") and params.get("fields") == "id,link_attachment_url":
            if self.link == "ERR":
                return 400, {"error": {"code": 100, "message": f"nope access_token={TOKEN}"}}
            got = self.sent_link if self.link == "ECHO" else self.link
            return 200, {"id": path, **({"link_attachment_url": got} if got else {})}
        if path.startswith("P") and not self.info_ok:
            return 400, {"error": {"code": 100, "message": f"nope access_token={TOKEN}"}}
        if path.startswith("P"):
            return 200, {"permalink": "https://www.threads.net/@x/post/ABC", "timestamp": "2026-10-07T08:00:00+0000"}
        if path.endswith("threads_publishing_limit"):
            return 200, {"data": [{"quota_usage": 1, "config": {"quota_total": 250}}]}
        return 200, {}


class H(hosting.Host):
    def upload(self, p):
        return f"https://example.test/{Path(p).parent.parent.parent.name}/{Path(p).name}"


def opener_ok(req, timeout=0):
    class R:
        headers = {"Content-Type": "image/jpeg"}
        def __enter__(s): return s
        def __exit__(s, *a): return False
        def read(s, n=-1): return b"\xff\xd8\xff" + b"0" * 50
    return R()


def opener_404(req, timeout=0):
    raise hosting.urllib.error.HTTPError(req.full_url, 404, "nf", {}, io.BytesIO(b""))


def fake_pack(base: Path, slides=(3, 4), text="正文"):
    pack = base / "out" / "s" / "fake-thread"
    (pack / "_build").mkdir(parents=True)
    (pack / "ig" / "jpg").mkdir(parents=True)
    spec = {"concept": "fake-thread", "series": "s", "lang": "zh-TW", "hook": {"style": "反直覺斷言"}, "slides": [],
            "threads": {"body": {"text": text, "refs": ["結構"]},
                        "items": [{"slide": n, "text": f"第 {n} 張的串文", "refs": ["結構"]} for n in slides],
                        "last": {"text": "最後一則\n文章：example.com", "refs": ["結構"], "link": "https://example.com/post/"}},
            "caption": {"first": "x", "nav": "y", "hashtags": []}}
    (pack / "_build" / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    for n in slides:
        Image.new("RGB", (1080, 1350), (240, 224, 192)).save(pack / "ig" / "jpg" / f"{n:02d}.jpg", "JPEG", quality=90)
    return pack


def fake_carousel_pack(base: Path, n=3):
    """輪播模式：spec 的 threads.mode 是 carousel、沒有 items；每張投影片一張 JPEG。"""
    pack = base / "out" / "s" / "fake-carousel"
    (pack / "_build").mkdir(parents=True)
    (pack / "ig" / "jpg").mkdir(parents=True)
    spec = {"concept": "fake-carousel", "series": "s", "lang": "zh-TW", "hook": {"style": "讀者疑問"},
            "slides": [{"layout": "text"} for _ in range(n)],
            "threads": {"mode": "carousel", "body": {"text": "輪播正文", "refs": ["結構"]},
                        "last": {"text": "最後一則\n文章：example.com", "refs": ["結構"], "link": "https://example.com/post/"}},
            "caption": {"first": "x", "nav": "y", "hashtags": []}}
    (pack / "_build" / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    for i in range(1, n + 1):
        Image.new("RGB", (1080, 1350), (240, 224, 192)).save(pack / "ig" / "jpg" / f"{i:02d}.jpg", "JPEG", quality=90)
    return pack


def kinds(fk):
    return [("create" if x[1].endswith("/threads") else "publish") for x in fk.calls if x[0] == "POST"]


def client(fk, sleeps=None):
    return TA.ThreadsClient(TOKEN, "U1", transport=fk, sleep=(sleeps.append if sleeps is not None else (lambda s: None)))


def set_threads(pack: Path, **kw) -> Path:
    f = pack / "_build" / "spec.json"
    sp = json.loads(f.read_text(encoding="utf-8"))
    for k, v in kw.items():
        if k == "text":
            sp["threads"]["body"]["text"] = v
        else:
            sp["threads"][k] = v
    f.write_text(json.dumps(sp, ensure_ascii=False), encoding="utf-8")
    return pack


def topic_tag_cases(tmp: Path, env: dict, logs: list):
    """topic_tag（2026-12-27，對照實驗 E1）：選填、只放根貼文、送出前檢查、發布後回讀。"""
    gets = lambda fk: [x for x in fk.calls if x[2].get("fields") == "id,topic_tag"]
    posts_of = lambda fk: [x for x in fk.calls if x[0] == "POST"]
    creates_of = lambda fk: [x[2] for x in posts_of(fk) if x[1].endswith("/threads")]
    n = iter(range(100))
    pack = lambda **kw: set_threads(fake_carousel_pack(tmp / f"tag{next(n)}", 3), **kw)

    for ok in ("LLM", "Context Engineering", "人工智慧", "字" * 50):
        check(f"標籤格式正確（必須通過，測誤殺）：{ok[:20]}", TA.topic_tag_problems(ok) == [])
    for bad, want in (("", "是空的"), ("  ", "是空的"), ("字" * 51, "超過 50"), ("Node.js", "不允許的字元"), ("R&D", "不允許的字元"), ("#LLM", "不要寫 #"),
                      ("LLM,RAG", "多個標籤"), ("LLM、RAG", "多個標籤"), (["LLM"], "一個字串"), (" LLM", "空白"), ("a\nb", "換行")):
        check(f"抓得到：壞標籤 {str(bad)[:12]!r}", any(want in p for p in TA.topic_tag_problems(bad)), TA.topic_tag_problems(bad))
    check("正文的 # 會變成標籤：抓得到 #engineering；網址的 #、純數字 #1 不算",
          TA.inline_tags("公司 #engineering 頻道") == ["engineering"] and TA.inline_tags("看 https://a.com/x#part 第 #1 名 C# 語言") == [])

    # 沒有標籤：和以前一模一樣
    fk = Fake()
    r = TP.publish_thread(pack(), True, env, client(fk), H(), fetch=opener_ok)
    check("沒寫 topic_tag：請求沒有這個參數、不回讀、紀錄沒有標籤欄位（向後相容）",
          r["ok"] and all("topic_tag" not in c for c in creates_of(fk)) and not gets(fk) and not any(k.startswith("topic_tag") for k in logs[-1]) and r["warnings"] == [], r)
    pk = pack()
    plan = TP.plan_thread(pk, H())
    plan_old = {k: v for k, v in plan.items() if k not in ("topic_tag", "warnings")}
    check("沒有標籤時指紋和舊版相同（發到一半的能續發）；有標籤時不同",
          TP.fingerprint(plan, "v1.0", "U1") == TP.fingerprint(plan_old, "v1.0", "U1") != TP.fingerprint(plan | {"topic_tag": "LLM"}, "v1.0", "U1"))

    # dry-run 預覽
    fk = Fake()
    r = TP.publish_thread(pack(topic_tag="LLM"), False, env, client(fk), H(), fetch=opener_ok)
    s = TP.PC.compact(r)
    check("dry-run：預覽標籤（完整版與 --summary），只在根貼文，沒有 POST",
          r["ok"] and r["topic_tag"] == s["topic_tag"] == "LLM" and [q["params"].get("topic_tag") for q in r["requests"]] == ["LLM", None]
          and s["requests"][0]["topic_tag"] == "LLM" and not posts_of(fk), r.get("problems"))
    for bad in ("R&D", ["LLM", "RAG"]):
        fk = Fake()
        r = TP.publish_thread(pack(topic_tag=bad), True, env, client(fk), H(), fetch=opener_ok)
        check(f"抓得到：壞標籤 {bad!r} → --confirm 也不發", not r["ok"] and not posts_of(fk) and any("topic_tag" in p for p in r["problems"]), r["problems"])
    fk = Fake()
    r = TP.publish_thread(pack(topic_tag="LLM", text="公司 #engineering 頻道"), True, env, client(fk), H(), fetch=opener_ok)
    check("抓得到：正文的 # 和 topic_tag 衝突 → 不發", not r["ok"] and not posts_of(fk) and any("衝突" in p for p in r["problems"]), r["problems"])
    r = TP.publish_thread(pack(text="公司 #engineering 頻道"), False, env, client(Fake()), H(), fetch=opener_ok)
    check("沒有 topic_tag 但正文有 # → 警告會自動變成標籤", r["ok"] and any("#engineering" in w for w in r["warnings"]), r["warnings"])

    # 發布＋回讀
    fk = Fake(tags=["llm"])
    r = TP.publish_thread(pack(topic_tag="LLM"), True, env, client(fk), H(), fetch=opener_ok)
    check("--confirm：標籤只在輪播本體（子項與回覆都沒有）", r["ok"] and [c.get("topic_tag") for c in creates_of(fk)] == [None] * 3 + ["LLM", None], creates_of(fk))
    check("回讀到標籤（大小寫不同也算）→ kept、沒有警告、寫進紀錄",
          r["topic_tag_check"]["status"] == "kept" and r["warnings"] == [] and (logs[-1]["topic_tag_requested"], logs[-1]["topic_tag"], logs[-1]["topic_tag_status"]) == ("LLM", "llm", "kept"), r)
    fk, sl = Fake(tags=[None, "LLM"]), []
    r = TP.publish_thread(pack(topic_tag="LLM"), True, env, client(fk, sl), H(), fetch=opener_ok)
    check("第一次還沒讀到、第二次讀到 → kept（等 5 秒再讀）", r["topic_tag_check"]["status"] == "kept" and len(gets(fk)) == 2 and sl.count(5) == 1, r["topic_tag_check"])
    for tags, status in (([None], "dropped"), (["別的"], "changed"), (["ERR"], "unknown")):
        fk = Fake(tags=tags)
        r = TP.publish_thread(pack(topic_tag="LLM"), True, env, client(fk), H(), fetch=opener_ok)
        check(f"抓得到：回讀結果 {status} → 警告＋寫進紀錄；貼文算發布成功、不重發、不刪除、不含 token",
              r["ok"] and r["topic_tag_check"]["status"] == logs[-1]["topic_tag_status"] == status and any("不要重發" in w for w in r["warnings"])
              and len(r["post_ids"]) == 2 and not [x for x in fk.calls if x[0] == "DELETE"] and TOKEN not in json.dumps([r, logs[-1]], ensure_ascii=False), r)

    # 對照實驗 E1 的分組
    orig = TP.PC.topic_tag_experiment
    dry = lambda **kw: TP.publish_thread(pack(**kw), False, env, client(Fake()), H(), fetch=opener_ok)["warnings"]
    TP.PC.topic_tag_experiment = lambda path=None: {"fake-carousel": "有"}
    check("抓得到：E1「有標籤」組卻沒寫標籤 → 警告", any("有標籤" in w for w in dry()) and dry(topic_tag="LLM") == [])
    TP.PC.topic_tag_experiment = lambda path=None: {"fake-carousel": "無"}
    check("抓得到：E1「無標籤」組卻寫了標籤、或正文有 # → 警告", any("無標籤" in w for w in dry(topic_tag="LLM")) and any("污染" in w for w in dry(text="去 #AI 頻道")) and dry() == [])
    TP.PC.topic_tag_experiment = orig
    reg = orig()
    check("growth/experiments.md 的 E1 登記表：12 則、有／無各 6、依序交替", len(reg) == 12 and [g for g in reg.values()] in (["有", "無"] * 6, ["無", "有"] * 6), reg)
    import re
    sec = (ROOT / "growth/experiments.md").read_text(encoding="utf-8").split("## 對照實驗 E1", 1)[1].split("\n## ", 1)[0]
    cells = [[c.strip().strip("`") for c in l.strip("|").split("|")] for l in sec.splitlines() if re.match(r"\| \d+ \|", l)]
    check("登記表的建議標籤格式都正確；「無」組沒有建議標籤", all((TA.topic_tag_problems(c[4]) == []) if c[3] == "有" else c[4] == "—" for c in cells) and len(cells) == 12, cells)

    # 客戶端
    fk = Fake()
    c = client(fk)
    for name, kw in (("壞標籤", {"topic_tag": "a.b"}), ("輪播子項帶標籤", {"topic_tag": "LLM", "carousel_item": True})):
        try:
            c.create_post("IMAGE", image_url="u", **kw); caught = False
        except ig_api.IGError:
            caught = True
        check(f"抓得到：create_post {name} → 送出前就擋", caught and not fk.calls)


def crossreshare_cases(tmp: Path, env: dict, logs: list):
    """跨發 IG 限時動態（2026-12-29，對照實驗 E6）：預設關閉、只放根貼文、dry-run 查權限、記錄平台回報的結果。"""
    OK = ("threads_basic", "threads_content_publish", "threads_share_to_instagram")
    n = iter(range(100))
    pack = lambda **kw: set_threads(fake_carousel_pack(tmp / f"x{next(n)}", 2), **kw)
    posts_of = lambda fk: [x for x in fk.calls if x[0] == "POST"]
    creates_of = lambda fk: [x[2] for x in posts_of(fk) if x[1].endswith("/threads")]
    asked = lambda fk: [x for x in fk.calls if x[1].endswith("debug_token")]
    go = lambda pk, confirm, fk, on=True: TP.publish_thread(pk, confirm, env, client(fk), H(), fetch=opener_ok, crossreshare_to_ig=on)
    orig = TP.PC.crossreshare_experiment
    TP.PC.crossreshare_experiment = lambda path=None: ["fake-carousel"]

    fk = Fake()
    r = go(pack(), True, fk, on=False)
    check("跨發預設關閉：請求沒有這個參數、不查權限、紀錄沒有這個欄位（向後相容）",
          r["ok"] and r["crossreshare_to_ig"] is False and all("crossreshare_to_ig" not in c for c in creates_of(fk)) and not asked(fk)
          and "crossreshare_to_ig_status" not in logs[-1] and "crossreshare_to_ig_status" not in r and r["warnings"] == [], r)
    plan = TP.plan_thread(pack(), H())
    check("沒開跨發時指紋不變；開了就不同",
          TP.fingerprint(plan, "v1.0", "U1") == TP.fingerprint(plan | {"crossreshare_to_ig": False}, "v1.0", "U1") != TP.fingerprint(plan | {"crossreshare_to_ig": True}, "v1.0", "U1"))

    fk = Fake(scopes=OK)
    r = go(pack(), False, fk)
    s = TP.PC.compact(r)
    check("跨發 dry-run：預覽只在根貼文（完整版與 --summary）、有查權限、沒有任何 POST",
          r["ok"] and r["warnings"] == [] and [q["params"].get("crossreshare_to_ig") for q in r["requests"]] == [True, None]
          and s["crossreshare_to_ig"] is True and s["requests"][0]["crossreshare_to_ig"] is True and len(asked(fk)) == 1 and not posts_of(fk), r)
    for confirm in (False, True):
        fk = Fake(scopes=OK[:2])
        r = go(pack(), confirm, fk)
        check(f"抓得到：token 沒有跨發權限 → 擋下（confirm={confirm}）", not r["ok"] and not posts_of(fk) and any("threads_share_to_instagram" in p for p in r["problems"]), r["problems"])
    r = go(pack(), False, Fake(scopes="ERR"))
    check("查不到權限 → 警告（停下來問人）、不含 token", r["ok"] and any("查不到 token 權限" in w for w in r["warnings"]) and TOKEN not in json.dumps(r, ensure_ascii=False), r["warnings"])
    r = TP.publish_thread(pack(), False, env, None, H(), fetch=opener_ok, crossreshare_to_ig=True)
    check("沒有 token 的 dry-run → 警告無法檢查權限、不當機", r["ok"] and any("無法檢查" in w for w in r["warnings"]), r["warnings"])

    fk = Fake(scopes=OK, cross="SUCCESS")
    r = go(pack(), True, fk)
    check("跨發 --confirm：參數只在輪播本體（子項與回覆都沒有），送的是字串 true",
          r["ok"] and [c.get("crossreshare_to_ig") for c in creates_of(fk)] == [None, None, "true", None], creates_of(fk))
    check("跨發 SUCCESS → 沒有警告、寫進紀錄", r["crossreshare_to_ig_status"] == logs[-1]["crossreshare_to_ig_status"] == "SUCCESS" and r["warnings"] == [], r)
    for cross, status in (("FAILED", "FAILED"), (None, "unknown")):
        fk = Fake(scopes=OK, cross=cross)
        r = go(pack(), True, fk)
        check(f"抓得到：跨發結果 {status} → 警告＋寫進紀錄；Threads 算發布成功、不重發、不刪除",
              r["ok"] and logs[-1]["crossreshare_to_ig_status"] == status and any("不要重發" in w for w in r["warnings"]) and len(r["post_ids"]) == 2
              and not [x for x in fk.calls if x[0] == "DELETE"], r)

    fk = Fake(scopes=OK, fail_on_create=3)      # 2 張子項之後，輪播本體被拒（例如沒有連結 IG）
    r = go(pack(), True, fk)
    check("抓得到：平台拒絕建立跨發的貼文 → 什麼都沒發、提示檢查連結的 IG、不含 token",
          not r["ok"] and r["published_ids"] == [] and "連結 IG" in r["hint"] and TOKEN not in json.dumps(r, ensure_ascii=False), r)

    pk = pack()
    r = go(pk, True, Fake(scopes=OK, cross="FAILED", fail_on_create=4))      # 根貼文已發，回覆失敗
    check("根貼文發出、回覆失敗 → 跨發結果先存進進度檔", not r["ok"] and r["crossreshare_to_ig_status"] == "FAILED" and TP.load_progress(pk)["crossreshare_to_ig_status"] == "FAILED", r)
    fk = Fake(scopes=OK)
    r = go(pk, True, fk, on=False)
    check("抓得到：續發時漏了 --crossreshare-to-ig → 擋下並說明", not r["ok"] and not posts_of(fk) and any("--crossreshare-to-ig" in p for p in r["problems"]), r["problems"])
    fk = Fake(scopes=OK)
    r = go(pk, True, fk)
    check("續發：只補回覆、不重複跨發，紀錄保留第一次的結果", r["ok"] and kinds(fk) == ["create", "publish"] and "crossreshare_to_ig" not in creates_of(fk)[0]
          and logs[-1]["crossreshare_to_ig_status"] == "FAILED", r)

    TP.PC.crossreshare_experiment = lambda path=None: []
    r = go(pack(), False, Fake(scopes=OK))
    check("抓得到：沒登記在 E6 → 警告", r["ok"] and any("E6" in w for w in r["warnings"]), r["warnings"])
    TP.PC.crossreshare_experiment = orig
    f = tmp / "exp.md"
    f.write_text("## 對照實驗 E6：x\n\n| # | 觀念 | 日 | 組別 |\n|---|---|---|---|\n| 1 | `aa-bb` | — | 有 |\n| 2 | `cc-dd` | — | 無 |\n\n## 對照實驗 E7\n| 1 | `ee-ff` | — | 有 |\n", encoding="utf-8")
    check("E6 登記表解析：只回傳跨發組", orig(f) == ["aa-bb"], orig(f))
    others = set(TP.PC.topic_tag_experiment()) | {c[1] for c in TP.PC.experiment_rows("E2")} | set(TP.PC.link_post_experiment())
    check("E6 的貼文不能和 E1～E3 重疊（跨發會改變 Threads 看數）", not {c[1] for c in TP.PC.experiment_rows("E6")} & others)

    fk = Fake()
    for name, kw in (("回覆", {"reply_to_id": "P1"}), ("輪播子項", {"carousel_item": True})):
        try:
            client(fk).create_post("IMAGE", image_url="u", crossreshare_to_ig=True, **kw); caught = False
        except ig_api.IGError:
            caught = True
        check(f"抓得到：create_post {name}帶跨發 → 送出前就擋", caught and not fk.calls)

    # CLI：參數要真的傳到 publish_thread，而且預設是 False
    seen, saved = [], (TP.publish_thread, TP.PC.load_env)
    TP.publish_thread = lambda *a, **k: (seen.append(k["crossreshare_to_ig"]), {"ok": True, "warnings": []})[1]
    TP.PC.load_env = lambda *a, **k: {}
    with contextlib.redirect_stdout(io.StringIO()):
        TP.main(["publish", "out/x/y"]); TP.main(["publish", "out/x/y", "--crossreshare-to-ig"])
    TP.publish_thread, TP.PC.load_env = saved
    check("CLI：預設 False，加 --crossreshare-to-ig 才是 True", seen == [False, True], seen)


def link_post_cases(tmp: Path, env: dict, logs: list):
    """第二波「原生文字＋連結卡」（2026-12-27，對照實驗 E3）：預設 dry-run、滿 24 小時、不重複、UTM、回讀。"""
    NOW = dt.datetime(2026, 12, 29, 12, tzinfo=dt.timezone.utc)
    ART = "https://datasciocean.com/ai-concept/x/"
    WANT = ART + "?utm_source=threads&utm_medium=post&utm_campaign=s-fake-carousel"
    LP = {"text": "換一個角度：第二波的原生文字，講一個取捨。", "refs": ["c1"], "link": ART}
    posts_of = lambda fk: [x for x in fk.calls if x[0] == "POST"]
    n = iter(range(100))
    nolog = tmp / "no-log.jsonl"
    pack = lambda lp=LP, **kw: set_threads(fake_carousel_pack(tmp / f"lp{next(n)}", 2), **({"link_post": lp} if lp is not None else {}), **kw)
    saved = TP.ST.load, TP.PC.link_post_experiment
    orig_reg = TP.PC.link_post_experiment

    def carousel(hours):
        t = (NOW - dt.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%S+0000") if hours is not None else None
        TP.ST.load = lambda c: {"formats": {}, "posts": [{"format": "threads_thread", "url": "https://t/root", "published_at": t}] if t else []}

    def go(pk, confirm=False, fk=None, fetch=opener_ok, log=nolog, cl=True):
        fk = fk or Fake()
        return TP.publish_link_post(pk, confirm, env, client(fk) if cl else None, fetch=fetch, now=NOW, log_path=log), fk

    TP.PC.link_post_experiment = lambda path=None: ["fake-carousel"]
    carousel(30)
    r, fk = go(pack())
    s = TP.PC.compact(r)
    check("連結卡 dry-run：純文字、連結帶 utm_medium=post、沒有任何 POST、沒有問題與警告",
          r["ok"] and r["mode"] == "dry-run" and r["requests"][0]["params"] == {"media_type": "TEXT", "text": LP["text"], "link_attachment": WANT} and not posts_of(fk) and r["warnings"] == [], r)
    check("連結卡 --summary 看得到全文與連結", s["requests"][0]["text"] == LP["text"] and s["requests"][0]["link_attachment"] == WANT, s)
    r, _ = go(pack({k: v for k, v in LP.items() if k != "link"}, last={"text": "x", "refs": ["結構"], "link": ART}))
    check("沒寫 link → 用最後一則回覆的文章", r["ok"] and r["requests"][0]["params"]["link_attachment"] == WANT, r)
    seen = []
    go(pack(), fetch=lambda req, timeout=0: (seen.append(req.full_url), opener_ok(req))[1])
    check("檢查文章時用沒有 UTM 的網址（不污染流量統計）", seen == [ART], seen)

    r, fk = go(pack(), True)
    creates = [x[2] for x in posts_of(fk) if x[1].endswith("/threads")]
    check("連結卡 --confirm：只建一則 TEXT、不是回覆、沒有標籤；發佈一次",
          r["ok"] and len(creates) == 1 and creates[0]["link_attachment"] == WANT and not {"reply_to_id", "topic_tag", "image_url"} & set(creates[0]) and kinds(fk) == ["create", "publish"], (r, creates))
    check("連結卡紀錄：用 media_id，沒有 root_id／post_ids（不會蓋掉輪播的 id）、連結 kept",
          logs[-1]["format"] == "threads_link_post" and logs[-1]["media_id"] == "P1" and not {"root_id", "post_ids"} & set(logs[-1]) and logs[-1]["link_status"] == "kept" and r["link_check"]["status"] == "kept", logs[-1])
    lg = tmp / "lp-log.jsonl"
    lg.write_text(json.dumps({"concept": "fake-carousel", "format": "threads_thread", "root_id": "R", "post_ids": ["R", "R2"]}) + "\n" + json.dumps(logs[-1]) + "\n", encoding="utf-8")
    check("連結卡發過之後，rollback／回補找到的仍是輪播那串", TP.last_logged_ids("fake-carousel", lg) == ["R", "R2"])
    r, fk = go(pack(), True, log=lg)
    check("抓得到：連結卡已發過 → 不重複發", not r["ok"] and not posts_of(fk) and any("已經發過" in p for p in r["problems"]), r["problems"])

    for link, status in ((None, "dropped"), ("https://datasciocean.com/other/", "changed"), ("ERR", "unknown")):
        k = len(logs)
        r, fk = go(pack(), True, Fake(link=link))
        check(f"抓得到：連結卡回讀 {status} → 警告、寫進紀錄、算發布成功、不重發、不含 token",
              r["ok"] and len(logs) == k + 1 and logs[-1]["link_status"] == status and any("不要重發" in w for w in r["warnings"]) and kinds(fk) == ["create", "publish"]
              and TOKEN not in json.dumps([r, logs[-1]], ensure_ascii=False), r)
    k = len(logs)
    r, _ = go(pack(), True, Fake(info_ok=False))
    check("發出去後讀不到網址 → 照樣留紀錄（才擋得住重發）", r["ok"] and len(logs) == k + 1 and logs[-1]["media_id"] == "P1" and logs[-1]["permalink"] is None, r)
    k = len(logs)
    r, _ = go(pack(), True, Fake(fail_on_create=1))
    check("抓得到：建立失敗 → 不寫紀錄、錯誤不含 token", not r["ok"] and len(logs) == k and TOKEN not in json.dumps(r, ensure_ascii=False), r)
    r, _ = go(pack(), True, cl=False)
    check("連結卡沒有 token → 不發、不當機", not r["ok"] and "沒有 token" in r["error"])

    for name, lp, want in (
            ("沒有 link_post", None, "沒有 threads.link_post"), ("文字空白", {**LP, "text": " "}, "沒有文字"), ("超過 500 字", {**LP, "text": "字" * 501}, "超過 500"),
            ("文字放了網址", {**LP, "text": "看 https://a.com/x"}, "不能放網址"), ("文字放了裸網域", {**LP, "text": "看 datasciocean.com/x"}, "不能放網址"),
            ("文字有 #", {**LP, "text": "去 #AI 頻道"}, "自動當成標籤"), ("帶 topic_tag", {**LP, "topic_tag": "LLM"}, "不放 topic_tag"),
            ("別人的網域", {**LP, "link": "https://example.com/post/"}, "文章頁"), ("只連首頁", {**LP, "link": "https://datasciocean.com/"}, "文章頁"),
            ("http 不是 https", {**LP, "link": "http://datasciocean.com/a/"}, "文章頁"), ("自己寫 UTM", {**LP, "link": ART + "?utm_source=x"}, "不要自己寫 UTM"),
            ("不是網址", {**LP, "link": "datasciocean"}, "http(s)"), ("重貼輪播正文", {**LP, "text": "輪播正文"}, "重疊率")):
        r, fk = go(pack(lp), True)
        check(f"抓得到：連結卡{name} → --confirm 也不發", not r["ok"] and not posts_of(fk) and any(want in p for p in r["problems"]), r["problems"])
    r, fk = go(pack(), True, fetch=opener_404)
    check("抓得到：文章 404 → 不發", not r["ok"] and not posts_of(fk) and any("HTTP 404" in p for p in r["problems"]), r["problems"])
    carousel(None)
    r, fk = go(pack(), True)
    check("抓得到：輪播還沒發 → 不發", not r["ok"] and not posts_of(fk) and any("還沒發布" in p for p in r["problems"]), r["problems"])
    carousel(23.5)
    r, fk = go(pack(), True)
    check("抓得到：輪播未滿 24 小時 → 不發", not r["ok"] and not posts_of(fk) and any("還沒滿 24" in p for p in r["problems"]), r["problems"])
    for h, warn in ((24, False), (48, False), (49, True)):
        carousel(h)
        r, _ = go(pack())
        check(f"輪播發布 {h} 小時：{'警告不計入配對' if warn else '沒有警告'}", r["ok"] and bool(r["warnings"]) == warn, (r["problems"], r["warnings"]))
    carousel(30)
    TP.PC.link_post_experiment = lambda path=None: []
    r, _ = go(pack())
    check("抓得到：沒登記在 E3 → 警告", r["ok"] and any("E3" in w for w in r["warnings"]), r["warnings"])
    TP.ST.load, TP.PC.link_post_experiment = saved

    # 輪播的計畫與指紋不受 link_post 影響（發到一半的能續發）
    a, b = pack(None), pack()
    pa, pb = TP.plan_thread(a, H()), TP.plan_thread(b, H())
    strip = lambda p: [{k: v for k, v in x.items() if k not in ("children",)} for x in p["posts"]]
    check("寫了 link_post 不影響輪播：則數、內容一樣", strip(pa) == strip(pb) and len(pb["posts"]) == 2 and not pb["problems"], pb["problems"])
    fk = Fake()
    try:
        client(fk).create_post("CAROUSEL", children=["C1", "C2"], link_attachment=ART); caught = False
    except ig_api.IGError:
        caught = True
    check("抓得到：create_post 把連結卡放在非純文字貼文 → 送出前就擋（以前是默默丟掉）", caught and not fk.calls)

    import build_package as BP
    d = json.loads((b / "_build" / "spec.json").read_text(encoding="utf-8"))
    md = BP.threads_md(d, "t")
    check("threads/post.md 有第二波的文字與連結；沒寫就沒有這一段", LP["text"] in md and ART in md and "第二波" not in BP.threads_md(json.loads((a / "_build" / "spec.json").read_text(encoding="utf-8")), "t"))

    reg = orig_reg()
    e1 = TP.PC.topic_tag_experiment()
    tags = [e1[c] for c in reg if c in e1]
    check("growth/experiments.md 的 E3 登記表：6 組、不重複；和 E1 重疊的有／無標籤各半", len(reg) == 6 == len(set(reg)) and tags.count("有") == tags.count("無"), (reg, tags))
    e2 = TP.PC.experiment_rows("E2")
    rag, agent = [c[1] for c in e2 if c[3] == "RAG"], [c[1] for c in e2 if c[3] == "Agent"]
    check("growth/experiments.md 的 E2 登記表：RAG 4 則、Agent 8 則；RAG 不在 E1；和 E3 不重疊",
          (len(rag), len(agent)) == (4, 8) and not set(rag) & set(e1) and not set(rag + agent) & set(reg), (rag, agent))
    check("E2 的 8 則 Agent 有／無標籤各 4（標籤效果不會只偏一邊）", [e1.get(c) for c in agent].count("有") == 4 == [e1.get(c) for c in agent].count("無"))
    cards = ROOT / "concept-wiki" / "wiki" / "concepts"
    check("E2、E3 登記的觀念都有卡", all((cards / f"{c}.md").exists() for c in rag + agent + reg))


def main():
    env = {}
    recs, logs = [], []
    TP.ST.record = lambda *a: recs.append(a)
    TP.log_publish = lambda e, path=None: logs.append(e)
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        check("emoji 以 UTF-8 位元組計、一般字元算 1", TP.threads_len("好") == 1 and TP.threads_len("😀") == 4)
        pack = fake_pack(tmp / "a")
        plan = TP.plan_thread(pack, H())
        check("計畫：正文(TEXT) → 2 則附圖(IMAGE) → 最後一則(TEXT 附連結)",
              [p["media_type"] for p in plan["posts"]] == ["TEXT", "IMAGE", "IMAGE", "TEXT"] and plan["posts"][-1]["link_attachment"] == "https://example.com/post/" and not plan["problems"], plan["problems"])
        fk = Fake()
        r = TP.publish_thread(pack, False, env, client(fk), H(), fetch=opener_ok)
        check("dry-run：沒有任何 POST，且 ok", r["ok"] and not [x for x in fk.calls if x[0] == "POST"], r.get("problems"))
        check("dry-run 輸出不含 token", TOKEN not in json.dumps(r, ensure_ascii=False))

        fk, sl = Fake(), []
        r = TP.publish_thread(pack, True, env, client(fk, sl), H(), fetch=opener_ok)
        creates = [x for x in fk.calls if x[0] == "POST" and x[1].endswith("/threads")]
        check("--confirm：4 則依序 create→publish", r["ok"] and kinds(fk) == ["create", "publish"] * 4, (kinds(fk), r.get("error")))
        check("第一則沒有 reply_to_id；之後每則回覆前一則的 id", "reply_to_id" not in creates[0][2] and [c[2]["reply_to_id"] for c in creates[1:]] == ["P1", "P2", "P3"], [c[2].get("reply_to_id") for c in creates])
        check("附圖的是 IMAGE + image_url；最後一則是 TEXT + link_attachment、沒有圖",
              creates[1][2]["media_type"] == "IMAGE" and creates[1][2]["image_url"].endswith("03.jpg") and creates[3][2]["link_attachment"] == "https://example.com/post/" and "image_url" not in creates[3][2])
        check("link_attachment 只出現在純文字貼文", all("link_attachment" not in c[2] for c in creates[:3]))
        check("每則發佈前先等約 30 秒", sl.count(30) == 4, sl)
        check("寫回 state（threads_thread）與紀錄，進度檔已刪除", len(recs) == 1 and recs[0][1] == "threads_thread" and logs and logs[-1]["post_ids"] == ["P1", "P2", "P3", "P4"] and not (pack / "_build" / TP.PROGRESS_NAME).exists())
        check("紀錄與 state 不含 token", TOKEN not in json.dumps(logs, ensure_ascii=False) + json.dumps(recs, ensure_ascii=False))

        # 發到一半失敗 → 從下一則繼續，不重複
        pack = fake_pack(tmp / "b")
        fk = Fake(fail_on_create=3)
        r = TP.publish_thread(pack, True, env, client(fk), H(), fetch=opener_ok)
        prog = TP.load_progress(pack)
        check("抓得到：第 3 則失敗 → 已發 2 則、進度檔留著、錯誤訊息不含 token",
              not r["ok"] and prog and prog["published"] == ["P1", "P2"] and TOKEN not in json.dumps(r, ensure_ascii=False), r.get("error"))
        fk2 = Fake(); fk2.p = 2; fk2.c = 2
        r2 = TP.publish_thread(pack, True, env, client(fk2), H(), fetch=opener_ok)
        creates2 = [x for x in fk2.calls if x[0] == "POST" and x[1].endswith("/threads")]
        check("重跑：只補第 3、4 則，第 3 則回覆 P2（不重複發前兩則）", r2["ok"] and len(creates2) == 2 and creates2[0][2]["reply_to_id"] == "P2", [c[2].get("reply_to_id") for c in creates2])

        # 發到一半內容被改 → 擋
        pack = fake_pack(tmp / "c")
        TP.publish_thread(pack, True, env, client(Fake(fail_on_create=3)), H(), fetch=opener_ok)
        sp = json.loads((pack / "_build" / "spec.json").read_text(encoding="utf-8"))
        sp["threads"]["body"]["text"] = "改過的正文"
        (pack / "_build" / "spec.json").write_text(json.dumps(sp, ensure_ascii=False), encoding="utf-8")
        fk = Fake()
        r = TP.publish_thread(pack, True, env, client(fk), H(), fetch=opener_ok)
        check("抓得到：發到一半後內容被改 → 不續發", not r["ok"] and not [x for x in fk.calls if x[0] == "POST"] and any("不一致" in p for p in r["problems"]))

        # rollback
        pack = fake_pack(tmp / "d")
        TP.publish_thread(pack, True, env, client(Fake(fail_on_create=3)), H(), fetch=opener_ok)
        fk = Fake()
        r = TP.rollback(pack, False, client(fk))
        check("rollback dry-run：列出由後往前要刪的 id，沒有 DELETE", r["will_delete"] == ["P2", "P1"] and not fk.calls)
        r = TP.rollback(pack, True, client(fk))
        check("rollback --confirm：由後往前 DELETE，並刪掉進度檔", r["ok"] and [x[1].rsplit("/", 1)[-1] for x in fk.calls if x[0] == "DELETE"] == ["P2", "P1"] and not (pack / "_build" / TP.PROGRESS_NAME).exists())

        # 整串發完後（進度檔已刪除）rollback 改讀發佈紀錄
        pack = fake_pack(tmp / "g")
        lg = tmp / "log.jsonl"
        lg.write_text(json.dumps({"concept": "other", "post_ids": ["X1"]}) + "\n" + json.dumps({"concept": "fake-thread", "post_ids": ["A1", "A2", "A3"]}) + "\n", encoding="utf-8")
        fk = Fake()
        r = TP.rollback(pack, False, client(fk), log_path=lg)
        check("rollback：沒有進度檔時讀發佈紀錄，只列該貼文的 id（由後往前）", r["ok"] and r["will_delete"] == ["A3", "A2", "A1"] and "發佈紀錄" in r["source"], r)
        r = TP.rollback(pack, True, client(fk), log_path=lg)
        check("rollback --confirm（紀錄來源）：由後往前 DELETE", r["ok"] and [x[1].rsplit("/", 1)[-1] for x in fk.calls if x[0] == "DELETE"] == ["A3", "A2", "A1"])
        r = TP.rollback(fake_pack(tmp / "h"), False, client(Fake()), log_path=tmp / "none.jsonl")
        check("rollback：進度檔與紀錄都沒有 → 說明沒有東西可撤回，不當機", r["ok"] and "沒有可撤回" in r["note"])
        # 沒有 threads_delete 權限
        def deny(m, u, p): return 403, {"error": {"code": 10, "message": "Application does not have permission for this action"}}
        r = TP.rollback(fake_pack(tmp / "i"), True, TA.ThreadsClient(TOKEN, "U1", transport=deny), log_path=lg)
        check("抓得到：沒有 threads_delete 權限 → 回報錯誤與提示，不假裝成功", not r["ok"] and r["deleted"] == [] and "threads_delete" in r["hint"])

        # 各種擋下
        pack = fake_pack(tmp / "e", text="字" * 501)
        fk = Fake()
        r = TP.publish_thread(pack, True, env, client(fk), H(), fetch=opener_ok)
        check("抓得到：正文超過 500 字 → 不發", not r["ok"] and not [x for x in fk.calls if x[0] == "POST"] and any("超過 500" in p for p in r["problems"]))
        pack = fake_pack(tmp / "f")
        fk = Fake()
        r = TP.publish_thread(pack, True, env, client(fk), H(), fetch=opener_404)
        check("抓得到：圖片網址抓不到 → 不發", not r["ok"] and not [x for x in fk.calls if x[0] == "POST"])
        orig = TP.ST.load
        TP.ST.load = lambda c: {"formats": {"threads_thread": {"status": "published"}}, "posts": []}
        r = TP.publish_thread(pack, True, env, client(Fake()), H(), fetch=opener_ok)
        check("抓得到：已發布過 → 不再發", not r["ok"] and any("已發布過" in p for p in r["problems"]))
        TP.ST.load = orig
        r = TP.publish_thread(pack, True, env, None, H(), fetch=opener_ok)
        check("沒有 token → 不發、不當機", not r["ok"] and "沒有 token" in r.get("error", ""))
        (pack / "ig" / "jpg" / "04.jpg").unlink()
        r = TP.publish_thread(pack, False, env, None, H(), fetch=opener_ok)
        check("抓得到：缺少某張 JPEG → 列為問題", not r["ok"] and any("JPEG 不存在" in p for p in r["problems"]))

        # 輪播模式（2026-10-12）：一則輪播貼文（全部投影片）＋最後一則回覆
        pack = fake_carousel_pack(tmp / "c", 3)
        plan = TP.plan_thread(pack, H())
        check("輪播計畫：CAROUSEL（3 個子項）→ TEXT 附連結，沒有問題",
              [p["media_type"] for p in plan["posts"]] == ["CAROUSEL", "TEXT"] and len(plan["posts"][0]["children"]) == 3 and not plan["problems"], plan["problems"])
        fk, sl = Fake(), []
        r = TP.publish_thread(pack, True, env, client(fk, sl), H(), fetch=opener_ok)
        posts = [x for x in fk.calls if x[0] == "POST"]
        creates = [x for x in posts if x[1].endswith("/threads")]
        check("輪播 --confirm：3 個子項 container → 輪播本體 → 發佈 → 回覆 → 發佈（子項不單獨發佈）",
              r["ok"] and kinds(fk) == ["create"] * 4 + ["publish", "create", "publish"], (kinds(fk), r.get("error")))
        check("子項是 IMAGE + is_carousel_item、沒有文字；輪播本體 children 是三個子項 id、帶正文",
              all(c[2]["media_type"] == "IMAGE" and c[2]["is_carousel_item"] == "true" and "text" not in c[2] for c in creates[:3])
              and creates[3][2]["media_type"] == "CAROUSEL" and creates[3][2]["children"] == "C1,C2,C3" and creates[3][2]["text"] == "輪播正文", [c[2] for c in creates])
        check("最後一則回覆根貼文（P1）、純文字附連結預覽", creates[4][2]["reply_to_id"] == "P1" and creates[4][2]["link_attachment"] == "https://example.com/post/" and r["post_ids"] == ["P1", "P2"], creates[4][2])
        check("輪播 dry-run 輸出列出子項、不含 token", TOKEN not in json.dumps(TP.publish_thread(fake_carousel_pack(tmp / "c2", 3), False, env, client(Fake()), H(), fetch=opener_ok), ensure_ascii=False))
        r = TP.publish_thread(fake_carousel_pack(tmp / "c3", 1), False, env, None, H(), fetch=opener_ok)
        check("抓得到：輪播只有 1 張 → 問題", not r["ok"] and any("輪播要" in p for p in r["problems"]), r["problems"])
        r = TP.publish_thread(fake_carousel_pack(tmp / "c4", 21), False, env, None, H(), fetch=opener_ok)
        check("抓得到：輪播 21 張 → 問題", not r["ok"] and any("輪播要" in p for p in r["problems"]), r["problems"])
        pk = fake_carousel_pack(tmp / "c5", 3)
        (pk / "ig" / "jpg" / "02.jpg").unlink()
        r = TP.publish_thread(pk, False, env, None, H(), fetch=opener_ok)
        check("抓得到：輪播缺一張 JPEG → 問題", not r["ok"] and any("JPEG 不存在" in p for p in r["problems"]), r["problems"])

        # 沒有最後一則回覆（沒有文章連結的獨立貼文，2026-10-23 人決定）：只發輪播
        pk = fake_carousel_pack(tmp / "c6", 3)
        sp = json.loads((pk / "_build" / "spec.json").read_text(encoding="utf-8"))
        sp["threads"].pop("last")
        (pk / "_build" / "spec.json").write_text(json.dumps(sp, ensure_ascii=False), encoding="utf-8")
        plan = TP.plan_thread(pk, H())
        check("沒有 last：計畫只有一則輪播、沒有問題", [p["media_type"] for p in plan["posts"]] == ["CAROUSEL"] and not plan["problems"], plan)
        fk = Fake()
        r = TP.publish_thread(pk, True, env, client(fk, []), H(), fetch=opener_ok)
        check("沒有 last：--confirm 只發一則（3 個子項 → 輪播本體 → 發佈），沒有回覆", r["ok"] and kinds(fk) == ["create"] * 4 + ["publish"] and r["post_ids"] == ["P1"], (kinds(fk), r.get("error")))

        topic_tag_cases(tmp, env, logs)
        crossreshare_cases(tmp, env, logs)
        link_post_cases(tmp, env, logs)

        # 客戶端
        c = client(Fake(statuses=["IN_PROGRESS", "FINISHED"]), [])
        check("wait_ready：IN_PROGRESS 之後 FINISHED 通過", c.wait_ready("C1") == "FINISHED")
        c = client(Fake(statuses=["ERROR"]), [])
        try:
            c.wait_ready("C1"); caught = False
        except ig_api.IGError:
            caught = True
        check("抓得到：container 狀態 ERROR → 失敗", caught)
        calls = []
        def tr(m, u, p):
            calls.append((m, u, p)); return 400, {"error": {"message": f"x {SECRET} {TOKEN} client_secret={SECRET}", "code": 190}}
        c = TA.ThreadsClient(TOKEN, "U1", transport=tr)
        try:
            c.exchange_token(SECRET); msg = ""
        except ig_api.IGError as e:
            msg = str(e)
        check("換長效 token 失敗的訊息不含 token 與 app secret，且用 th_exchange_token", msg and TOKEN not in msg and SECRET not in msg and calls[0][2]["grant_type"] == "th_exchange_token", msg)
        calls.clear()
        c = TA.ThreadsClient(TOKEN, "U1", transport=lambda m, u, p: (calls.append((m, u, p)) or (200, {"access_token": "NEW", "expires_in": 5184000})))
        body = c.refresh_token()
        check("refresh 用 th_refresh_token", body["access_token"] == "NEW" and calls[0][2]["grant_type"] == "th_refresh_token")
        dbg = lambda m, u, p: (200, {"data": {"is_valid": True, "scopes": ["threads_basic", "threads_content_publish"], "expires_at": 1792000000}}) if "/debug_token" in u and p.get("input_token") == TOKEN else (400, {"error": {"message": "x"}})
        info = TA.ThreadsClient(TOKEN, "U1", transport=dbg).debug_token()
        check("debug_token：回傳 scopes 與到期時間（用同一顆 token 檢查自己）", info["scopes"] == ["threads_basic", "threads_content_publish"] and info["expires_at"] == 1792000000)
        c = TA.ThreadsClient(TOKEN, None, transport=Fake())
        check("沒有 user id 時用 /me 的別名", c._uid() == "me")

    # ---------------------------------------------------------------- 回補（threads_publish.py backfill）
    items = [{"post_id": "a:threads_thread", "concept": "a", "format": "threads_thread", "url": "https://t/a", "series_id": "s",
              "target": "b", "target_published_at": "2026-10-08"},
             {"post_id": "a:threads_thread", "concept": "a", "format": "threads_thread", "url": "https://t/a", "series_id": "s",
              "target": "c", "target_published_at": "2026-10-10"},
             {"post_id": "b:threads_thread", "concept": "b", "format": "threads_thread", "url": "https://t/b", "series_id": "s",
              "target": "c", "target_published_at": "2026-10-10"}]
    marked = []
    TP.ST.backfill_items = lambda: [dict(i) for i in items if not any(i["concept"] == m[0] and i["target"] in m[1] for m in marked)]
    TP.ST.series_info = lambda: ({}, {"b": "第 2 則標題", "c": "第 3 則標題"})
    TP.ST.load = lambda c: {"posts": [{"format": "threads_thread", "url": f"https://t/{c}"}]}
    TP.ST.mark_backfilled = lambda concept, fmt, targets: marked.append((concept, list(targets)))
    TP.last_logged_ids = lambda concept, path=None: {"a": ["A1", "A2", "A3"], "b": ["B1", "B2"]}.get(concept, [])
    logs.clear()
    fk = Fake()
    r = TP.backfill(False, client(fk))
    check("回補 dry-run：沒有任何 POST；兩則串文各一則回覆，缺幾則就合成一則", r["ok"] and not [x for x in fk.calls if x[0] == "POST"] and len(r["replies"]) == 2 and r["replies"][0]["targets"] == ["b", "c"], r)
    check("回補回覆的內容：每個後來發布的貼文有標題與連結、依發布先後排列",
          r["replies"][0]["text"] == "同系列後來發布的貼文：\n・第 2 則標題\nhttps://t/b\n・第 3 則標題\nhttps://t/c", r["replies"][0]["text"])
    fk, sl = Fake(), []
    r = TP.backfill(True, client(fk, sl))
    creates = [x for x in fk.calls if x[0] == "POST" and x[1].endswith("/threads")]
    check("回補 --confirm：回覆接在各串文的最後一則（A3、B2），是純文字貼文", r["ok"] and [c[2]["reply_to_id"] for c in creates] == ["A3", "B2"] and all(c[2]["media_type"] == "TEXT" for c in creates), [c[2] for c in creates])
    check("回補成功後標記已回補並寫發佈紀錄（format=threads_backfill）", marked == [("a", ["b", "c"]), ("b", ["c"])] and [l["format"] for l in logs] == ["threads_backfill"] * 2 and logs[0]["reply_to_id"] == "A3", (marked, logs))
    r = TP.backfill(True, client(Fake()))
    check("回補做完再執行：沒有待補，不重複發", r["ok"] and "沒有待回補" in r.get("note", "") and not r["replies"], r)
    marked.clear(); logs.clear()
    fk = Fake(fail_on_create=2)
    r = TP.backfill(True, client(fk))
    check("抓得到：第 2 則回覆失敗 → 第 1 則已標記、第 2 則沒標記，錯誤訊息不含 token", not r["ok"] and marked == [("a", ["b", "c"])] and TOKEN not in json.dumps(r, ensure_ascii=False), (r, marked))
    fk = Fake()
    r = TP.backfill(True, client(fk))
    check("抓得到：失敗後再執行同一個指令，只補還沒做的那則（不重複補第 1 則）", r["ok"] and len([c for c in fk.calls if c[0] == "POST" and c[1].endswith("/threads")]) == 1, r)
    marked.clear()
    TP.last_logged_ids = lambda concept, path=None: []
    fk = Fake()
    r = TP.backfill(True, client(fk))
    check("抓得到：發佈紀錄找不到串文 id → 不發", not r["ok"] and r["problems"] and not [x for x in fk.calls if x[0] == "POST"], r)
    TP.last_logged_ids = lambda concept, path=None: ["X1"]
    r = TP.backfill(True, None)
    check("抓得到：--confirm 沒有 token → 不發", not r["ok"] and "token" in r.get("error", ""), r)
    import series_links as SL
    txt = "帶走\n文章：x\n同系列：甲標題（尚未發布）\n同系列：乙標題（尚未發布）"
    new, ch = SL.fill(txt, {"甲標題": "https://www.threads.com/@a/post/1"})
    check("同系列：已發布的補成「標題＋下一行網址」，未發布的保持原樣",
          ch == ["甲標題"] and "同系列：甲標題\nhttps://www.threads.com/@a/post/1\n同系列：乙標題（尚未發布）" in new, new)
    new2, ch2 = SL.fill(new, {"甲標題": "https://www.threads.com/@a/post/1"})
    check("同系列：補過的不會重複補", ch2 == [] and new2 == new)
    print(f"\n{'全部通過' if not FAILS else f'{len(FAILS)} 項失敗'}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

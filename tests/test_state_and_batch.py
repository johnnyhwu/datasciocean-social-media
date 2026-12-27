"""批次層檢查（batch_check）與狀態／回補（state）的回歸測試。

用法（repo 根目錄）：uv run python tests/test_state_and_batch.py
測試資料在 tests/fixtures/；state 的測試用暫存目錄，不會動到 state/ 裡的真實資料。
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# 測試資料放在 tests/fixtures/（第一次實跑的兩則貼文、系列檔與對應的觀念卡），不依賴真實的 out/、series/、concept-wiki/
import os
FX = Path(__file__).resolve().parent / "fixtures"
os.environ["DSO_CONCEPT_WIKI"] = str(FX / "concept-wiki")
os.environ["DSO_SERIES_DIR"] = str(FX / "series")
sys.path.insert(0, str(ROOT / ".agents/skills/make-social-post/scripts"))

import batch_check as BC  # noqa: E402
import state as S  # noqa: E402

fails: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(("PASS " if ok else "FAIL ") + name + (f"  {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)


A = FX / "out/jev-teardown/jev-overview"
B = FX / "out/jev-teardown/confound-three-questions"


def run_batch(tweak_a=None, tweak_b=None, hash_b=None) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as d:
        paths = []
        for name, src, tw, h in (("a", A, tweak_a, None), ("b", B, tweak_b, hash_b)):
            dst = Path(d) / name
            dst.mkdir()
            spec = json.loads((src / "spec.json").read_text(encoding="utf-8"))
            if tw:
                tw(spec)
            (dst / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
            cb = json.loads((src / "checks-b.json").read_text(encoding="utf-8"))
            if h:
                cb["template_hash"] = h
            (dst / "checks-b.json").write_text(json.dumps(cb), encoding="utf-8")
            paths.append(str(dst / "spec.json"))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = BC.main(paths)
        return rc, buf.getvalue()


rc, out = run_batch()
check("batch：兩則正確貼文通過（存量不足只是 WARN）", rc == 0, out)
rc, out = run_batch(tweak_b=lambda s: s["hook"].update(style=json.loads((A / "spec.json").read_text(encoding="utf-8"))["hook"]["style"]))
check("batch：相鄰 hook 樣態相同 → 擋下", rc == 1 and "hook 樣態相同" in out)
rc, out = run_batch(hash_b="deadbeef0000")
check("batch：同系列模板 hash 不同 → 擋下", rc == 1 and "不同版模板" in out)
_orig_pf = BC.W.published_formats
BC.W.published_formats = lambda c: ["ig_carousel", "threads_thread"] if c == json.loads((B / "spec.json").read_text(encoding="utf-8"))["concept"] else _orig_pf(c)
rc, out = run_batch(hash_b="deadbeef0000")
BC.W.published_formats = _orig_pf
check("batch：已發布的貼文模板 hash 不同 → 不比對（不重渲已發布的貼文）", rc == 0 and "不同版模板" not in out, out)
rc, out = run_batch(tweak_a=lambda s: s["threads"]["last"].update(text=s["threads"]["last"]["text"].replace("看效能對比數字之前，先問三個問題", "亂寫的標題")))
check("batch：串文的同系列標題與 planned_title 不一致 → 擋下", rc == 1 and "planned_title" in out)

# ---------------------------------------------------------------- state
with tempfile.TemporaryDirectory() as d:
    S.STATE = Path(d)
    with contextlib.redirect_stdout(io.StringIO()):
        S.record("jev-overview", "threads_thread", "https://ig/1", "2026-10-05T20:00", "jev-teardown", "情境痛點", ["confound-three-questions"])
    check("state：發布一則後，沒有更晚發布的相關貼文 → 沒有回補項目", "目前沒有待回補項目" in (Path(d) / "backfill.md").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        S.record("confound-three-questions", "threads_thread", "https://ig/2", "2026-10-06T20:00", "jev-teardown", "反直覺斷言", [])
    text = (Path(d) / "backfill.md").read_text(encoding="utf-8")
    check("state：後發布的同系列貼文 → 先發布的那則 Threads 串文出現在回補清單", "jev-overview:threads_thread" in text and "confound-three-questions" in text and "修改 caption" not in text)
    y = S.load("jev-overview")
    y["posts"][0]["backfilled"] = ["confound-three-questions"]
    S.save(y)
    with contextlib.redirect_stdout(io.StringIO()):
        S.backfill()
    check("state：標記已回補後，從清單消失", "目前沒有待回補項目" in (Path(d) / "backfill.md").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        S.record("jev-overview", "ig_carousel", "https://ig/3", "2026-10-05T20:00", "jev-teardown", "情境痛點", [])
        S.record("confound-three-questions", "ig_carousel", "https://ig/4", "2026-10-06T20:00", "jev-teardown", "反直覺斷言", [])
    check("state：IG 貼文不列回補（API 不能改 caption，人也不手動做）", "ig_carousel" not in (Path(d) / "backfill.md").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        S.mark_backfilled("jev-overview", "threads_thread", ["confound-three-questions"])
    check("state：mark_backfilled 之後清單消失", "目前沒有待回補項目" in (Path(d) / "backfill.md").read_text(encoding="utf-8"))
    p = S.load("jev-overview")["posts"][0]
    check("state：posts[] 記錄了全部識別碼", all(p.get(k) for k in ("post_id", "format", "series_id", "url", "published_at", "hook_type")) and "mentions" in p)
    check("state：發布後格式狀態是 published", S.load("jev-overview")["formats"]["ig_carousel"]["status"] == "published")
    with contextlib.redirect_stdout(io.StringIO()):
        S.set_format("schema-valid-not-correct", "threads_thread", status="unsuitable", reason="卡上內容不夠撐串文")
    check("state：unsuitable 附原因", S.load("schema-valid-not-correct")["formats"]["threads_thread"]["reason"])

# spec_diff：審查後的改動範圍（只審改過的區塊）
import spec_diff as SD  # noqa: E402
_old = {"slides": [{"layout": "cover", "title": "甲"}, {"layout": "text", "title": "乙"}], "threads": {"body": {"text": "正文"}, "last": {"text": "回覆"}}, "caption": {"first": "第一句"}}
_new = copy.deepcopy(_old)
check("spec_diff：沒有改動 → 空清單", SD.changed(_old, _new) == [])
_new["slides"][1]["title"] = "乙改"
_new["slides"].append({"layout": "text", "title": "新增頁"})
_new["threads"].pop("last")
_new["caption"]["first"] = "新第一句"
check("spec_diff：抓得到改過、新增、刪除的區塊", SD.changed(_old, _new) == ["slide02", "slide03", "caption", "threads.last（已刪除）"], SD.changed(_old, _new))
check("spec_diff：沒有審查版本 → 全部區塊", SD.changed(None, _old) == ["slide01", "slide02", "threads.body", "threads.last", "caption"])
with tempfile.TemporaryDirectory() as d:
    sp = Path(d) / "spec.json"
    sp.write_text(json.dumps(_old, ensure_ascii=False), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        check("spec_diff：--mark 之後沒有改動（結束碼 0）", SD.main(["x", str(sp), "--mark"]) == 0 and SD.main(["x", str(sp)]) == 0)
        sp.write_text(json.dumps(_new, ensure_ascii=False), encoding="utf-8")
        check("spec_diff：改了之後結束碼 1", SD.main(["x", str(sp)]) == 1)

# spec_diff：審查後圖變了（改圖型程式、數量、符號）也要被抓到
with tempfile.TemporaryDirectory() as d:
    pack = Path(d)
    (pack / "_build").mkdir()
    (pack / "ig").mkdir()
    sp = pack / "_build" / "spec.json"
    sp.write_text(json.dumps(_old, ensure_ascii=False), encoding="utf-8")
    (pack / "ig" / "01.png").write_bytes(b"a")
    (pack / "ig" / "02.png").write_bytes(b"b")
    with contextlib.redirect_stdout(io.StringIO()) as _buf:
        SD.main(["x", str(sp), "--mark"])
        check("spec_diff：圖沒變 → 結束碼 0", SD.main(["x", str(sp)]) == 0)
        (pack / "ig" / "02.png").write_bytes(b"c")
        rc = SD.main(["x", str(sp)])
    check("spec_diff：圖變了 → 結束碼 1 並列出哪一張", rc == 1 and "圖變了：02" in _buf.getvalue(), _buf.getvalue())

# state：格式名打錯要報錯（曾經默默建出錯誤的 state 檔）
try:
    S.set_format("schema-valid-not-correct", "ig", status="ready", pack="x")
    check("state：格式名打錯會報錯", False)
except AssertionError:
    check("state：格式名打錯會報錯", True)

# state ready：暫用的 hook 沒有人明講接受就不能標 ready
with tempfile.TemporaryDirectory() as d:
    pack = Path(d) / "pack"
    (pack / "_build").mkdir(parents=True)
    spec = {"hook": {"candidate": "暫定（待人挑）"}}
    (pack / "_build" / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    S.STATE = Path(d) / "state"
    cid = S.concept_ids()[0]
    with contextlib.redirect_stdout(io.StringIO()) as _buf:
        rc = S.main(["ready", cid, "ig_carousel", str(pack)])
    check("state ready：hook 暫定 → 拒絕且不寫狀態", rc == 1 and not S.path_of(cid).exists() and "暫用" in _buf.getvalue(), _buf.getvalue())
    with contextlib.redirect_stdout(io.StringIO()):
        rc = S.main(["ready", cid, "ig_carousel", str(pack), "--hook-accepted"])
    check("state ready：加 --hook-accepted → 通過並寫 ready", rc == 0 and S.load(cid)["formats"]["ig_carousel"]["status"] == "ready")
    spec["hook"]["candidate"] = "A（人挑）"
    (pack / "_build" / "spec.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        rc = S.main(["ready", cid, "threads_thread", str(pack)])
    check("state ready：hook 已定案 → 不需旗標", rc == 0)

# state schedule：每天 1 則的發文排程（2026-12-13 起；state/schedule.yaml，SessionStart hook 會讀）
import datetime as _dt  # noqa: E402
import yaml as _yaml  # noqa: E402
with tempfile.TemporaryDirectory() as d:
    S.STATE = Path(d) / "state"
    S.STATE.mkdir()
    for c in ("jev-overview", "confound-three-questions", "schema-valid-not-correct"):
        for f in S.FORMATS:
            S.save({**S.load(c), "formats": {**S.load(c)["formats"], f: {"status": "ready", "pack": f"out/x/{c}"}}})
    S.save({"concept": "efficiency-accuracy-error-cost", "posts": [],
            "formats": {f: {"status": "ready", "pack": "out/x/jev-overview", "merged_into": "jev-overview"} for f in S.FORMATS}})
    S.save({"concept": "honest-probability-training", "posts": [], "formats": {f: {"status": "published"} for f in S.FORMATS}})
    def sched(*a):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = S.main(["schedule", *a])
        return rc, buf.getvalue()
    rc, out = sched("list")
    check("schedule：沒有排程檔 → list 說是空的", rc == 0 and "空" in out, out)
    rc, _ = sched("add", "jev-overview")
    tomorrow = S._today("Asia/Taipei") + _dt.timedelta(days=1)
    check("schedule add：空排程、沒給日期 → 排在台北時間明天", rc == 0 and S.load_schedule()["queue"][0]["date"] == tomorrow.isoformat())
    rc, _ = sched("add", "confound-three-questions", "--date", "2030-01-05")
    rc2, _ = sched("add", "schema-valid-not-correct")
    dates = [it["date"] for it in S.load_schedule()["queue"]]
    check("schedule add：指定日期照用；沒給日期接在最後一天隔天", rc == 0 and rc2 == 0 and dates[-1] == "2030-01-06", dates)
    check("schedule add：series 自動帶系列 id", all(it["series"] == "jev-teardown" for it in S.load_schedule()["queue"]))
    for name, args, want in (("併入別則的副卡", ("efficiency-accuracy-error-cost",), "已併入"),
                             ("已發布", ("honest-probability-training",), "published"),
                             ("沒有 ready 狀態", ("decompose-narrow-and-shallow",), "not_tried"),
                             ("已經排過", ("jev-overview",), "已經在排程裡"),
                             ("日期格式錯", ("decompose-narrow-and-shallow", "--date", "2030/1/9"), "YYYY-MM-DD")):
        rc, out = sched("add", *args)
        check(f"schedule add：抓得到{name}（拒絕）", rc == 1 and want in out, out)
    S.save({"concept": "decompose-narrow-and-shallow", "posts": [], "formats": {f: {"status": "ready", "pack": "p"} for f in S.FORMATS}})
    rc, out = sched("add", "decompose-narrow-and-shallow", "--date", "2030-01-05")
    check("schedule add：同一天已有貼文（每天 1 則）→ 拒絕", rc == 1 and "已經排了別則" in out, out)
    text = S.schedule_path().read_text(encoding="utf-8")
    check("schedule：寫出的檔案不靠 YAML 套件也解析得一樣", S.parse_schedule(text) == {**_yaml.safe_load(text), "queue": _yaml.safe_load(text)["queue"]}
          and S.parse_schedule(S.dump_schedule(S.parse_schedule(text))) == S.parse_schedule(text))
    rc, out = sched("due", "--date", "2030-01-05")
    check("schedule due：列出到期與逾期、照日期排序", rc == 0 and "逾期" in out and out.index("jev-overview") < out.index("confound-three-questions")
          and "schema-valid-not-correct" not in out, out)
    S.save({**S.load("jev-overview"), "formats": {f: {"status": "published"} for f in S.FORMATS}})
    rc, out = sched("due", "--date", "2030-01-05")
    check("schedule due：已發布的不再列出", "jev-overview" not in out and "confound-three-questions" in out, out)
    rc, out = sched("due", "--date", "2000-01-01")
    check("schedule due：沒有到期 → 明講沒有", rc == 0 and "沒有到期" in out, out)
    # schedule insert：插入指定日期、後面未發布的依序順延（2026-12-27，E2 穿插 RAG 用）
    NEW = "decompose-narrow-and-shallow"        # 上面已設成 ready、還沒排
    def queue(*items):
        S.schedule_path().write_text(S.dump_schedule({"queue": [{"date": x, "concept": c, "series": "x"} for x, c in items]}), encoding="utf-8")
    def q():
        return [(it["date"], it["concept"]) for it in S.load_schedule()["queue"]]
    a1, b1, pub = "confound-three-questions", "schema-valid-not-correct", "honest-probability-training"
    queue(("2030-01-04", pub), ("2030-01-05", a1), ("2030-01-06", b1))
    before = S.schedule_path().read_text(encoding="utf-8")
    rc, out = sched("insert", NEW, "--date", "2030-01-05", "--dry-run")
    check("schedule insert --dry-run：印出順延但不寫檔", rc == 0 and "2030-01-05 → 2030-01-06" in out and S.schedule_path().read_text(encoding="utf-8") == before, out)
    rc, out = sched("insert", NEW, "--date", "2030-01-05")
    check("schedule insert：插入那天，後面整批往後一天、先後順序不變，更早的不動", rc == 0 and "順延 2 則" in out
          and q() == [("2030-01-04", pub), ("2030-01-05", NEW), ("2030-01-06", a1), ("2030-01-07", b1)], q())
    days = [x for x, _ in q()]
    check("schedule insert：每天仍然最多 1 則", len(days) == len(set(days)), days)
    queue(("2030-01-05", a1), ("2030-01-08", b1))
    rc, _ = sched("insert", NEW, "--date", "2030-01-05")
    check("schedule insert：遇到空檔就停，空檔之後的不動", rc == 0 and q() == [("2030-01-05", NEW), ("2030-01-06", a1), ("2030-01-08", b1)], q())
    queue(("2030-01-05", a1), ("2030-01-06", pub), ("2030-01-07", b1))
    rc, _ = sched("insert", NEW, "--date", "2030-01-05")
    check("schedule insert：已發布的不順延，跳過它的日期", rc == 0
          and q() == [("2030-01-05", NEW), ("2030-01-06", pub), ("2030-01-07", a1), ("2030-01-08", b1)], q())
    queue(("2030-01-05", a1),)
    rc, out = sched("insert", NEW, "--date", "2030-01-09")
    check("schedule insert：那天本來就空著 → 只排進去，不順延", rc == 0 and "順延 0 則" in out and q() == [("2030-01-05", a1), ("2030-01-09", NEW)], q())
    half = "efficiency-accuracy-error-cost"
    S.save({"concept": half, "posts": [], "formats": {"ig_carousel": {"status": "published"}, "threads_thread": {"status": "ready", "pack": "p"}}})
    queue(("2030-01-04", pub), ("2030-01-05", a1), ("2030-01-06", half))
    before = S.schedule_path().read_text(encoding="utf-8")
    S.save({"concept": "jev-overview", "posts": [], "formats": {f: {"status": "ready", "pack": "p", "merged_into": a1} for f in S.FORMATS}})
    for name, args, want in (("沒給日期", (NEW,), "用法"),
                             ("日期格式錯", (NEW, "--date", "2030/1/5"), "YYYY-MM-DD"),
                             ("日期已經過去", (NEW, "--date", "2020-01-01"), "已經過去"),
                             ("那天的貼文已發布", (NEW, "--date", "2030-01-04"), "已經發布"),
                             ("那天的貼文發了一個平台", (NEW, "--date", "2030-01-06"), "已經發布"),
                             ("已經排過", (a1, "--date", "2030-01-05"), "已經在排程裡"),
                             ("併入別則的副卡", ("jev-overview", "--date", "2030-01-05"), "已併入"),
                             ("自己已發布", (pub, "--date", "2030-01-05", "--pending-review"), "published")):
        rc, out = sched("insert", *args)
        check(f"schedule insert：抓得到{name}（拒絕、排程檔不變）",
              rc == 1 and want in out and S.schedule_path().read_text(encoding="utf-8") == before, out)
    # 待人 review：發布包做完才能佔位，而且不會被當成 ready
    S.path_of(NEW).unlink()
    old_root, S.W.ROOT = S.W.ROOT, Path(d)
    try:
        rc, out = sched("insert", NEW, "--date", "2030-01-05")
        check("schedule insert：沒有 ready 又沒加 --pending-review → 拒絕", rc == 1 and "not_tried" in out, out)
        rc, out = sched("insert", NEW, "--date", "2030-01-05", "--pending-review")
        check("schedule insert --pending-review：沒有發布包 → 拒絕", rc == 1 and "還沒做完" in out, out)
        pk = Path(d) / S._pack_of(NEW)
        (pk / "_build").mkdir(parents=True)
        (pk / "README.md").write_text("x", encoding="utf-8")
        (pk / "_build/spec.json").write_text("{}", encoding="utf-8")
        (pk / "_build/checks-b.json").write_text('{"pass": false}', encoding="utf-8")
        rc, out = sched("insert", NEW, "--date", "2030-01-05", "--pending-review")
        check("schedule insert --pending-review：程式 B 沒過 → 拒絕（故意做壞）", rc == 1 and "還沒做完" in out, out)
        (pk / "_build/checks-b.json").write_text('{"pass": true}', encoding="utf-8")
        rc, out = sched("insert", NEW, "--date", "2030-01-05", "--pending-review")
        _, due = sched("due", "--date", "2030-01-05")
        check("schedule insert --pending-review：排進去、標「待人 review」、狀態不變成 ready", rc == 0 and "待人 review" in out
              and "待人 review" in due and S._post_status(NEW) == "not_tried" and dict(q())["2030-01-05"] == NEW, out + due)
    finally:
        S.W.ROOT = old_root
    S.schedule_path().write_text("cadence: daily\nqueue:\n  - date: \"2030-01-01\"\n    concept: a\n  oops\n", encoding="utf-8")
    rc, out = sched("list")
    check("schedule：檔案格式壞掉 → 報錯而不是默默略過（故意做壞）", rc == 1 and "看不懂" in out, out)
    S.schedule_path().write_text("cadence: daily\nqueue:\n  - date: \"2030-13-01\"\n    concept: a\n", encoding="utf-8")
    rc, out = sched("list")
    check("schedule：日期不合法 → 報錯（故意做壞）", rc == 1 and "YYYY-MM-DD" in out, out)

print(f"\n{'全部通過' if not fails else f'{len(fails)} 項失敗：' + '; '.join(fails)}")
sys.exit(1 if fails else 0)

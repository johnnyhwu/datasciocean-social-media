"""系列 active-saddler（Dark Triage Editorial × Bento，series/active-saddler/render_slides.py）的回歸測試。
新圖型：timeline（分診時間軸：一輪一格，DRAW／PULL 標籤上色）；bars 支援「組…」分組小標。
複製發布包的 spec 到暫存資料夾渲染（不碰 out/）：
- 正案：三則都程式 B 全過（含分組橫條的比例檢查）。
- 壞案 1：timeline 只剩 2 步，必須報錯。
- 壞案 2：timeline 某一步少了動作標籤（不是「時間點｜動作標籤｜說明」三段），必須報錯。
- 壞案 3：分組橫條刪掉所有「條」只留「組」，必須報錯。
用法（repo 根目錄）：uv run python tests/test_triage_style.py（要有 Chromium，見 make-social-post references/setup.md）
"""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "series/active-saddler/render_slides.py"
PKG = ROOT / "out/active-saddler"
POSTS = ["activesaddler-curriculum-overview-results", "activesaddler-llm-arm-scoring", "activesaddler-explore-pull-draw"]
fails = []


def expect(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail[-400:]}]" if not ok else ""))
    if not ok:
        fails.append(name)


def render(concept, mutate=None):
    d = tempfile.mkdtemp()
    bld = Path(d) / "pkg" / "_build"
    bld.mkdir(parents=True)
    doc = json.loads((PKG / concept / "_build" / "spec.json").read_text(encoding="utf-8"))
    if mutate:
        mutate(doc)
    (bld / "spec.json").write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run(["uv", "run", "python", str(RENDER), str(bld / "spec.json")], capture_output=True, text=True, cwd=ROOT)
    shutil.rmtree(d)
    return r.returncode, r.stdout + r.stderr


for c in POSTS:
    rc, out = render(c)
    expect(f"正案：{c} 程式 B 全過", rc == 0 and "全部通過" in out, out)


def timeline_rows(doc):
    for sl in doc["slides"]:
        if any(r[0].startswith("步") for r in sl.get("rows", [])):
            return sl["rows"]
    raise SystemExit("找不到 timeline 投影片")


def two_steps(doc):
    rows = timeline_rows(doc)
    steps = [r for r in rows if r[0].startswith("步")]
    for r in steps[2:]:
        rows.remove(r)


rc, out = render(POSTS[2], two_steps)
expect("壞案 1：timeline 少於 3 步要報錯", rc != 0 and "3～5 步" in out, out)


def no_tag(doc):
    rows = timeline_rows(doc)
    for r in rows:
        if r[0].startswith("步"):
            ps = r[1].split("｜")
            r[1] = ps[0] + "｜" + ps[2]
            break


rc, out = render(POSTS[2], no_tag)
expect("壞案 2：timeline 少了動作標籤要報錯", rc != 0 and "時間點｜動作標籤｜說明" in out, out)


def only_groups(doc):
    for sl in doc["slides"]:
        rows = sl.get("rows", [])
        if any(r[0].startswith("組") for r in rows) and any(r[0].startswith("條好") for r in rows) and not any(r[0] == "軸" for r in rows):
            sl["rows"] = [r for r in rows if r[0].startswith("組")]
            return
    raise SystemExit("找不到分組橫條")


rc, out = render(POSTS[1], only_groups)
expect("壞案 3：分組橫條沒有任何條要報錯", rc != 0 and "至少要有一條" in out, out)

print("\n" + ("全部通過" if not fails else f"失敗 {len(fails)} 項：{fails}"))
raise SystemExit(1 if fails else 0)

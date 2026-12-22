"""系列 harness-design（Dark Switchboard Editorial × Bento，series/harness-design/render_slides.py）的回歸測試。
新圖型：diverge（以 0 為中心的翻轉條）、matrix／cover_matrix（開關矩陣）、segbar（對話歷史三段條）、prefix（Prefix Cache 序列條）。
複製發布包的 spec 到暫存資料夾渲染（不碰 out/）：
- 正案：四則都程式 B 全過（含 diverge 的比例檢查：data-max＝兩倍滿格，寬度＝數值／滿格 × 半軌）。
- 壞案 1：矩陣格的標籤沒有對應顏色（MATRIX_TONES），必須報錯。
- 壞案 2：prefix 的「變動」那一塊不在序列裡，必須報錯。
- 壞案 3：矩陣某一列的格數和欄數對不上，必須報錯。
- 壞案 4：segbar 不是剛好 3 段，必須報錯。
用法（repo 根目錄）：uv run python tests/test_switchboard_style.py（要有 Chromium，見 make-social-post references/setup.md）
"""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "series/harness-design/render_slides.py"
PKG = ROOT / "out/harness-design"
POSTS = ["toolset-vs-bash-capability-crossover", "context-mgmt-survival-staged-elision",
         "planning-scaffold-vs-brake", "harness-design-conditional-system"]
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


def rows_of(doc, layout_title_part):
    for sl in doc["slides"]:
        if layout_title_part in sl.get("title", ""):
            return sl["rows"]
    raise SystemExit(f"找不到標題含「{layout_title_part}」的投影片")


def bad_tag(doc):
    rows = rows_of(doc, "可能翻轉")
    for r in rows:
        if r[0] == "列一":
            r[1] = r[1].replace("救命：", "神奇：", 1)


rc, out = render(POSTS[3], bad_tag)
expect("壞案 1：矩陣標籤沒有顏色要報錯", rc != 0 and "MATRIX_TONES" in out, out)


def bad_prefix(doc):
    for r in rows_of(doc, "Prefix Cache"):
        if r[0] == "變動":
            r[1] = "不存在的塊"


rc, out = render(POSTS[2], bad_prefix)
expect("壞案 2：prefix 的變動塊不在序列裡要報錯", rc != 0 and "變動" in out, out)


def bad_cols(doc):
    for r in rows_of(doc, "可能翻轉"):
        if r[0] == "列二":
            r[1] = "｜".join(r[1].split("｜")[:-1])


rc, out = render(POSTS[3], bad_cols)
expect("壞案 3：矩陣格數與欄數不符要報錯", rc != 0 and "格" in out, out)


def bad_seg(doc):
    rows = rows_of(doc, "只壓中間那段")
    rows[:] = [r for r in rows if r[0] != "段三"]


rc, out = render(POSTS[1], bad_seg)
expect("壞案 4：segbar 不是 3 段要報錯", rc != 0 and "3 段" in out, out)

print("\n" + ("全部通過" if not fails else f"失敗 {len(fails)} 項：{fails}"))
raise SystemExit(1 if fails else 0)

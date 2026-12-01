"""共用 Bento 渲染核心（.agents/skills/make-social-post/scripts/bento.py）的回歸測試。
用 bash-agent 系列第 3 則的 spec 當正案，複製到暫存資料夾渲染（不碰 out/）：
- 正案：程式 B 全過、checks-b.json 記 renderer 與 template_hash、alt-text.json 的鍵帶 .png。
- 壞案 1：DSO_NO_NUMBIND=1（關掉數字綁定），程式 B 必須抓到「數字、英文詞與算式不拆行」。
- 壞案 2：spec 多一個沒用到的 row，必須報錯（圖上每段字都要從 spec 讀）。
- 壞案 3：spec 少一個 row，必須報錯。
- 壞案 4：spec 有 note、版型卻沒畫（封面不畫 note），必須報錯。
用法（repo 根目錄）：uv run python tests/test_bento.py（要有 Chromium，見 make-social-post references/setup.md）
"""
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "series/bash-agent/render_slides.py"
SPEC = ROOT / "out/bash-agent/bash-add-ons-no-detectable-gain/_build/spec.json"
fails = []


def expect(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail[-400:]}]" if not ok else ""))
    if not ok:
        fails.append(name)


def render(mutate=None, env_extra=None):
    d = tempfile.mkdtemp()
    bld = Path(d) / "pkg" / "_build"
    bld.mkdir(parents=True)
    doc = json.loads(SPEC.read_text(encoding="utf-8"))
    if mutate:
        mutate(doc)
    (bld / "spec.json").write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    env = dict(os.environ, **(env_extra or {}))
    r = subprocess.run(["uv", "run", "python", str(RENDER), str(bld / "spec.json")], capture_output=True, text=True, cwd=ROOT, env=env)
    return r.returncode, r.stdout + r.stderr, bld, d


rc, out, bld, d = render()
expect("正案：程式 B 全過", rc == 0 and "全部通過" in out, out)
cb = json.loads((bld / "checks-b.json").read_text(encoding="utf-8")) if (bld / "checks-b.json").exists() else {}
expect("正案：checks-b.json 有 renderer 與 template_hash", cb.get("renderer") == "series/bash-agent/render_slides.py" and len(cb.get("template_hash", "")) == 16, str(cb)[:200])
alts = json.loads((bld / "alt-text.json").read_text(encoding="utf-8")) if (bld / "alt-text.json").exists() else {}
expect("正案：alt-text 鍵是 01.png…", sorted(alts) == [f"{i:02d}.png" for i in range(1, 9)], str(sorted(alts)))
expect("正案：用 file:// 載入（html 檔存在）", (bld / "html" / "01.html").exists())
shutil.rmtree(d)

rc, out, _, d = render(env_extra={"DSO_NO_NUMBIND": "1"})
expect("壞案 1：關掉數字綁定，程式 B 抓到拆行", rc != 0 and "不拆行" in out, out)
shutil.rmtree(d)


def add_row(doc):
    doc["slides"][0]["rows"].append(["多出來的", "這段字沒有畫在圖上"])


rc, out, _, d = render(add_row)
expect("壞案 2：沒用到的 row 要報錯", rc != 0 and "沒用到的 rows" in out, out)
shutil.rmtree(d)


def drop_row(doc):
    doc["slides"][0]["rows"] = [r for r in doc["slides"][0]["rows"] if r[0] != "分數註"]


rc, out, _, d = render(drop_row)
expect("壞案 3：少了 row 要報錯", rc != 0 and "少了 row" in out, out)
shutil.rmtree(d)

def add_note(doc):
    doc["slides"][0]["note"] = "封面版型不會畫這段圖註"


rc, out, _, d = render(add_note)
expect("壞案 4：spec 有 note 但版型沒畫要報錯", rc != 0 and "版型卻沒畫出來" in out, out)
shutil.rmtree(d)

print("全部通過" if not fails else f"失敗 {len(fails)} 項：{fails}")
raise SystemExit(1 if fails else 0)

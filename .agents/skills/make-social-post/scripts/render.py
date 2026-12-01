"""投影片渲染引擎與程式 B（references/program-b.md）。

內容規格 JSON -> 填入系列模板 -> Playwright 截圖 1080x1350 PNG -> 版面檢查。
外觀完全由模板決定；LLM 只給內容規格。

用法（repo 根目錄；Chromium 在 repo 內 .playwright-browsers/，程式會自己設好路徑）：
  uv run python .agents/skills/make-social-post/scripts/render.py out/<series>/<concept>/_build/spec.json [--only 3,5] [--force]
已發布的貼文預設拒絕（--force 才重渲）。
結束碼：0 全部通過、1 有程式 B 檢查不通過。
"""
from __future__ import annotations

import hashlib
import html
import json
import math
import os
import re
import sys
from pathlib import Path

import yaml
from PIL import Image
from playwright.sync_api import sync_playwright

import cardlib as W
import diagrams as D

ROOT = W.ROOT
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / ".playwright-browsers"))
PARAMS = W.load_params()
RP = PARAMS["render"]
WD, HT, SAFE_X, PAD_X = RP["width"], RP["height"], RP["safe_x"], RP["pad_x"]
CREAM, TEAL, DEEP, GOLD = "#F2E0C0", "#076876", "#01353F", "#DDA642"
MID, LIGHT, ABYSS = "#1F8A8D", "#69B4AA", "#032027"
SERIES_COLORS = {"teal-mid": MID, "abyss-contour": LIGHT, "paper-cards": DEEP, "horizon": GOLD, "seesaw": GOLD, "spotlight": GOLD, "window": GOLD, "hourglass": GOLD, "band": GOLD, "junction": GOLD, "echo": GOLD, "chips": GOLD, "ceiling": GOLD}
ALLOWED_FONT_PX = {28, 34, 38, 40, 56, 72, 76}
ZERO_Y = 706          # 測深圖水面（0）


def load_series(series_id: str) -> dict:
    txt = W.series_file(series_id).read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    return yaml.safe_load(m.group(1))


def template_dir(series_id: str) -> Path:
    return W.series_dir(series_id) / "templates"


def load_visual(doc: dict) -> dict:
    """這則貼文的視覺設定。系列貼文讀 series/<id>/series.md；獨立貼文（spec 的 series 為空）讀 standalone/<觀念>/standalone.md，
    風格與模板都在那個資料夾，沒有系列名、沒有成員。回傳的 dict 有 id、name、members、_tdir（模板目錄）。"""
    if doc.get("series"):
        v = load_series(doc["series"])
        v["id"] = v.get("id", doc["series"])
        v["_tdir"] = template_dir(v["id"])
        return v
    d = W.standalone_dir(doc["concept"])
    m = re.match(r"^---\n(.*?)\n---", (d / "standalone.md").read_text(encoding="utf-8"), re.S)
    v = yaml.safe_load(m.group(1))
    v.update({"id": doc["concept"], "name": "", "members": [], "standalone": True, "_tdir": d / "templates"})
    return v


def planned_title_of(concept: str) -> str:
    """某個觀念在系列檔裡的 planned_title（獨立貼文的「延伸閱讀」列出已發布的系列貼文，標題用它）。"""
    for sid in W.series_ids():
        for mem in load_series(sid).get("members", []):
            if mem["concept"] == concept or concept in (mem.get("also") or []):
                return mem["planned_title"]
    raise KeyError(f"系列檔裡找不到觀念 {concept}")


def template_hash(tdir: Path) -> str:
    h = hashlib.sha1()
    for p in sorted(tdir.glob("*")):
        h.update(p.name.encode())
        h.update(p.read_bytes())
    return h.hexdigest()[:12]


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def bind_nums(s: str) -> str:
    """數字與它的單位、前綴詞之間的空白改成不斷行空格，避免「1.87／秒」「只轉／25%」被拆成兩行。
    只在渲染時處理，spec 與 alt-text 保持原文。DSO_NO_NUMBIND=1 只給測試用（驗證程式 B 抓得到拆行）。"""
    if os.environ.get("DSO_NO_NUMBIND"):
        return s
    if "$" in s:      # LaTeX 片段原樣保留，只處理片段以外的文字
        return "".join(p if i % 2 else bind_nums(p) for i, p in enumerate(re.split(r"(\$[^$]+\$)", s)))
    s = re.sub(r"(?<=[A-Za-z0-9])-(?=[A-Za-z0-9])", "-⁠", s)     # GPT-6、GPT-5.6：連字號後不斷行（不然會拆成「GPT-／6」）
    s = re.sub(r"(?<=[0-9%]) +(?=[\u4e00-\u9fff])", "\u00a0", s)      # 27% 的、GPT-6 單獨、1.87 秒
    s = re.sub(r"(?<=[\u4e00-\u9fff]) +(?=[0-9])", "\u00a0", s)       # 只轉 25%、費用 27%
    return re.sub(r"(?<=[0-9%]) +(?=[×=+/])|(?<=[×=+/]) +(?=[0-9])", "\u00a0", s)  # 算式（1/2 × 1/2 = 25%）不拆行


def title_html(s: str) -> str:
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span class="hl">{esc(m.group(1))}</span>', esc(bind_nums(s)))


def plain(s: str) -> str:
    return W.tex_plain(re.sub(r"\[\[(.+?)\]\]", r"\1", s))


# ---------------------------------------------------------------- SVG 元件
def wave(y0, amp, wl, ph, fill):
    pts = [f"{x},{y0 + amp * math.sin(2 * math.pi * x / wl + ph):.1f}" for x in range(0, WD + 1, 10)]
    return f'<path class="bg" d="M{" L".join(pts)} L{WD},{HT} L0,{HT} Z" fill="{fill}"/>'


def defs():
    return (f'<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{TEAL}"/><stop offset=".38" stop-color="{DEEP}"/>'
            f'<stop offset="1" stop-color="{ABYSS}"/></linearGradient>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".42"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>')


def waves(y, series_color):
    return (wave(y, 5, 520, 0.0, LIGHT) + wave(y + 24, 5, 470, 1.4, series_color)
            + wave(y + 48, 5, 560, 2.6, TEAL) + wave(y + 72, 5, 500, 4.0, "url(#sea)"))


def svg_wrap(inner):
    return (f'<svg class="gfx" width="{WD}" height="{HT}" viewBox="0 0 {WD} {HT}" '
            f'xmlns="http://www.w3.org/2000/svg">{defs()}{inner}</svg>')


# ---------------------------------------------------------------- 等深線系列（style: contour）的 SVG 元件
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），所以排版時要自己確保不壓到文字（看圖確認）。
def ring(cx, cy, r, seed, n=120, wob=0.10):
    """不規則閉合等深線：半徑隨角度起伏（幾個低頻諧波疊加），seed 決定相位；橫向略寬。"""
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        k = 1 + wob * (math.sin(2 * a + seed) * .6 + math.sin(3 * a + seed * 1.7) * .3 + math.sin(5 * a + seed * .4) * .1)
        pts.append((cx + r * k * 1.18 * math.cos(a), cy + r * k * math.sin(a)))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def contours(cx, cy, radii, color, op, sw=3, seed0=0.0):
    return "".join(f'<path class="bg" d="{ring(cx, cy, r, seed0 + i * .35)}" fill="none" stroke="{color}" '
                   f'stroke-opacity="{op}" stroke-width="{sw}"/>' for i, r in enumerate(radii))


def step_path(points, color, rejected=()):
    """步距遞減的路徑：點是每一步的落點，最後一點是目前的位置（金色，外圈淡光）；虛線小圓是被拒的落點。"""
    s = ""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        s += f'<line class="bg" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
    for x, y in points[:-1]:
        s += f'<circle class="bg" cx="{x}" cy="{y}" r="9" fill="{color}"/>'
    for x, y in rejected:
        s += f'<circle class="bg" cx="{x}" cy="{y}" r="9" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="4 4"/>'
    x, y = points[-1]
    return s + (f'<circle class="bg" cx="{x}" cy="{y}" r="60" fill="{GOLD}" fill-opacity=".30"/>'
                f'<circle class="bg" cx="{x}" cy="{y}" r="15" fill="{GOLD}"/>')


# 完整的一條路徑（7 個落點，步距遞減，向谷底 (800,1010) 收攏）；封面與文字張只畫前 k 個。
COVER_PATH = [(250, 1060), (400, 1110), (505, 1075), (585, 1022), (650, 1003), (705, 1002), (760, 1008)]
COVER_RADII = [60, 130, 205, 285, 370, 460, 555, 655, 760]


# ---------------------------------------------------------------- 一式四份系列（style: cards）的 SVG 元件
# 一份來源文件，長出四張投影片：列＝受眾（上專家、下非專家），欄＝長度（左長版、右短版）；
# 長版條列多、短版條列少。金色只給一張卡（目前這一張在講的那一版）。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時要自己確保不壓到文字（看圖確認）。
CARD_BULLETS = [5, 2, 5, 3]         # 四張卡的條列數：專家長、專家短、非專家長、非專家短


def slide_card(x, y, w, h, nb, gold=False, dark=False, edge=False):
    """一張小投影片：頂端標題列，下面是帶圓點的條列。dark=True 用在深色底（只有細框）。"""
    k = w / 270
    s = ""
    if gold:
        s += f'<ellipse class="bg" cx="{x + w / 2:.1f}" cy="{y + h / 2:.1f}" rx="{w * .75:.1f}" ry="{h * .85:.1f}" fill="url(#glow)"/>'
    stroke = (f' stroke="{GOLD}" stroke-width="5"' if gold else (f' stroke="{LIGHT}" stroke-opacity=".6" stroke-width="3"' if dark else
              (f' stroke="{LIGHT}" stroke-opacity=".35" stroke-width="2"' if edge else "")))
    s += f'<rect class="bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="{14 * k:.1f}" fill="{"none" if dark else "url(#sea)"}"{stroke}/>'
    c, op = (GOLD, 1) if gold else ((LIGHT, .6) if dark else (CREAM, 1))
    pad = w * .09
    s += f'<rect class="bg" x="{x + pad:.1f}" y="{y + pad:.1f}" width="{w * .42:.1f}" height="{11 * k:.1f}" rx="{5.5 * k:.1f}" fill="{c}" fill-opacity="{op}"/>'
    top = y + pad + 40 * k
    gap = (y + h - pad - top) / nb
    for i in range(nb):
        cy = top + i * gap + gap / 2
        s += f'<circle class="bg" cx="{x + pad + 6 * k:.1f}" cy="{cy:.1f}" r="{5 * k:.1f}" fill="{c}" fill-opacity="{op * .9:.2f}"/>'
        s += (f'<rect class="bg" x="{x + pad + 24 * k:.1f}" y="{cy - 4 * k:.1f}" width="{w - 2 * pad - 24 * k - (i % 3) * w * .1:.1f}" '
              f'height="{8 * k:.1f}" rx="{4 * k:.1f}" fill="{c}" fill-opacity="{op * .7:.2f}"/>')
    return s


def source_doc(x, y, w, h):
    """來源文件：米色紙面、藍綠細框、淡陰影、一疊字線。"""
    s = f'<rect class="bg" x="{x + 6}" y="{y + 9}" width="{w}" height="{h}" rx="10" fill="{DEEP}" fill-opacity=".14"/>'
    s += f'<rect class="bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CREAM}" stroke="{TEAL}" stroke-width="3"/>'
    n = int((h - 60) // 28)
    for i in range(n):
        s += f'<rect class="bg" x="{x + 24}" y="{y + 30 + i * 28}" width="{w - 48 - (i % 3) * 26}" height="8" rx="4" fill="{TEAL}" fill-opacity=".75"/>'
    return s


def link(d, color=TEAL, op=.6):
    return f'<path class="bg" d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="3"/>'


# 直切版面（2026-10-14 人選 H2）：右邊是一條深海直欄（x≥700），四張投影片錯開排列、橫跨米色與深色的交界（偶數張靠左、奇數張靠右一點），
# 金框一張一張往下換；封面左下角多一份來源文件，一條線接到最下面那張，再由一條匯流線往上分岔到其他三張。
# 圖表類版型要整幅寬度，改成右緣一條窄的索引欄（四張迷你投影片，金框同樣表示現在是哪一版）。
# 直欄與索引欄各有一個看不見的 class "g" 護欄矩形，文字壓進去程式 B 會抓到。
PANEL_X = 700       # 直欄左緣
GUARD_X = 620       # 護欄左緣：文字欄 80～600（寬 520），匯流線在 x=620
RAIL_X = 1032
CARD_W, CARD_H, CARD_GAP, CARD_Y0 = 400, 260, 36, 60


def stagger(gold, dark=False, doc=False):
    """四張投影片錯開排列。dark=True 用在深色整頁（帶走張）：直欄不畫，投影片只有細框。doc=True：左下角一份文件接到最下面那張。"""
    s = ""
    if not dark:
        s += f'<rect class="bg" x="{PANEL_X}" y="0" width="{WD - PANEL_X}" height="{HT}" fill="url(#sea)"/>'
    s += f'<rect class="g guard" x="{GUARD_X}" y="0" width="{WD - GUARD_X}" height="1300" fill="none" stroke="none"/>'
    xs = [640 + (k % 2) * 36 for k in range(4)]
    ys = [CARD_Y0 + k * (CARD_H + CARD_GAP) for k in range(4)]
    mids = [y + CARD_H / 2 for y in ys]
    if doc:
        dy = mids[3] - 125
        s += f'<g transform="rotate(-3 175 {mids[3]:.1f})">' + source_doc(80, dy, 190, 250) + '</g>'
        s += link(f"M270,{mids[3]:.1f} L{xs[3]},{mids[3]:.1f}")
        s += link(f"M{GUARD_X},{mids[3]:.1f} L{GUARD_X},{mids[0]:.1f}")
        for k in range(3):
            s += link(f"M{GUARD_X},{mids[k]:.1f} L{xs[k]},{mids[k]:.1f}")
        for k in range(4):
            s += f'<circle class="bg" cx="{GUARD_X}" cy="{mids[k]:.1f}" r="6" fill="{TEAL}" fill-opacity=".7"/>'
    for k in range(4):
        x, y = xs[k], ys[k]
        if not dark:
            s += f'<rect class="bg" x="{x + 8}" y="{y + 14}" width="{CARD_W}" height="{CARD_H}" rx="16" fill="{DEEP}" fill-opacity=".22"/>'
        s += slide_card(x, y, CARD_W, CARD_H, CARD_BULLETS[k], gold=(k == gold), dark=dark, edge=not dark)
    return s


def rail(gold):
    """圖表類版型的右緣索引欄：四張迷你投影片，金框 = 現在對應的版本。"""
    s = f'<rect class="bg" x="{RAIL_X}" y="0" width="{WD - RAIL_X}" height="{HT}" fill="{DEEP}"/>'
    s += f'<rect class="g guard" x="{RAIL_X}" y="0" width="{WD - RAIL_X}" height="1300" fill="none" stroke="none"/>'
    w, h, g = 30, 42, 16
    x, y0 = RAIL_X + 9, (HT - (4 * h + 3 * g)) / 2
    for k in range(4):
        y = y0 + k * (h + g)
        on = k == gold
        if on:
            s += f'<ellipse class="bg" cx="{x + w / 2}" cy="{y + h / 2}" rx="34" ry="40" fill="url(#glow)"/>'
        stroke = f' stroke="{GOLD}" stroke-width="3"' if on else f' stroke="{LIGHT}" stroke-opacity=".5" stroke-width="2"'
        s += f'<rect class="bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="url(#sea)"{stroke}/>'
        c = GOLD if on else CREAM
        for j, ww in enumerate((18, 12)):
            s += f'<rect class="bg" x="{x + 6}" y="{y + 11 + j * 11}" width="{ww}" height="4" rx="2" fill="{c}" fill-opacity=".85"/>'
    return s


def progress_dots(idx, n, dark=False, panel=False):
    """內頁右下角的一排小點：點數 = 這則的張數，金色是現在這一張，已看過的實心、還沒看的空心。"""
    col = LIGHT if (dark or panel) else TEAL
    gap = min(30, 300 / max(n - 1, 1)) if panel else 30      # 直欄裡只有 300px 的寬度，張數多時縮小間距
    x0 = (1044 if panel else 1000) - (n - 1) * gap
    s = ""
    for k in range(1, n + 1):
        x = x0 + (k - 1) * gap
        if k == idx:
            s += f'<circle class="bg" cx="{x}" cy="1282" r="10" fill="{GOLD}"/>'
        elif k < idx:
            s += f'<circle class="bg" cx="{x}" cy="1282" r="6" fill="{col}"/>'
        else:
            s += f'<circle class="bg" cx="{x}" cy="1282" r="6" fill="none" stroke="{col}" stroke-width="3"/>'
    return s


def bob(x, y_end, col, v="", emph=False):
    g = ""
    if emph:
        g += f'<circle class="bg" cx="{x}" cy="{y_end:.1f}" r="95" fill="url(#glow)"/>'
    return g


def est_lines(txt: str, per_line: float) -> int:
    """模擬 word-break: keep-all：只在標點或空白後斷行，其餘中文連續串不可拆。per_line = 一行容納的全形字數。"""
    txt = W.tex_plain(txt)       # LaTeX 片段用轉成純文字後的寬度估計
    def width(t):
        return sum(0 if ch == "\u2060" else 0.35 if ch == "\u00a0" else 1 if ord(ch) > 127 else 0.55 for ch in t)
    chunks = [c for c in re.split(r"(?<=[、，；,;。：:」』）])|(?<= )", txt) if c]
    lines, cur = 1, 0.0
    for c in chunks:
        w = width(c)
        if cur + w > per_line and cur > 0:
            lines, cur = lines + 1, 0.0
        cur += w
        while cur > per_line:
            lines, cur = lines + 1, cur - per_line
    return lines


def body_end(body: str, size: int = 38, line_h: float = 1.6) -> float:
    """補充文字（top=352）排完的底部 y；圖與表從這之下再留一點空白開始。"""
    return 352 + est_lines(body, 920 / size - 0.5) * size * line_h


def table_block(rows: list, y0: float, key_w: int = 300) -> tuple[str, str, float]:
    """對照表的橫線與格子。鍵可以寫「主｜小字」，小字（例如指標名稱）排在主字下面。
    key_w：鍵欄寬（預設 300px）；鍵很短、值很長時調小，值欄就變寬、列數變少。"""
    vx = 80 + key_w + 20
    vw = 1000 - vx
    parts, cells, y = "", "", y0
    for (k, v) in rows:
        main, _, sub = k.partition("｜")
        parts += f'<line class="g sep" x1="80" y1="{y}" x2="1000" y2="{y}" stroke="{DEEP}" stroke-width="2" opacity=".35"/>'
        cells += f'<div class="t abs cell k" style="left:80px;top:{y + 28}px;width:{key_w}px">{esc(main)}</div>'
        if sub:
            cells += f'<div class="t abs cell ks" style="left:80px;top:{y + 28 + 57}px;width:{key_w}px">{esc(sub)}</div>'
        cells += f'<div class="t abs cell" style="left:{vx}px;top:{y + 28}px;width:{vw}px">{esc(bind_nums(v))}</div>'
        lines = max(est_lines(bind_nums(v), vw / 38 - 0.7), est_lines(main, key_w / 38 - 0.4) + (1 if sub else 0))   # 用綁定後的文字估：不斷行空格不能斷行
        y += 56 + lines * 57 + 8
    parts += f'<line class="g sep" x1="80" y1="{y}" x2="1000" y2="{y}" stroke="{DEEP}" stroke-width="2" opacity=".35"/>'
    return parts, cells, y


# ---------------------------------------------------------------- 地平線（style: horizon，standalone/decision-transformer-reward-conditioning）的 SVG 元件
# 一條地平線，上面是深海、下面是米色紙面；先把太陽（目標）放在地平線上，再一步一步走向它。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時要自己確保不壓到文字（看圖確認）。
H_LINE = 700            # 封面地平線 y
H_SUN = (860, 700)      # 封面太陽（半圓，圓心在地平線上）


def h_defs():
    return (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ABYSS}"/>'
            f'<stop offset=".55" stop-color="{DEEP}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>'
            f'<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TEAL}"/>'
            f'<stop offset=".45" stop-color="{DEEP}"/><stop offset="1" stop-color="{ABYSS}"/></linearGradient></defs>')


def h_sun(cx, cy, r, color=GOLD, glow=True):
    """半個太陽：圓心在地平線 (cy) 上，只畫地平線以上的一半。"""
    cid = f"above{int(cx)}_{int(cy)}"
    s = f'<clipPath id="{cid}"><rect x="0" y="0" width="{WD}" height="{cy}"/></clipPath>'
    if glow:
        s += f'<circle class="bg" cx="{cx}" cy="{cy}" r="{r * 1.6:.0f}" fill="{color}" fill-opacity=".2" clip-path="url(#{cid})"/>'
    return s + f'<circle class="bg" cx="{cx}" cy="{cy}" r="{r}" fill="{color}" clip-path="url(#{cid})"/>'


def h_cover():
    return (h_defs() + f'<rect class="bg" x="0" y="0" width="{WD}" height="{H_LINE}" fill="url(#sky)"/>'
            + h_sun(*H_SUN, 96)
            + f'<line class="bg" x1="0" y1="{H_LINE}" x2="{WD}" y2="{H_LINE}" stroke="{LIGHT}" stroke-width="3"/>')


def h_strip(idx, n):
    """內頁頂端的深海細帶：一排小點 = 這則的張數，金色太陽是現在這一張（越後面越靠右，離地平線上的目標越近）。"""
    s = f'<rect class="bg" x="0" y="0" width="{WD}" height="64" fill="{DEEP}"/>'
    gap = min(48.0, 920.0 / max(n - 1, 1))
    x0 = 80
    for k in range(1, n + 1):
        x = x0 + (k - 1) * gap
        if k == idx:
            s += f'<circle class="bg" cx="{x}" cy="32" r="26" fill="{GOLD}" fill-opacity=".25"/><circle class="bg" cx="{x}" cy="32" r="13" fill="{GOLD}"/>'
        elif k < idx:
            s += f'<circle class="bg" cx="{x}" cy="32" r="6" fill="{CREAM}"/>'
        else:
            s += f'<circle class="bg" cx="{x}" cy="32" r="6" fill="none" stroke="{LIGHT}" stroke-width="3"/>'
    return s


def h_band(idx, n, y=1090):
    """文字張底部的一條地平線：深海帶，半個淡太陽，位置隨張數由左往右。"""
    cx = 160 + 760 * (idx - 1) / max(n - 1, 1)
    return (h_defs() + f'<rect class="bg" x="0" y="{y}" width="{WD}" height="{HT - y}" fill="url(#dusk)"/>'
            + h_sun(round(cx), y, 70, color=LIGHT, glow=False)
            + f'<line class="bg" x1="0" y1="{y}" x2="{WD}" y2="{y}" stroke="{LIGHT}" stroke-width="3"/>')


def h_takeaway():
    return (h_defs() + f'<rect class="bg" x="0" y="1090" width="{WD}" height="{HT - 1090}" fill="{ABYSS}"/>'
            + h_sun(*H_SUN[:1], 1090, 96)
            + f'<line class="bg" x1="0" y1="1090" x2="{WD}" y2="1090" stroke="{LIGHT}" stroke-width="3"/>')



# ---------------------------------------------------------------- 蹺蹺板（style: seesaw，standalone/bradley-terry-pairwise-preference）的 SVG 元件
# 一條梁架在支點上，重的一端疊 8 塊、輕的一端疊 2 塊（實力 8 對 2），梁向重的一邊傾斜；金色只給輕的那一端（爆冷的機會）。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時要自己確保不壓到文字（看圖確認）。
SS_HEAVY, SS_LIGHT = 8, 2


def ss_defs(prefix="ss"):
    return (f'<defs><linearGradient id="{prefix}blk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEAL}"/>'
            f'<stop offset="1" stop-color="{DEEP}"/></linearGradient></defs>')


def ss_seesaw(cx, cy, length, unit, tilt, dark=False, floor=True, thick=None, fh=None, floor_w=None):
    """蹺蹺板。tilt > 0：重的一端（左）壓低；梁的上緣在 y = cy - thick/2，方塊疊在梁上、隨梁一起轉；
    支點是三角形（頂在梁的中心），fh 是支點高度。dark=True 用在深色底（米色梁、淺藍綠方塊）。"""
    thick = thick or max(8, round(unit * .31))
    fh = fh or round(unit * 1.9)
    half = length / 2
    beam_c, heavy_c, tri_c = (CREAM, LIGHT, MID) if dark else (DEEP, "url(#ssblk)", TEAL)
    s = ""
    ux = cx - half + unit * .7
    for i in range(SS_HEAVY):
        col, row = i % 2, i // 2
        s += (f'<rect class="bg" x="{ux + col * unit:.1f}" y="{cy - thick / 2 - (row + 1) * unit:.1f}" width="{unit - 4:.1f}" '
              f'height="{unit - 4:.1f}" rx="{max(3, unit * .1):.1f}" fill="{heavy_c}"/>')
    lx = cx + half - unit * .7 - unit
    for i in range(SS_LIGHT):
        s += (f'<rect class="bg" x="{lx:.1f}" y="{cy - thick / 2 - (i + 1) * unit:.1f}" width="{unit - 4:.1f}" '
              f'height="{unit - 4:.1f}" rx="{max(3, unit * .1):.1f}" fill="{GOLD}"/>')
    beam = f'<rect class="bg" x="{cx - half:.1f}" y="{cy - thick / 2:.1f}" width="{length}" height="{thick}" rx="{thick / 2:.1f}" fill="{beam_c}"/>'
    out = f'<g transform="rotate({-tilt} {cx} {cy})">{beam}{s}</g>'
    out += f'<polygon class="bg" points="{cx},{cy + 2} {cx - fh * .65:.1f},{cy + fh} {cx + fh * .65:.1f},{cy + fh}" fill="{tri_c}"/>'
    if floor:
        fw = floor_w or length * 1.05
        out += (f'<line class="bg" x1="{cx - fw / 2:.1f}" y1="{cy + fh}" x2="{cx + fw / 2:.1f}" y2="{cy + fh}" '
                f'stroke="{LIGHT if dark else DEEP}" stroke-width="{max(3, thick // 3)}" stroke-linecap="round"/>')
    return out


def ss_cover():
    return ss_defs() + ss_seesaw(540, 1060, 900, 58, 10, fh=110)


def ss_corner(idx, n):
    """內頁頂端右側的小蹺蹺板：傾斜角隨頁數由 +8° 慢慢轉到 -8°（翻頁的進度，不是數據）。"""
    tilt = 8 - 16 * (idx - 2) / max(n - 3, 1)
    return ss_defs() + ss_seesaw(870, 92, 240, 14, tilt, fh=26, floor_w=250)


def ss_mid(idx, n):
    """文字張中段的蹺蹺板（那張沒有別的東西可畫）。"""
    tilt = 8 - 16 * (idx - 2) / max(n - 3, 1)
    return ss_defs() + ss_seesaw(540, 1010, 760, 44, tilt, fh=84)


def ss_takeaway():
    return ss_seesaw(540, 1125, 900, 52, 10, dark=True, fh=95)


# ---------------------------------------------------------------- 探照燈（style: spotlight，series/sag）的 SVG 元件
# 一片暗處的點與細線（所有可能的連結），一道探照燈照亮其中一個局部：光圈裡的點變亮、連線變金；光圈外留在暗處。
# 點的位置由固定亂數種子決定；光圈中心取「附近點最多」的幾個候選之一，落點隨則（封面、系列地圖）或張數（文字張）換。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時要自己確保不壓到文字（看圖確認）。
def sp_field(box, n, seed, pick, R, thr=190, dark=True, dim=None):
    """box = (x0, y0, x1, y1)；pick = 第幾個密度候選（0 起，超過就繞回）。回傳 SVG 片段。"""
    import random
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    pts = [(rnd.randint(x0, x1), rnd.randint(y0, y1)) for _ in range(n)]
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if math.dist(pts[i], pts[j]) < thr]
    dens = sorted(range(n), key=lambda i: -sum(1 for q in pts if math.dist(pts[i], q) < R))
    cx, cy = pts[dens[pick % 6]]
    inside = lambda q: math.dist(q, (cx, cy)) < R
    dim_c, dim_o = (CREAM, .13) if dark else (MID, .30)
    lit_node = CREAM if dark else DEEP
    s = (f'<defs><radialGradient id="spg"><stop offset="0" stop-color="{GOLD}" stop-opacity="{.5 if dark else .42}"/>'
         f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
         f'<circle class="bg" cx="{cx}" cy="{cy}" r="{R + 50}" fill="url(#spg)"/>')
    for i, j in edges:
        lit = inside(pts[i]) and inside(pts[j])
        s += (f'<line class="bg" x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}" '
              f'stroke="{GOLD if lit else dim_c}" stroke-width="{5 if lit else 2}" stroke-opacity="{1 if lit else dim_o}"/>')
    for q in pts:
        lit = inside(q)
        s += f'<circle class="bg" cx="{q[0]}" cy="{q[1]}" r="{14 if lit else 9}" fill="{lit_node if lit else dim_c}" fill-opacity="{1 if lit else dim_o + .06}"/>'
    s += (f'<circle class="bg" cx="{cx}" cy="{cy}" r="24" fill="{GOLD}"/>'
          f'<circle class="bg" cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{GOLD}" stroke-width="4"/>')
    return s


def sp_strip(idx, n, dark=False):
    """內頁右下角的窄帶：n 個點連成一條線，走過的連成金線、現在這張有一圈光，還沒到的是空心點（取代一排小點）。"""
    col = LIGHT if dark else TEAL
    gap = min(30, 480 / max(n - 1, 1))
    x0 = 1000 - (n - 1) * gap
    s = ""
    for k in range(1, n):
        a, b = x0 + (k - 1) * gap, x0 + k * gap
        s += (f'<line class="bg" x1="{a:.1f}" y1="1282" x2="{b:.1f}" y2="1282" '
              + (f'stroke="{GOLD}" stroke-width="4"' if k < idx else f'stroke="{col}" stroke-opacity=".35" stroke-width="2"') + '/>')
    for k in range(1, n + 1):
        x = x0 + (k - 1) * gap
        if k == idx:
            s += (f'<circle class="bg" cx="{x:.1f}" cy="1282" r="22" fill="{GOLD}" fill-opacity=".30"/>'
                  f'<circle class="bg" cx="{x:.1f}" cy="1282" r="10" fill="{GOLD}"/>')
        elif k < idx:
            s += f'<circle class="bg" cx="{x:.1f}" cy="1282" r="6" fill="{col}"/>'
        else:
            s += f'<circle class="bg" cx="{x:.1f}" cy="1282" r="6" fill="none" stroke="{col}" stroke-width="3"/>'
    return s



# ---------------------------------------------------------------- 視窗（style: window，series/claude-code）的 SVG 元件
# 米色紙面上一個深色的終端機視窗：封面是歪三度、從右下角探出、裡面一小段工作紀錄；內頁與帶走張是文字下方一個端正的視窗，
# 裡面是一行一行的紀錄（用圓角長條示意），金色游標停在第 k 行（k 隨張數往下走）。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時要自己確保不壓到文字（看圖確認）。
# 封面視窗裡的字（SVG text）只用 28／34 兩種字級，都是示意的假紀錄。
WN_ROW_PITCH = 70
WN_COVERS = [      # 每一則封面的假紀錄：(圖示, 標籤, 文字, 附註)；圖示 chev＝提示符號、dot＝工具呼叫、cur＝游標行
    [("chev", "", "fix the failing tests", ""), ("dot", "Bash", "npm test", "3 failed"), ("dot", "Read", "src/auth.ts", ""),
     ("dot", "Edit", "src/auth.ts", ""), ("dot", "Bash", "npm test", "all passed"), ("cur", "", "", "")],
    [("chev", "", "add a lint hook", ""), ("dot", "Read", "AGENTS.md", ""), ("dot", "Edit", ".agents/settings.json", ""),
     ("dot", "Bash", "npm run lint", "passed"), ("dot", "Task", "search the repo", "summary back"), ("cur", "", "", "")],
]


def wn_icon(kind, x, y):
    if kind == "chev":
        return f'<polyline class="bg" points="{x},{y - 14} {x + 18},{y} {x},{y + 14}" fill="none" stroke="{CREAM}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<circle class="bg" cx="{x + 9}" cy="{y}" r="11" fill="{LIGHT}"/>'


def wn_frame(x, y, w, h, rot=0, title="claude", dark=False):
    """視窗外框：深海底圓角、最深海的標題列、三顆淡淡的點、標題。回傳 (開頭, 結尾)；中間放以視窗左上角為原點的內容。"""
    bar = ABYSS if not dark else DEEP
    head = (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect class="bg" x="0" y="0" width="{w}" height="{h}" rx="22" fill="{DEEP}"' + (f' stroke="{LIGHT}" stroke-opacity=".5" stroke-width="3"' if dark else "") + '/>'
            f'<path class="bg" d="M0 72 V22 Q0 0 22 0 H{w - 22} Q{w} 0 {w} 22 V72 Z" fill="{bar}"/>'
            + "".join(f'<circle class="bg" cx="{40 + 36 * i}" cy="36" r="10" fill="{CREAM}" fill-opacity=".35"/>' for i in range(3))
            + f'<text class="bg" x="{w / 2}" y="46" text-anchor="middle" font-family="DSO" font-size="28" fill="{CREAM}" fill-opacity=".75">{title}</text>')
    return head, "</g>"


def wn_cover(mi):
    rows = WN_COVERS[mi % len(WN_COVERS)]
    head, tail = wn_frame(20, 760, 1100, 700, rot=-3)
    s = head
    for i, (ic, lab, txt, note) in enumerate(rows):
        y = 100 + i * WN_ROW_PITCH
        if ic == "cur":
            s += f'<rect class="bg" x="44" y="{y - 24}" width="26" height="48" fill="{GOLD}"/>'
            continue
        s += wn_icon(ic, 46, y)
        x = 92
        if lab:
            s += f'<text class="bg" x="{x}" y="{y + 12}" font-family="DSO" font-size="34" font-weight="700" fill="{LIGHT}">{lab}</text>'
            x += 34 * 0.62 * len(lab) + 30
        s += f'<text class="bg" x="{x:.0f}" y="{y + 12}" font-family="DSO" font-size="34" fill="{CREAM}">{esc(txt)}</text>'
        if note:
            x += 34 * 0.58 * len(txt) + 24
            s += f'<text class="bg" x="{x:.0f}" y="{y + 11}" font-family="DSO" font-size="28" fill="{CREAM}" fill-opacity=".7">{esc(note)}</text>'
    return s + tail


WN_BARS = [(.62, 1), (.40, 0), (.72, 0), (.30, 0), (.55, 0)]      # 一行一行的長條（相對寬度，第一行是提示符號）


def wn_deco(idx, dark=False, y0=800, h=370, x0=80, w=920):
    """文字下方的視窗：一行一行的圓角長條示意紀錄，金色游標（深色底改用米色）停在第 k 行行尾，k 隨張數往下走。"""
    head, tail = wn_frame(x0, y0, w, h, dark=dark)
    s = head
    nrow = min(len(WN_BARS), (h - 96) // WN_ROW_PITCH)
    cur = idx % nrow
    col = CREAM
    for i in range(nrow):
        y = 112 + i * WN_ROW_PITCH
        frac = WN_BARS[i][0]
        s += wn_icon("chev" if i == 0 else "dot", 46, y)
        bw = (w - 150) * frac
        s += f'<rect class="bg" x="92" y="{y - 8}" width="{bw:.0f}" height="16" rx="8" fill="{col}" fill-opacity="{.55 if i == 0 else .28}"/>'
        if i == cur:
            s += f'<rect class="bg" x="{92 + bw + 16:.0f}" y="{y - 24}" width="26" height="48" fill="{CREAM if dark else GOLD}"/>'
    return s + tail


def wn_takeaway():
    return wn_deco(0, dark=True, y0=930, h=290)


# ---------------------------------------------------------------- 沙漏系列（style: hourglass）的 SVG 元件
# 哲學 series/cerebras-rag/philosophy.md：上段異質、中段收窄成一條只有五格的窄帶、下段重新展開。
# 都用 class "bg"（背景層，不進程式 B 的文字與圖形重疊檢查），排版時自己確保不壓到文字。
HG_FIELDS = ("document", "embedding", "metadata", "source", "timestamp")
HG_GOLD_CELL = 2          # 金色永遠給 metadata 那一格（它是後面所有排序訊號的來源）


def hg_shape(kind, x, y, w, h, rot=0.0, op=1.0):
    """四種來源各畫成不同形狀（不填色，只有細外框：還沒被整理過的東西）。"""
    g = (f'<g class="bg" transform="translate({x:.1f},{y:.1f}) rotate({rot})" fill="none" '
         f'stroke="{MID}" stroke-width="3" stroke-opacity="{op}">')
    if kind == "bubble":        # 對話（Slack）
        g += f'<path d="M0 0 h{w} v{h - 16} h-{w * .62:.1f} l-15 16 v-16 H0 Z" stroke-linejoin="round"/>'
        for i in range(2):
            g += f'<line x1="16" y1="{24 + i * 20}" x2="{w - 24:.1f}" y2="{24 + i * 20}" stroke-opacity="{op * .55}"/>'
    elif kind == "doc":         # 文件（Wiki）：右上角折角
        g += f'<path d="M0 0 h{w - 20:.1f} l20 20 v{h - 20:.1f} H0 Z" stroke-linejoin="round"/><path d="M{w - 20:.1f} 0 v20 h20"/>'
        for i in range(3):
            g += f'<line x1="14" y1="{28 + i * 18}" x2="{w - 14:.1f}" y2="{28 + i * 18}" stroke-opacity="{op * .55}"/>'
    elif kind == "code":        # 程式碼：一對角括號
        g += (f'<rect width="{w}" height="{h}" rx="6"/>'
              f'<path d="M{w * .32:.1f} {h * .3:.1f} L{w * .19:.1f} {h * .5:.1f} L{w * .32:.1f} {h * .7:.1f}" stroke-linecap="round"/>'
              f'<path d="M{w * .68:.1f} {h * .3:.1f} L{w * .81:.1f} {h * .5:.1f} L{w * .68:.1f} {h * .7:.1f}" stroke-linecap="round"/>')
    else:                       # ticket（Jira）：左右各一個撕票口
        g += (f'<path d="M0 0 h{w} v{h} H0 Z" stroke-linejoin="round"/>'
              f'<path d="M0 {h * .45:.1f} h10 M{w} {h * .45:.1f} h-10"/>'
              f'<circle cx="{w * .5:.1f}" cy="{h * .5:.1f}" r="8" stroke-opacity="{op * .8}"/>')
    return g + "</g>"


def hg_waist(cx, y, bw=460, h=72, glow=False):
    """窄帶：一條只有五格的深海色塊，金色給 metadata 那一格。"""
    x0, cw = cx - bw / 2, bw / 5
    s = f'<ellipse class="bg" cx="{cx}" cy="{y + h / 2}" rx="{bw * .62:.0f}" ry="86" fill="url(#glow)"/>' if glow else ""
    s += f'<rect class="bg" x="{x0:.1f}" y="{y}" width="{bw}" height="{h}" rx="8" fill="{DEEP}"/>'
    for i in range(5):
        on = i == HG_GOLD_CELL
        s += (f'<rect class="g mark" data-e="{int(on)}" x="{x0 + i * cw + 6:.1f}" y="{y + 14}" '
              f'width="{cw - 12:.1f}" height="{h - 28}" rx="4" fill="{GOLD if on else CREAM}" '
              f'fill-opacity="{1 if on else .22}"/>')
    return s


def hg_cover(mi):
    """封面：上段四種來源收斂 → 中段窄帶 → 下段重新展開。
    每一則強調不同的一段（第 1 則腰以上、第 2 則腰以下、第 3 則腰本身），其餘那段畫淡。"""
    up = 1.0 if mi % 3 == 0 else (.55 if mi % 3 == 1 else .78)
    dn = .55 if mi % 3 == 0 else (1.0 if mi % 3 == 1 else .78)
    cx, wy = WD / 2, 430
    s = ""
    for kind, x, rot, name in (("bubble", 150, -6, "Slack"), ("doc", 390, 5, "Wiki"),
                               ("code", 660, -3, "程式碼"), ("ticket", 900, 7, "Jira")):
        s += hg_shape(kind, x - 72, 150, 144, 96, rot=rot, op=up)
        s += (f'<text class="bg" x="{x}" y="{284}" text-anchor="middle" font-family="DSO" font-size="28" '
              f'fill="{DEEP}" fill-opacity="{up * .85:.2f}">{esc(name)}</text>')
        s += (f'<path class="bg" d="M{x} 302 C {x} 364, {cx} 344, {cx} {wy - 14}" stroke="{MID}" '
              f'stroke-width="2" fill="none" stroke-opacity="{up * .6:.2f}"/>')
    s += hg_waist(cx, wy, glow=(mi % 3 == 2))
    for dx in (-330, -170, 0, 170, 330):
        s += (f'<path class="bg" d="M{cx} {wy + 86} C {cx} {wy + 142}, {cx + dx} {wy + 122}, '
              f'{cx + dx} {wy + 184}" stroke="{LIGHT}" stroke-width="2" fill="none" stroke-opacity="{dn * .75:.2f}"/>')
        s += f'<circle class="bg" cx="{cx + dx}" cy="{wy + 194}" r="9" fill="{LIGHT}" fill-opacity="{dn * .8:.2f}"/>'
    s += f'<rect class="bg" x="0" y="1234" width="{WD}" height="116" fill="{DEEP}"/>'
    return s


def hg_deco(idx, n, y0=790, h=320):
    """內頁下半的裝飾：五條線收束到中央的窄口、再展開成五條（對稱，才看得出沙漏的形）。
    用直線不用曲線；上段中藍綠、下段淺藍綠；展開的五條裡有一條是金色，隨張數換一條。"""
    cx, ym = WD / 2, y0 + h / 2
    lit = (idx - 1) % 5
    s = ""
    for k in range(5):
        x = 140 + k * 200
        s += (f'<line class="bg" x1="{x}" y1="{y0}" x2="{cx - 50}" y2="{ym - 13}" stroke="{MID}" '
              f'stroke-width="2" stroke-opacity=".5"/>')
        s += f'<circle class="bg" cx="{x}" cy="{y0}" r="7" fill="none" stroke="{MID}" stroke-width="3" stroke-opacity=".7"/>'
        on = k == lit
        s += (f'<line class="bg" x1="{cx + 50}" y1="{ym + 13}" x2="{x}" y2="{y0 + h}" '
              f'stroke="{GOLD if on else LIGHT}" stroke-width="{3 if on else 2}" stroke-opacity="{1 if on else .5}"/>')
        s += (f'<circle class="bg" cx="{x}" cy="{y0 + h}" r="{9 if on else 6}" '
              f'fill="{GOLD if on else LIGHT}" fill-opacity="{1 if on else .75}"/>')
    s += f'<rect class="bg" x="{cx - 58}" y="{ym - 15}" width="116" height="30" rx="7" fill="{DEEP}"/>'
    for i in range(5):
        s += (f'<rect class="bg" x="{cx - 50 + i * 20}" y="{ym - 8}" width="14" height="16" rx="3" '
              f'fill="{CREAM}" fill-opacity=".30"/>')
    return s


def hg_corner(idx, n):
    """右上角的小沙漏：上半的沙隨進度減少、下半增加（沙的高度＝這一則讀到哪裡），落下的那一粒是金色。"""
    x, y, w, h = 912, 44, 68, 72
    t = idx / max(n, 1)
    s = (f'<path class="bg" d="M{x} {y} L{x + w} {y} L{x + w / 2} {y + h / 2} L{x + w} {y + h} L{x} {y + h} '
         f'L{x + w / 2} {y + h / 2} Z" fill="none" stroke="{MID}" stroke-width="3" stroke-linejoin="round"/>')
    ut = (1 - t) ** .5                                   # 上半剩下的沙：一個與輪廓同形的小三角
    if ut > .04:
        hw, hh = w / 2 * ut, h / 2 * ut
        s += (f'<path class="bg" d="M{x + w / 2 - hw:.1f} {y + h / 2 - hh:.1f} L{x + w / 2 + hw:.1f} '
              f'{y + h / 2 - hh:.1f} L{x + w / 2:.1f} {y + h / 2:.1f} Z" fill="{MID}" fill-opacity=".55"/>')
    lt = t ** .5
    if lt > .04:
        hw, hh = w / 2 * lt, h / 2 * lt
        s += (f'<path class="bg" d="M{x + w / 2:.1f} {y + h / 2:.1f} L{x + w / 2 + hw:.1f} {y + h / 2 + hh:.1f} '
              f'L{x + w / 2 - hw:.1f} {y + h / 2 + hh:.1f} Z" fill="{MID}" fill-opacity=".55"/>')
    s += f'<circle class="bg" cx="{x + w / 2}" cy="{y + h / 2 + 12}" r="5" fill="{GOLD}"/>'
    return s


def hg_takeaway():
    """帶走張（深色底）：下半一個大沙漏的輪廓，窄口一道金色細流。"""
    cx, y, w, h = WD / 2, 830, 700, 410      # 2026-10-31 編輯：帶走張下半太空 → 沙漏放大、沙的對比提高
    s = (f'<path class="bg" d="M{cx - w / 2} {y} L{cx + w / 2} {y} L{cx} {y + h / 2} L{cx + w / 2} {y + h} '
         f'L{cx - w / 2} {y + h} L{cx} {y + h / 2} Z" fill="none" stroke="{LIGHT}" stroke-opacity=".42" '
         f'stroke-width="4" stroke-linejoin="round"/>')
    for k, op in ((1, .30), (2, .22)):      # 下半積起來的沙：兩層由寬到窄的橫條
        hw = w / 2 * (1 - k * .3)
        s += (f'<path class="bg" d="M{cx - hw:.1f} {y + h} L{cx + hw:.1f} {y + h} L{cx:.1f} '
              f'{y + h - hw * h / w:.1f} Z" fill="{LIGHT}" fill-opacity="{op}"/>')
    s += f'<ellipse class="bg" cx="{cx}" cy="{y + h / 2}" rx="78" ry="58" fill="url(#glow)"/>'
    s += f'<circle class="bg" cx="{cx}" cy="{y + h / 2}" r="9" fill="{GOLD}"/>'
    return s


# ---------------------------------------------------------------- 分岔軌道系列（style: junction）的 SVG 元件
# 哲學 series/universal-rag/philosophy.md：一條主線進來，在岔口分成好幾條軌道，只有一條是金色。都用 class "bg"。
def jc_fork(x0, y0, ys, hot, trunk=DEEP, col=TEAL, sw=10, trunk_sw=16, x_end=WD, x_start=0):
    """主線從 (x_start, y0) 到岔口 x0，再分成 ys 這幾條軌道到 x_end；hot 那一條（或那幾條：list，多選）是金色、畫在最上層。"""
    s = ""
    mid = x0 + (x_end - x0) * .42
    hots = set(hot) if isinstance(hot, (list, tuple, set)) else {hot}
    for i, y in sorted(enumerate(ys), key=lambda k: k[0] in hots):
        c_, w_ = (GOLD, sw + 6) if i in hots else (col, sw)
        s += (f'<path class="bg" d="M{x0} {y0} C{mid:.1f} {y0},{mid:.1f} {y},{x_end} {y}" fill="none" '
              f'stroke="{c_}" stroke-width="{w_}" stroke-linecap="round"/>')
    s += f'<line class="bg" x1="{x_start}" y1="{y0}" x2="{x0}" y2="{y0}" stroke="{trunk}" stroke-width="{trunk_sw}" stroke-linecap="round"/>'
    s += f'<circle class="bg" cx="{x0}" cy="{y0}" r="{trunk_sw * 1.5:.0f}" fill="{trunk}"/>'
    return s


def jc_ys(y0, gap, n=6):
    return [y0 + gap * i for i in range(n)]


def jc_cover(mi, branches=None, hot=None, fork=None):
    """封面：下半一個大岔口，軌道通到畫面右緣；每一則亮的軌道不同。回傳 (svg, html)。
    branches（選用，2026-11-10）：每條軌道右端的標籤（2～7 個，例如文字／表格／圖片／影片），封面圖就說出這則在講哪條路；
    hot：亮哪幾條（list，可多條＝多選；有 branches 就必填，金色那條是內容）。標籤是內容：要被封面引用的主張涵蓋（程式 A）。"""
    if not branches:
        return jc_fork(250, 985, jc_ys(760, 90), (3 + 2 * mi) % 6), ""
    if not 2 <= len(branches) <= 7:
        raise ValueError(f"封面 branches 要 2～7 個，現在 {len(branches)} 個")
    n = len(branches)
    if not hot or not all(isinstance(h, int) and 0 <= h < n for h in hot):
        raise ValueError(f"封面有 branches 就要寫 hot（亮起的軌道序號 list，0～{n - 1}）")
    ys = [760 + 450 * i / (n - 1) for i in range(n)]
    hots = list(hot)
    pills, html = "", ""
    fs, ph = (34, 76) if n <= 5 else (28, 62)          # 軌道多（6、7 條）時站牌與字都小一號，站牌才不會疊在一起
    for i, (b, y) in enumerate(zip(branches, ys)):      # 軌道右端一塊站牌（軌道從站牌底下穿過）；字的背景是站牌，對比才量得準
        on = i in hots
        tw = sum(fs if ord(ch) > 0x2E80 else fs * .58 for ch in b)
        x_ = 1000 - tw - 56
        pills += (f'<rect class="bg" x="{x_:.1f}" y="{y - ph / 2:.1f}" width="{tw + 56:.1f}" height="{ph}" rx="{ph / 2:.0f}" '
                  f'fill="{GOLD if on else CREAM}" stroke="{GOLD if on else TEAL}" stroke-width="4"/>')
        html += (f'<div class="t abs {"dn" if fs == 34 else "dl"}" style="left:{x_ + 28:.1f}px;top:{y - fs * .65:.1f}px;width:{tw:.1f}px;text-align:center;white-space:nowrap;'
                 f'color:{DEEP if on else TEAL}">{esc(b)}</div>')
    if fork:      # 選用：岔口上方一句話（例如「先判斷」），讓冷讀者看得出是在岔口挑路（2026-11-10 編輯、讀者：金色那條是「該走的路」還是「AI 走的路」）
        html += f'<div class="t abs dn" style="left:90px;top:{985 - 96}px;width:320px;text-align:center;white-space:nowrap;color:{DEEP}">{esc(fork)}</div>'
    return jc_fork(250, 985, ys, hots) + pills, html


def jc_corner(idx, n):
    """內頁右上角的小岔口：金色軌道隨讀到第幾張往下換。"""
    return jc_fork(930, 90, jc_ys(60, 20, 4), min(3, 4 * (idx - 1) // max(n - 1, 1)), sw=4, trunk_sw=6, x_end=1000, x_start=896)


def jc_deco(idx, n):
    """文字張與沒有名詞表的脈絡張：下半一個中型岔口，金色軌道隨張數換。"""
    return jc_fork(220, 1035, jc_ys(900, 54), min(5, 6 * (idx - 1) // max(n - 1, 1)), sw=8, trunk_sw=12)


def jc_takeaway(mi):
    """帶走張（深色底）：底部的岔口，軌道淺色、金色那一條不變。"""
    return jc_fork(250, 1120, jc_ys(1030, 36), (3 + 2 * mi) % 6, trunk=CREAM, col=MID, sw=6, trunk_sw=10)


# ---------------------------------------------------------------- 複寫系列（style: echo）的 SVG 元件
# 哲學 series/prompt-repetition/philosophy.md：同一排字塊印兩次；第一排是淡的空框（讀的當下還不知道後文），
# 第二排是實心、其中一格金色，從金色那格拉細線回到第一排的每一格（第二遍看得到整個第一遍）。都用 class "bg"，純裝飾。
EC_WIDTHS = (96, 150, 70, 182, 112, 132, 84, 160, 104, 140)     # 字塊寬度像一句話裡長短不一的詞；兩排完全相同


def ec_cells(x0, x1, gap=14, start=0):
    """從 x0 排到 x1（可超出畫布＝貼齊出血），回傳 [(x, w), …]；寬度循環取 EC_WIDTHS，start 決定從第幾個詞開始。"""
    out, x, i = [], x0, start
    while x < x1:
        w = EC_WIDTHS[i % len(EC_WIDTHS)]
        out.append((x, w))
        x += w + gap
        i += 1
    return out


def ec_row(cells, y, h, kind, gold=None, dark=False, rx=10):
    """一排字塊。kind='ghost'：第一遍（淡的空框）；kind='solid'：第二遍（實心），gold 那格金色。"""
    s = ""
    for i, (x, w) in enumerate(cells):
        if kind == "ghost":
            s += (f'<rect class="bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" '
                  f'stroke="{LIGHT if dark else TEAL}" stroke-opacity="{.75 if dark else .55}" stroke-width="4" stroke-dasharray="10 8"/>')
        else:
            c = GOLD if i == gold else (MID if dark else TEAL)
            s += f'<rect class="bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
    return s


def ec_fan(cells_top, y_top, cells_bot, y_bot, gold, dark=False, sw=3):
    """從第二排金色那格的上緣，拉細曲線回到第一排每一格的下緣。"""
    gx = cells_bot[gold][0] + cells_bot[gold][1] / 2
    s = ""
    for x, w in cells_top:
        cx = x + w / 2
        if cx < 0 or cx > WD:
            continue
        my = (y_top + y_bot) / 2
        s += (f'<path class="bg" d="M{gx:.1f} {y_bot} C{gx:.1f} {my:.1f},{cx:.1f} {my:.1f},{cx:.1f} {y_top}" fill="none" '
              f'stroke="{LIGHT if dark else TEAL}" stroke-opacity="{.55 if dark else .45}" stroke-width="{sw}"/>')
    return s


def ec_cover(mi):
    """封面：上下兩條貼齊出血的字塊帶，夾住中間的標題與副標。上帶是第一遍（空框），下帶是同一排的第二遍（實心）、金色那格每一則不同。"""
    top = ec_cells(-40, WD + 40, start=mi * 3)
    bot = ec_cells(-40, WD + 40, start=mi * 3)
    vis = [i for i, (x, w) in enumerate(bot) if x > 60 and x + w < WD - 60]
    gold = vis[(1 + 2 * mi) % len(vis)]
    return ec_row(top, 168, 84, "ghost") + ec_row(bot, 1080, 84, "solid", gold)


def ec_corner(idx, n):
    """內頁右上角：兩排各 5 個小字塊（上空框、下實心），下排的金色那格隨讀到第幾張往右移。"""
    ws = (34, 22, 40, 26, 30)
    xs, x = [], 842
    for w in ws:
        xs.append((x, w))
        x += w + 8
    g = min(4, 5 * (idx - 1) // max(n - 1, 1))
    return ec_row(xs, 64, 16, "ghost", rx=4).replace('stroke-width="4" stroke-dasharray="10 8"', 'stroke-width="2.5" stroke-dasharray="5 4"') + \
        ec_row(xs, 98, 16, "solid", g, rx=4)


def ec_deco(idx, n, y_top=880, y_bot=1110, h=52):
    """文字張與沒有名詞表的脈絡張：下半兩排字塊，金色那格（隨張數往右移）拉細線回到第一排每一格。"""
    cells = ec_cells(80, 1000, gap=12, start=idx)
    while cells and cells[-1][0] + cells[-1][1] > 1000:
        cells.pop()
    g = min(len(cells) - 1, len(cells) * (idx - 1) // max(n - 1, 1))
    return ec_fan(cells, y_top + h, cells, y_bot, g) + ec_row(cells, y_top, h, "ghost") + ec_row(cells, y_bot, h, "solid", g)


def ec_takeaway(mi):
    """帶走張（深色底）：底部兩排字塊與細線，顏色變淺，金色那格不變。"""
    cells = ec_cells(80, 1000, gap=12, start=mi * 3)
    while cells and cells[-1][0] + cells[-1][1] > 1000:
        cells.pop()
    g = (1 + 2 * mi) % len(cells)
    return ec_fan(cells, 1010 + 40, cells, 1150, g, dark=True, sw=2.5) + ec_row(cells, 1010, 40, "ghost", dark=True) + ec_row(cells, 1150, 40, "solid", g, dark=True)


# ---------------------------------------------------------------- 籌碼系列（style: chips）的 SVG 元件
# 哲學 series/cer/philosophy.md：每個答案是一疊籌碼，一枚籌碼是一條推理路徑，籌碼的厚度是那條路徑的自信度。
# 枚數最多的那疊不一定最高；最高的那疊頂端一枚金色（被選中的答案）。都用 class "bg"，純裝飾、不帶數據。
CH_SETS = (((.30, .30, .30, .30, .30), (1, 1, 1), (.45, .55)),          # 第 1 則：中間那疊枚數少、最高
           ((.95, 1, .9), (.30, .35, .30, .30), (.5, .4)),              # 第 2 則：左邊那疊最高
           ((.35, .45), (.30, .30, .30, .30), (.9, 1, 1)))              # 第 3 則：右邊那疊最高


def ch_stack(cx, base, ths, w, tmin, tmax, gap, gold=False, dark=False, rx=None):
    """一疊籌碼：由 base 往上疊，ths 是每一枚的自信度（0～1，換成厚度 tmin～tmax）；gold=True 時頂端那枚是金色。回傳 (svg, 頂端 y)。"""
    s, y = "", base
    rx = rx if rx is not None else min(10, tmin / 2)
    for k, c in enumerate(ths):
        t = tmin + (tmax - tmin) * c
        y -= t
        top = k == len(ths) - 1
        col = GOLD if (gold and top) else (MID if dark else TEAL)
        s += f'<rect class="bg" x="{cx - w / 2:.1f}" y="{y:.1f}" width="{w}" height="{t:.1f}" rx="{rx:.1f}" fill="{col}"/>'
        y -= gap
    return s, y + gap


def ch_height(ths, tmin, tmax, gap):
    return sum(tmin + (tmax - tmin) * c for c in ths) + gap * (len(ths) - 1)


def ch_row(stacks, xs, base, w, tmin, tmax, gap, dark=False, floor=True, x0=None, x1=None, sw=6):
    """一排籌碼疊＋底線；總高最高的那一疊頂端金色。"""
    hs = [ch_height(t, tmin, tmax, gap) for t in stacks]
    win = hs.index(max(hs))
    s = ""
    if floor:
        a, b = (x0 if x0 is not None else xs[0] - w), (x1 if x1 is not None else xs[-1] + w)
        s += f'<line class="bg" x1="{a}" y1="{base + sw / 2 + 4}" x2="{b}" y2="{base + sw / 2 + 4}" stroke="{CREAM if dark else DEEP}" stroke-width="{sw}" stroke-linecap="round"/>'
    top = base
    for i, (t, x) in enumerate(zip(stacks, xs)):
        s_, y_ = ch_stack(x, base, t, w, tmin, tmax, gap, gold=i == win, dark=dark)
        s += s_
        top = min(top, y_)
    return s, top


def ch_cover(mi):
    """封面：下半三疊籌碼站在一條貼齊兩側的底線上（底 y=1190）。回傳 (svg, 最高那疊頂端 y)。"""
    return ch_row(CH_SETS[mi % len(CH_SETS)], (225, 540, 855), 1190, 270, 30, 118, 10, x0=0, x1=WD, sw=8)


def ch_corner(idx, n):
    """內頁右上角：三疊小籌碼；金色（最高那疊）隨讀到第幾張換一疊。"""
    sets = ((.2, .2, .2, .2), (1, 1), (.4,))
    k = min(2, 3 * (idx - 1) // max(n - 1, 1))
    order = [sets[(j - k) % 3] for j in range(3)]
    return ch_row(order, (902, 948, 994), 112, 36, 5, 16, 3, floor=False)[0]


def ch_deco(idx, n):
    """文字張與沒有名詞表的脈絡張：下半一排五疊籌碼（底 y=1180、頂端不高於 y=880），最高那疊隨張數往右移。"""
    base_sets = ((.3, .3, .3, .3), (.4, .5), (.3, .3, .3), (.5,), (.35, .3, .3))
    k = min(4, 5 * (idx - 1) // max(n - 1, 1))
    stacks = [list(t) for t in base_sets]
    stacks[k] = [1, .95, 1]
    return ch_row(stacks, (170, 355, 540, 725, 910), 1180, 150, 18, 82, 8, x0=80, x1=1000)[0]


def ch_takeaway(mi):
    """帶走張（深色底）：底部三疊淺色籌碼，金色那枚與封面同一疊。"""
    return ch_row(CH_SETS[mi % len(CH_SETS)], (250, 540, 830), 1190, 180, 14, 44, 7, dark=True, x0=80, x1=1000, sw=5)[0]


# ---------------------------------------------------------------- 低天花板系列（style: ceiling）的 SVG 元件
# 哲學 series/ragu/philosophy.md：一張知識圖擠在一道厚重的天花板下面，點與線往上長、長到天花板就停；
# 只有一個點頂到天花板，那一點是金色。都用 class "bg"，純裝飾、不帶數據。
# 圖的骨架（u, v 在 0～1；v=0 是天花板下緣）：節點 (u, v, 半徑比例)，邊是節點序號的配對。
CL_NODES = ((.06, .55, .7), (.17, .25, .9), (.25, .70, .6), (.36, .42, 1.0), (.47, .80, .7), (.55, .12, 1.0),
            (.63, .55, .8), (.74, .30, .9), (.80, .78, .6), (.90, .45, .8), (.97, .15, .6))
CL_EDGES = ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (5, 7), (6, 7), (6, 8), (7, 9), (8, 9), (9, 10), (1, 5), (7, 10))
CL_TOPS = (5, 1, 10)          # 每一則頂到天花板（金色）的節點：第 1 則中間、第 2 則左邊、第 3 則右邊，之後輪替


def cl_graph(x0, x1, ceil_y, depth, r, top_i, dark=False, ceil_sw=14, bleed=False, nodes=CL_NODES, edges=CL_EDGES):
    """天花板（y=ceil_y 的粗線）＋下面一張圖：top_i 那個節點頂到天花板（金色），其他節點往下錯落。回傳 svg。"""
    pts = []
    for k, (u, v, s) in enumerate(nodes):
        rr = r * (1.25 if k == top_i else s)
        cy = ceil_y + ceil_sw / 2 + rr if k == top_i else ceil_y + ceil_sw / 2 + r * 1.6 + v * depth
        pts.append((x0 + u * (x1 - x0), cy, rr))
    line_c = MID if not dark else LIGHT
    node_c = TEAL if not dark else LIGHT
    s = ""
    for a, b in edges:
        s += (f'<line class="bg" x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" '
              f'stroke="{line_c}" stroke-width="{max(2, r / 6):.1f}" stroke-opacity=".75"/>')
    for k, (x, y, rr) in enumerate(pts):
        s += f'<circle class="bg" cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{GOLD if k == top_i else node_c}"/>'
    a, b = (0, WD) if bleed else (x0 - r * 2, x1 + r * 2)
    s += f'<line class="bg" x1="{a}" y1="{ceil_y}" x2="{b}" y2="{ceil_y}" stroke="{CREAM if dark else DEEP}" stroke-width="{ceil_sw}" stroke-linecap="{"butt" if bleed else "round"}"/>'
    return s


def cl_bottom(x0, x1, ceil_y, depth, r):
    """圖的最低點（給排版檢查用）。"""
    return ceil_y + 14 + r * 1.6 + max(v for _, v, _ in CL_NODES) * depth + r


CL_COVER = (80, 1000, 30, 1200)          # 封面：圖的左右界、節點半徑、圖最低點的上限（頁腳在 y=1262）
CL_COVER_TITLE_TOP = 170                 # 封面標題的位置（2026-11-23 人說圖在上、字在下像上下顛倒 → 改成字在上、圖在下）


def cl_cover(mi, text_bottom=600):
    """封面：標題與副標在上；文字下方一道貼齊兩側的天花板，知識圖擠在它下面、往下長到 y≈1200。
    text_bottom＝副標底緣。節點（含金色那顆）都留在左右 80px 邊界內。回傳 (svg, 天花板 y, 圖的最低點 y)。"""
    x0, x1, r, floor = CL_COVER
    x0, x1 = x0 + r * 1.25, x1 - r * 1.25
    cy = int(text_bottom + 70)
    dp = floor - (cy + 14 + r * 1.6 + r) - 0
    dp = dp / max(v for _, v, _ in CL_NODES)
    return cl_graph(x0, x1, cy, dp, r, CL_TOPS[mi % len(CL_TOPS)], ceil_sw=28, bleed=True), cy, cl_bottom(x0, x1, cy, dp, r)


def cl_corner(idx, n):
    """內頁右上角：一小段天花板下面四個點；頂到天花板的那一點隨讀到第幾張換位置。"""
    nodes = ((0, .5, .8), (.33, .1, 1), (.66, .6, .8), (1, .2, .9))
    edges = ((0, 1), (1, 2), (2, 3), (1, 3))
    k = min(3, 4 * (idx - 1) // max(n - 1, 1))
    return cl_graph(906, 994, 86, 22, 7, k, ceil_sw=6, nodes=nodes, edges=edges)


def cl_deco(idx, n):
    """文字張與沒有名詞表的脈絡張：下半一道天花板（y=860）與一張圖；頂到天花板的那一點隨張數往右移。"""
    order = (0, 1, 3, 5, 7, 9, 10)
    k = order[min(len(order) - 1, len(order) * (idx - 1) // max(n - 1, 1))]
    return cl_graph(110, 970, 860, 200, 18, k, ceil_sw=10)


def cl_takeaway(mi):
    """帶走張（深色底）：底部一道米色天花板與淺色的圖，金色那點與封面同一個。"""
    return cl_graph(110, 970, 960, 150, 16, CL_TOPS[mi % len(CL_TOPS)], dark=True, ceil_sw=8)


# ---------------------------------------------------------------- 濃淡帶系列（style: band）的 SVG 元件
# 哲學 series/llm-as-a-verifier/philosophy.md：一條橫貫全寬的帶子，越可能的分數越濃；金針停在濃淡分佈的期望值。
# 都用 class "bg"（背景層），排版時自己確保不壓到文字。分佈純示意（不是實驗數據），每一則一種。
BD_DISTS = ((0.02, 0.05, 0.13, 0.35, 0.45),     # 第 1 則：最濃在右端
            (0.10, 0.38, 0.30, 0.15, 0.07),     # 第 2 則：最濃偏左
            (0.30, 0.08, 0.06, 0.16, 0.40))     # 第 3 則：兩頭濃、中間淡
BD_X0, BD_X1 = 60, 1020          # 刻度 1 與 5 的 x（帶子本身貼齊畫布兩端）


def bd_shade(q, dark=False):
    """機率 → 濃淡。米色底：米色 → 淺藍綠 → 中藍綠 → 深海；深色底反過來，越重越亮。"""
    stops = ([(0, (0x01, 0x35, 0x3F)), (.12, (0x1F, 0x8A, 0x8D)), (.25, (0x69, 0xB4, 0xAA)), (.45, (0xF2, 0xE0, 0xC0))] if dark else
             [(0, (0xF2, 0xE0, 0xC0)), (.12, (0x69, 0xB4, 0xAA)), (.25, (0x1F, 0x8A, 0x8D)), (.45, (0x01, 0x35, 0x3F))])
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if q <= b:
            f = (q - a) / (b - a)
            return "#%02x%02x%02x" % tuple(round(x + (y - x) * f) for x, y in zip(ca, cb))
    return "#%02x%02x%02x" % stops[-1][1]


def bd_ev(p):
    return sum((i + 1) * q for i, q in enumerate(p))


def bd_x(v):
    return BD_X0 + (v - 1) / 4 * (BD_X1 - BD_X0)


def bd_band(y, h, p, needle_v, gid, ticks=True, dark=False, nw=8, over=36):
    """一條全寬帶子＋（可選）1～5 刻度＋金針。needle_v 是針停的位置（1～5 的實數）。"""
    stops = "".join(f'<stop offset="{i / 4:.2f}" stop-color="{bd_shade(q, dark)}"/>' for i, q in enumerate(p))
    s = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{BD_X0}" y1="0" x2="{BD_X1}" y2="0">'
         f'{stops}</linearGradient></defs>'
         f'<rect class="bg" x="0" y="{y}" width="{WD}" height="{h}" fill="url(#{gid})"/>')
    if ticks:
        col = CREAM if dark else DEEP
        for i in range(5):
            x = bd_x(i + 1)
            s += f'<line class="bg" x1="{x:.1f}" y1="{y + h}" x2="{x:.1f}" y2="{y + h + 22}" stroke="{col}" stroke-width="3"/>'
            s += (f'<text class="bg" x="{x:.1f}" y="{y + h + 58}" text-anchor="middle" font-family="DSO" '
                  f'font-size="28" fill="{col}">{i + 1}</text>')
    x = bd_x(needle_v)
    s += f'<rect class="bg" x="{x - nw / 2:.1f}" y="{y - over}" width="{nw}" height="{h + 2 * over}" fill="{GOLD}"/>'
    return s


def bd_cover(mi):
    """封面：中段一條高 230 的帶子（y 600～830），刻度與數字在下，金針在這一則分佈的期望值。"""
    p = BD_DISTS[mi % len(BD_DISTS)]
    return bd_band(600, 230, p, bd_ev(p), "bdc")


def bd_strip(idx, n, mi, dark=False):
    """內頁頂端貼齊畫布的一條細帶（高 18），針的位置＝這一則讀到第幾張。"""
    p = BD_DISTS[mi % len(BD_DISTS)]
    v = 1 + 4 * (idx - 1) / max(n - 1, 1)
    return bd_band(0, 18, p, v, "bds", ticks=False, dark=dark, nw=6, over=0) + \
        (f'<rect class="bg" x="{bd_x(v) - 3:.1f}" y="18" width="6" height="16" fill="{GOLD}"/>')


def bd_deco(idx, n, mi, y=930, h=150):
    """文字張與沒有名詞表的脈絡張：下半一條中等高度的帶子（沒有數字），針隨張數往右移。"""
    p = BD_DISTS[mi % len(BD_DISTS)]
    v = 1 + 4 * (idx - 1) / max(n - 1, 1)
    return bd_band(y, h, p, v, "bdd", ticks=False, over=28)


def bd_takeaway(mi):
    """帶走張（深色底）：下段一條濃淡反過來的帶子（越重越亮），金針在期望值。"""
    p = BD_DISTS[mi % len(BD_DISTS)]
    return bd_band(1010, 120, p, bd_ev(p), "bdt", ticks=False, dark=True, over=30)


def series_journey(members, cur, jy):
    """整個系列的路線：走過的是實心點，這一則是金色，後續是空心點；每個點下面一行「第 N 則」。回傳 (svg, html)。"""
    svg, out = "", ""
    n_ = len(members)
    xs_ = [160 + k * (700 / max(n_ - 1, 1)) for k in range(n_)]
    svg += f'<line class="bg" x1="{xs_[0]}" y1="{jy}" x2="{xs_[cur]}" y2="{jy}" stroke="{GOLD}" stroke-width="6"/>'
    svg += f'<line class="bg" x1="{xs_[cur]}" y1="{jy}" x2="{xs_[-1]}" y2="{jy}" stroke="{TEAL}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
    for k_, x_ in enumerate(xs_):
        if k_ < cur:
            svg += f'<circle class="bg" cx="{x_:.1f}" cy="{jy}" r="16" fill="{TEAL}"/>'
        elif k_ == cur:
            svg += f'<circle class="bg" cx="{x_:.1f}" cy="{jy}" r="40" fill="{GOLD}" fill-opacity=".30"/><circle class="bg" cx="{x_:.1f}" cy="{jy}" r="22" fill="{GOLD}"/>'
        else:
            svg += f'<circle class="bg" cx="{x_:.1f}" cy="{jy}" r="14" fill="{CREAM}" stroke="{TEAL}" stroke-width="5"/>'
        if n_ >= 5:      # 5 則以上點距太窄（6 則只有 140px），「（這一則）」改放第二行，標籤框寬跟著點距（2026-11-19 RAGU 6 則）
            w_ = 700 / (n_ - 1) - 10
            out += f'<div class="t abs ilab{" cur2" if k_ == cur else ""}" style="left:{x_ - w_ / 2:.1f}px;top:{jy + 50}px;width:{w_:.0f}px;text-align:center">{esc(f"第 {k_ + 1} 則")}</div>'
            if k_ == cur:
                out += f'<div class="t abs ilab cur2" style="left:{x_ - w_ / 2:.1f}px;top:{jy + 89}px;width:{w_:.0f}px;text-align:center">這一則</div>'
            continue
        lab_ = f"第 {k_ + 1} 則" + ("" if k_ != cur else "（這一則）")
        out += f'<div class="t abs ilab{" cur2" if k_ == cur else ""}" style="left:{x_ - 150:.1f}px;top:{jy + 50}px;width:300px;text-align:center">{esc(lab_)}</div>'
    return svg, out


def series_rows(members, cur, y0, labels=False, upto=None):
    """系列地圖與回顧頁的列：一則一列，標題（第一層）加一段細節（第二層，series.md 的 summary）。
    labels=True 時標題上方多一行「第 N 則・…」（回顧頁用）；目前這則是深色塊加金色圓點。回傳 (svg, html, 下緣 y)。"""
    svg, out, y = "", "", y0
    for i, m in enumerate(members[:upto]):
        isc = i == cur
        sl_ = est_lines(m["summary"], 836 / 28 + 0.6)
        tl_ = est_lines(m["planned_title"], 836 / 34 - 0.6)       # 標題太長一行放不下時折行（hook 當標題，約 25 字以上）；一行的照舊
        t_extra = (tl_ - 1) * 48
        lab_h = 39 if labels else 0
        h = lab_h + 48 + t_extra + sl_ * 39 + 24
        top = y - 10
        if isc:
            svg += f'<rect class="bg" x="72" y="{top}" width="936" height="{h}" rx="6" fill="{DEEP}"/>'
            svg += f'<circle class="g mark" data-e="1" cx="100" cy="{y + lab_h + 24}" r="12" fill="{GOLD}"/>'
        else:
            svg += f'<circle class="g mark" cx="100" cy="{y + lab_h + 24}" r="8" fill="{TEAL}"/>'
        cc = " cur" if isc else ""
        if labels:
            lab = f"第 {i + 1} 則・這一則" if isc else f"第 {i + 1} 則・前面介紹過"
            out += f'<div class="t abs ilab{cc}" style="left:132px;top:{y}px">{esc(lab)}</div>'
        wrap_ = ";width:836px;white-space:normal;word-break:keep-all" if tl_ > 1 else ""
        out += f'<div class="t abs item{cc}" style="left:132px;top:{y + lab_h}px{wrap_}">{esc(m["planned_title"])}</div>'
        out += f'<div class="t abs isum{cc}" style="left:132px;top:{y + lab_h + 48 + t_extra}px">{esc(bind_nums(m["summary"]))}</div>'
        y += h + 14
    return svg, out, y - 14

# ---------------------------------------------------------------- 各版型
def build(spec: dict, series: dict, tag: str) -> dict:
    """回傳 {layout, html_body, ...}。HTML 片段以模板檔填入。"""
    lay = spec["layout"]
    tdir = series["_tdir"]
    tpl = (tdir / f"{lay}.html").read_text(encoding="utf-8")
    sc = SERIES_COLORS.get(series.get("color"), MID)
    contour = series.get("style") == "contour"
    cards = series.get("style") == "cards"
    horizon = series.get("style") == "horizon"
    seesaw = series.get("style") == "seesaw"
    spot = series.get("style") == "spotlight"
    win = series.get("style") == "window"
    hg = series.get("style") == "hourglass"
    bd = series.get("style") == "band"
    jc = series.get("style") == "junction"
    ec = series.get("style") == "echo"
    ch = series.get("style") == "chips"
    cl = series.get("style") == "ceiling"
    idx, n_sl = spec.get("_idx", 1), spec.get("_n", 1)          # 第幾張／共幾張（render_all 填入）
    mi, mn = spec.get("_mi", 0), spec.get("_mn", 1)            # 這則是系列的第幾則／共幾則
    kw = {"SERIES_TAG": esc(tag), "TITLE": title_html(spec.get("title", "")), "BODY": esc(bind_nums(spec.get("body", ""))), "FAM": "", "BODY_STYLE": "", "FOOT_CLS": ""}
    split = cards and (lay in ("cover", "text", "takeaway") or (lay == "context" and not spec.get("rows")))   # 直切版面（文字版型）
    if cards:
        kw["FAM"] = "split" if split else "rail"
    if horizon:
        kw["FAM"] = "horizon"
    if seesaw:
        kw["FAM"] = "seesaw"

    if lay in ("text", "table", "chart_bars", "chart_sounding", "diagram"):   # 小標籤（例如「我的判斷」）：右上角
        kw["LABEL"] = f'<div class="t abs chip">{esc(spec["label"])}</div>' if spec.get("label") else ""
    if lay == "cover":     # 封面圖註（例如論文網址）：模板要有 {{NOTE_BLOCK}}，有 note 卻沒有就報錯，不默默丟掉
        if spec.get("note") and "{{NOTE_BLOCK}}" not in tpl:
            raise ValueError(f"封面模板沒有 NOTE_BLOCK，放不下 note：{tdir / 'cover.html'}")
        kw["NOTE_BLOCK"] = f'<div class="t abs note" style="left:80px;top:1196px">{esc(spec["note"])}</div>' if spec.get("note") else ""
        if (spec.get("branches") or spec.get("fork")) and not jc:      # 軌道標籤只有分岔軌道風格畫得出來；其他風格不默默丟掉
            raise ValueError("封面的 branches／fork 只有分岔軌道風格（style: junction）支援")
        if spec.get("fork") and not spec.get("branches"):
            raise ValueError("封面的 fork（岔口標籤）要和 branches 一起用")
    if lay == "cover" and contour:
        k = 4 + round(3 * mi / max(mn - 1, 1))                  # 越後面的一則，金點越靠近谷底
        kw["SVG"] = svg_wrap(contours(800, 1010, COVER_RADII, sc, .38) + step_path(COVER_PATH[:k], sc, rejected=[(610, 1090)]))
        kw["SUB_TOP"] = 560
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and cards:     # 米色底；左邊文字欄，右邊直欄（文件在上、四張投影片由上疊到下）；金框每一則換一張
        kw["SVG"] = svg_wrap(stagger(mi % 4, doc=True))
        kw["SUB_TOP"] = 560
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and horizon:   # 上半深海、下半米色，地平線上升起半個金色太陽；副標固定在地平線下面
        kw["SVG"] = svg_wrap(h_cover())
        kw["SUB_TOP"] = H_LINE + 70
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and spot:      # 深色底，上半一片暗處的點線與一道探照燈，標題與副標在下半（位置固定）
        kw["SVG"] = svg_wrap(sp_field((90, 180, 990, 730), 38, 7, mi, 270))
        kw["SUB_TOP"] = 1090
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and win:       # 米色底，標題與副標在上、下半一個歪三度的視窗從右下角探出（視窗位置固定）
        kw["SVG"] = svg_wrap(wn_cover(mi))
        kw["SUB_TOP"] = 560
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and hg:        # 米色底，上段四種來源收斂成一條窄帶、下段重新展開；標題與副標在下段
        kw["SVG"] = svg_wrap(hg_cover(mi))
        kw["TITLE_TOP"] = 756
        kw["SUB_TOP"] = 756 + est_lines(re.sub(r"\[\[|\]\]", "", spec.get("title", "")), 920 / 76 - 0.4) * 95 + 26
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and bd:        # 米色底，標題貼在帶子上方（依行數往上長）、中段一條全寬濃淡帶（y 600～830）、副標固定在帶子下方
        kw["SVG"] = svg_wrap(bd_cover(mi))
        kw["TITLE_TOP"] = 530 - sum(est_lines(seg, 920 / 76 - 0.4) for seg in re.sub(r"\[\[|\]\]", "", spec.get("title", "")).split("\n")) * 95   # 標題底緣貼著帶子上方（針頂 y=564）
        kw["SUB_TOP"] = 920
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and jc:        # 米色底，標題在上、副標接著標題，下半一個大岔口（選用 branches：軌道右端的標籤）
        svg_, kw["BRANCHES"] = jc_cover(mi, spec.get("branches"), spec.get("hot"), spec.get("fork"))
        kw["SVG"] = svg_wrap(svg_)
        kw["TITLE_TOP"] = 150
        kw["SUB_TOP"] = 560
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and ec:        # 米色底，上下兩條字塊帶夾住標題（y=300 起）與副標（接著標題）
        kw["SVG"] = svg_wrap(ec_cover(mi))
        tl_ = sum(est_lines(seg, 920 / 76 - 0.4) for seg in re.sub(r"\[\[|\]\]", "", spec.get("title", "")).split("\n")) * 95
        sl_ = sum(est_lines(seg, 920 / 40 - 0.4) for seg in spec.get("body", "").split("\n")) * 64
        top_ = max(300, int(252 + (1080 - 252 - (tl_ + 40 + sl_)) / 2))      # 標題＋副標整塊在兩條帶子之間置中
        if top_ + tl_ + 40 + sl_ > 1056:      # 下帶是背景圖形（程式 B 的重疊檢查量不到），這裡先擋：副標不能壓到 y=1080 的下帶
            raise ValueError(f"封面放不下：標題＋副標到 y={top_ + tl_ + 40 + sl_:.0f}，會壓到下方字塊帶（上限 1056）；縮短主標或副標")
        kw["TITLE_TOP"] = top_
        kw["SUB_TOP"] = top_ + tl_ + 40
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and ch:        # 米色底，標題在上、副標接著標題，下半三疊籌碼（最高那疊頂端金色）
        svg_, stack_top = ch_cover(mi)
        kw["SVG"] = svg_wrap(svg_)
        tl_ = sum(est_lines(seg, 920 / 76 - 0.4) for seg in re.sub(r"\[\[|\]\]", "", spec.get("title", "")).split("\n")) * 95
        sl_ = sum(est_lines(seg, 920 / 40 - 0.4) for seg in spec.get("body", "").split("\n")) * 64
        kw["TITLE_TOP"] = 170
        kw["SUB_TOP"] = 170 + tl_ + 36
        if 170 + tl_ + 36 + sl_ > stack_top - 30:      # 籌碼是背景圖形（程式 B 的重疊檢查量不到），這裡先擋
            raise ValueError(f"封面放不下：標題＋副標到 y={170 + tl_ + 36 + sl_:.0f}，會壓到下方籌碼（上限 {stack_top - 30:.0f}）；縮短主標或副標")
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and cl:        # 米色底，標題在上、副標接著標題；下方一道天花板、知識圖擠在它下面（2026-11-23 改）
        tl_ = sum(est_lines(seg, 920 / 76 - 0.4) for seg in re.sub(r"\[\[|\]\]", "", spec.get("title", "")).split("\n")) * 95
        sl_ = sum(est_lines(seg, 920 / 40 - 0.4) for seg in spec.get("body", "").split("\n")) * 64
        top_ = CL_COVER_TITLE_TOP
        kw["TITLE_TOP"] = top_
        kw["SUB_TOP"] = top_ + tl_ + 36
        text_bot = top_ + tl_ + 36 + sl_
        if text_bot > 820:      # 天花板下面至少要留 ~300px 給圖
            raise ValueError(f"封面放不下：標題＋副標到 y={text_bot:.0f}，下方的圖會被擠扁（上限 820）；縮短主標或副標")
        svg_, _, _ = cl_cover(mi, text_bot)
        kw["SVG"] = svg_wrap(svg_)
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover" and seesaw:    # 米色底，標題在上，下半一座蹺蹺板；副標固定在 y=400
        kw["SVG"] = svg_wrap(ss_cover())
        kw["SUB_TOP"] = 400
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")
    elif lay == "cover":
        kw["SVG"] = svg_wrap(waves(1000, sc))
        kw["SUB_TOP"] = 560
        kw["BODY"] = kw["BODY"].replace("\n", "<br>")      # 副標可以用換行分成幾條
    elif lay == "context":
        if spec.get("rows"):      # 脈絡張也可以在補充下面放對照表（名詞表）
            y0_ = max(470, body_end(spec.get("body", ""), 40, 1.6) + 44)
            shift = 0
            if cards:     # 一式四份：補充加名詞表整塊，在標題下方到頁尾之間垂直置中（2026-10-14 人的回饋）
                _, _, yend = table_block(spec["rows"], y0_, spec.get("key_w", 300))
                shift = int(max(-52, min(200, 250 + (985 - (yend - 352)) / 2 - 352)))
                kw["BODY_STYLE"] = f"top:{352 + shift}px"
            parts, cells, _ = table_block(spec["rows"], y0_ + shift, spec.get("key_w", 300))
            kw["SVG"], kw["CELLS"] = svg_wrap(parts), cells
        else:
            kw["SVG"], kw["CELLS"] = (svg_wrap(stagger((idx - 1) % 4)) if cards else (svg_wrap(h_band(idx, n_sl)) if horizon else (svg_wrap(ss_mid(idx, n_sl)) if seesaw else (svg_wrap(sp_field((90, 760, 990, 1190), 26, 11, idx, 190, thr=200, dark=False)) if spot else (svg_wrap(wn_deco(idx)) if win else (svg_wrap(hg_deco(idx, n_sl)) if hg else (svg_wrap(bd_deco(idx, n_sl, mi)) if bd else (svg_wrap(jc_deco(idx, n_sl)) if jc else (svg_wrap(ec_deco(idx, n_sl)) if ec else (svg_wrap(ch_deco(idx, n_sl)) if ch else (svg_wrap(cl_deco(idx, n_sl)) if cl else ""))))))))))), ""
            if horizon:
                kw["FOOT_CLS"] = "light"
    elif lay == "text" and contour:
        k = 3 + round(3 * idx / max(n_sl, 1))                   # 同一則裡越後面的一張，路徑走得越遠
        # 最外圈的頂端要低於補充文字（最多 5 行，約到 y=690）：半徑上限 295 → 頂端約 y=795
        kw["SVG"] = svg_wrap(contours(620, 1120, [45, 100, 160, 225, 295], MID, .45, seed0=idx * .5)
                             + step_path([(x - 150, y + 110) for (x, y) in COVER_PATH[:k]], TEAL))
    elif lay == "text" and cards:      # 下方一排四張小投影片；金框每一張換到下一張
        kw["SVG"] = svg_wrap(stagger((idx - 1) % 4))
    elif lay == "text" and horizon:    # 底部一條地平線，半個淡太陽隨張數由左往右
        kw["SVG"] = svg_wrap(h_band(idx, n_sl))
        kw["FOOT_CLS"] = "light"
    elif lay == "text" and spot:       # 下半一片暗處的點線，探照燈的落點隨張數換
        kw["SVG"] = svg_wrap(sp_field((90, 760, 990, 1190), 26, 11, idx, 190, thr=200, dark=False))
    elif lay == "text" and win:        # 下半一個端正的視窗，游標停的行隨張數往下走
        kw["SVG"] = svg_wrap(wn_deco(idx))
    elif lay == "text" and hg:         # 下半一束線收束到一個窄口再展開，窄口的位置隨張數往右移
        kw["SVG"] = svg_wrap(hg_deco(idx, n_sl))
    elif lay == "text" and bd:         # 下半一條中等高度的濃淡帶，針隨張數往右移
        kw["SVG"] = svg_wrap(bd_deco(idx, n_sl, mi))
    elif lay == "text" and jc:
        kw["SVG"] = svg_wrap(jc_deco(idx, n_sl))
    elif lay == "text" and ec:         # 下半兩排字塊，第二排金色那格拉線回到第一排每一格
        kw["SVG"] = svg_wrap(ec_deco(idx, n_sl))
    elif lay == "text" and ch:         # 下半一排五疊籌碼，最高那疊頂端金色、隨張數往右移
        kw["SVG"] = svg_wrap(ch_deco(idx, n_sl))
    elif lay == "text" and cl:         # 下半一道天花板與一張圖，頂到天花板的金點隨張數往右移
        kw["SVG"] = svg_wrap(cl_deco(idx, n_sl))
    elif lay == "text" and seesaw:     # 中段一座蹺蹺板，傾斜角隨張數轉向
        kw["SVG"] = svg_wrap(ss_mid(idx, n_sl))
    elif lay == "text":
        kw["SVG"] = svg_wrap(
            waves(760, sc)
            + f'<g><line class="g deco" x1="540" y1="832" x2="540" y2="1040" stroke="{CREAM}" stroke-width="4"/>'
              f'<circle class="bg" cx="540" cy="1040" r="95" fill="url(#glow)"/>'
              f'<polygon class="g deco" data-e="1" points="540,1028 548,1040 540,1052 532,1040" fill="{GOLD}"/></g>')
    elif lay == "table":
        parts, cells, _ = table_block(spec["rows"], max(500, body_end(spec.get("body", "")) + 44), spec.get("key_w", 300))
        kw["SVG"] = svg_wrap(parts)
        kw["CELLS"] = cells
        kw["NOTE_BLOCK"] = (f'<div class="t abs note" style="left:80px;top:1196px">{esc(spec["note"])}</div>' if spec.get("note") else "")
    elif lay == "diagram":
        y0 = max(480, body_end(spec.get("body", "")) + 36)
        svg, labels, bottom = D.build(spec, y0, D.Ctx(est_lines, bind_nums, esc))
        kw["SVG"], kw["LABELS"] = svg_wrap(svg), labels
        kw["NOTE_BLOCK"] = (f'<div class="t abs note" style="left:80px;top:1196px">{esc(spec["note"])}</div>' if spec.get("note") else "")
    elif lay == "chart_bars" and any("value2" in b for b in spec["bars"]):
        # 成對橫條圖：每組（例如每個任務）兩條橫條，同一個 0 起點、同一個比例尺，用來看兩個量一起怎麼變
        # （2026-10-10：「轉出比例」與「費用」要放在一起看，單一橫條圖看不出它們同步變動）。
        bars = spec["bars"]
        x0, maxlen = 430, 400
        s = maxlen / spec.get("axis_max", max(max(b["value"], b["value2"]) for b in bars))
        l1, l2 = spec["legend"]
        y0 = max(500, body_end(spec.get("body", "")) + 44)
        x2 = 120 + len(l1) * 28 + 60
        svg = (f'<rect class="g deco" x="80" y="{y0 + 9}" width="28" height="28" fill="{MID}"/>'
               f'<rect class="g deco" x="{x2}" y="{y0 + 9}" width="28" height="28" fill="{DEEP}"/>')
        labels = (f'<div class="t abs legend" style="left:120px;top:{y0}px">{esc(l1)}</div>'
                  f'<div class="t abs legend" style="left:{x2 + 40}px;top:{y0}px">{esc(l2)}</div>')
        dec = any(isinstance(b[k_], float) and b[k_] != int(b[k_]) for b in bars for k_ in ("value", "value2"))    # 有小數的圖：全部數字都顯示一位小數（80.0，不是 80）
        nd2 = max([1] + [len(f"{b[k_]:g}".split(".")[1]) for b in bars for k_ in ("value", "value2") if "." in f"{b[k_]:g}"])
        gy = y0 + 62
        few = len(bars) <= 2                    # 只有 1～2 組時（2026-10-26）：條放粗、組距拉開，圖面用滿
        bh_, bgap = (66, 86) if few else (44, 60)
        step = max(140.0, min(340.0 if few else 190.0, (1150 - gy) / len(bars)))
        top, last_bottom = gy - 14, gy
        for b in bars:
            subs = b.get("subs", [])           # 名稱下面的小字（例如這個任務的準確度）；有小字時名稱上移
            ny = gy + (2 if subs else 22)
            labels += f'<div class="t abs name" style="left:80px;top:{ny}px">{esc(b["name"])}</div>'
            for k_, sline in enumerate(subs):
                labels += f'<div class="t abs sub" style="left:80px;top:{ny + 51 + k_ * 42}px">{esc(bind_nums(sline))}</div>'
            for j, (v, col) in enumerate(((b["value"], MID), (b["value2"], DEEP))):
                by = gy + j * bgap
                ln = v * s
                svg += (f'<rect class="g bar" data-v="{v}" data-e="0" x="{x0}" y="{by}" width="{ln:.2f}" height="{bh_}" fill="{col}"/>')
                # 2026-11-19 修：原本的條件運算式在整數圖只輸出數字、少了開頭的 <div>（數字跑到左上角）；小數照卡上的位數印，不四捨五入成一位
                labels += (f'<div class="t abs num2" style="left:{x0 + ln + 18:.1f}px;top:{by + (bh_ - 44) / 2 - 2:.1f}px;color:{DEEP}">'
                           f'{(f"{v:.{nd2}f}" if dec else f"{v:g}")}{esc(spec.get("unit", ""))}</div>')
                last_bottom = by + bh_
            gy += step
        svg += f'<line class="g axis" x1="{x0}" y1="{top}" x2="{x0}" y2="{last_bottom + 10}" stroke="{DEEP}" stroke-width="3"/>'
        kw["SVG"] = svg_wrap(svg)
        kw["LABELS"] = labels
        kw["NOTE"] = esc(spec.get("note", ""))
    elif lay == "chart_bars":
        bars = spec["bars"]
        x0, maxlen = 72, 640
        s = maxlen / max(b["value"] for b in bars)
        dec1 = any(isinstance(b["value"], float) and b["value"] != int(b["value"]) for b in bars)    # 有小數的圖：全部數字都顯示一位小數（80.0，不是 80）
        nd = max([1] + [len(f"{b['value']:g}".split(".")[1]) for b in bars if "." in f"{b['value']:g}"])   # 2026-11-05：卡上是兩位小數（65.83%、0.75）就照印兩位，不四捨五入成一位
        y = max(500, body_end(spec.get("body", "")) + 44)   # 補充排成多行時，圖往下讓出空間
        inline = bool(spec.get("subs_inline"))              # 副標籤接在名稱後面同一行（省 42px，長條才排得下）
        labels, svg = "", ""
        top = y - 20
        # 條數少、空間有剩時，拉開長條的間距，把圖面用滿（只對 subs_inline 的圖；舊圖維持原間距）
        step = max(162.0, min(240.0, (1150 - y) / len(bars))) if inline else None
        last_bottom = y
        for b in bars:
            subs = b.get("subs", [])
            if inline:
                si = "　".join(subs)
                labels += (f'<div class="t abs name" style="left:80px;top:{y}px">{esc(b["name"])}'
                           + (f'<span class="subi">　{esc(si)}</span>' if si else "") + '</div>')
                ty = y + 54
            else:
                labels += f'<div class="t abs name" style="left:80px;top:{y}px">{esc(b["name"])}</div>'
                ty = y + 54
                for sline in subs:
                    labels += f'<div class="t abs sub" style="left:80px;top:{ty}px">{esc(sline)}</div>'
                    ty += 42
            by = ty + 14
            ln = b["value"] * s
            col = GOLD if b.get("emphasize") else TEAL
            svg += (f'<rect class="g bar" data-v="{b["value"]}" data-e="{int(bool(b.get("emphasize")))}" x="{x0}" y="{by}" '
                    f'width="{ln:.2f}" height="44" fill="{col}"/>')
            labels += (f'<div class="t abs num" style="left:{x0 + ln + 22:.1f}px;top:{by - 11}px;color:{DEEP}">'
                       f'{b["value"]:.{nd}f}{esc(spec.get("unit", ""))}</div>' if dec1 else
                       f'<div class="t abs num" style="left:{x0 + ln + 22:.1f}px;top:{by - 11}px;color:{DEEP}">'
                       f'{b["value"]:g}{esc(spec.get("unit", ""))}</div>')
            last_bottom = by + 44
            y = (y + step) if inline else (by + 44 + 50)
        svg += f'<line class="g axis" x1="{x0}" y1="{top}" x2="{x0}" y2="{last_bottom + 10}" stroke="{DEEP}" stroke-width="3"/>'
        kw["SVG"] = svg_wrap(svg)
        kw["LABELS"] = labels
        kw["NOTE"] = esc(spec.get("note", ""))
    elif lay == "chart_sounding":
        bars = spec["bars"]
        maxv = max(b["value"] for b in bars)
        S = math.floor(424 / maxv * 100) / 100
        unit_ticks = next(u for u in [1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000] if S * u >= 40)
        xs = [110, 425, 740][: len(bars)]
        svg = waves(470, sc) + (f'<line class="g zero" x1="56" y1="{ZERO_Y}" x2="1024" y2="{ZERO_Y}" '
                               f'stroke="{CREAM}" stroke-width="2" opacity=".85"/>')
        k = 1
        while ZERO_Y + k * unit_ticks * S <= 1170:
            y = ZERO_Y + k * unit_ticks * S
            L = 44 if k % 4 == 0 else 26
            for x1, x2 in ((0, L), (WD - L, WD)):
                svg += (f'<line class="g tick" data-k="{k}" x1="{x1}" y1="{y:.2f}" x2="{x2}" y2="{y:.2f}" '
                        f'stroke="{LIGHT}" stroke-width="3"/>')
            k += 1
        labels = ""
        for x, b in zip(xs, bars):
            y_end = ZERO_Y + b["value"] * S
            emph = bool(b.get("emphasize"))
            col = GOLD if emph else CREAM
            if emph:
                svg += f'<circle class="bg" cx="{x}" cy="{y_end:.1f}" r="95" fill="url(#glow)"/>'
            svg += (f'<g data-e="{int(emph)}"><line class="g rope" data-v="{b["value"]}" x1="{x}" y1="{ZERO_Y}" '
                    f'x2="{x}" y2="{y_end:.2f}" stroke="{col}" stroke-width="4"/>'
                    f'<polygon class="g bob" data-v="{b["value"]}" points="{x},{y_end - 12:.2f} {x + 8},{y_end:.2f} '
                    f'{x},{y_end + 12:.2f} {x - 8},{y_end:.2f}" fill="{col}"/></g>')
            subs = "".join(f'<div class="t sub">{esc(s)}</div>' for s in b.get("subs", []))
            labels += (f'<div class="abs" style="left:{x}px;top:566px;color:{CREAM}"><div class="t name">{esc(b["name"])}</div>{subs}</div>')
            labels += (f'<div class="t abs num" style="left:{x + 28}px;top:{max(y_end - 33, ZERO_Y + 24):.1f}px">'
                       f'{b["value"]:g} {esc(spec.get("unit", ""))}</div>')
        kw["SVG"] = svg_wrap(svg)
        kw["LABELS"] = labels
        kw["LEGEND"] = f'刻度每格 {unit_ticks:g} {esc(spec.get("unit", ""))}'
        kw["NOTE"] = esc(spec.get("note", ""))
        spec["_S"], spec["_unit_ticks"] = S, unit_ticks
    elif lay == "takeaway" and horizon:
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:240px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{240 + est_lines(q, 920 / 56 - 0.4) * 73 + 36}px" if q else "top:300px"
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:190px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(h_takeaway())
    elif lay == "takeaway" and spot:
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px" if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(sp_field((90, 900, 990, 1230), 24, 5, mi, 170, thr=200))
    elif lay == "takeaway" and win:
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px" if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(wn_takeaway())
    elif lay == "takeaway" and hg:
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px" if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(hg_takeaway())
    elif lay == "takeaway" and (bd or jc or ec or ch or cl):
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px" if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(jc_takeaway(mi) if jc else (ec_takeaway(mi) if ec else (ch_takeaway(mi) if ch else (cl_takeaway(mi) if cl else bd_takeaway(mi)))))
    elif lay == "takeaway" and seesaw:
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:240px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{240 + est_lines(q, 920 / 56 - 0.4) * 73 + 36}px" if q else "top:300px"
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:190px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = svg_wrap(ss_takeaway())
    elif lay == "takeaway" and (contour or cards):
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")
        q = spec.get("question")
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = (f"top:{320 + est_lines(q, 520 / 56 - 0.4) * 73 + 36}px" if cards else f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px") if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        kw["SVG"] = (svg_wrap(contours(800, 1200, [60, 130, 205, 285, 370, 460], LIGHT, .30) + step_path(COVER_PATH, LIGHT)) if contour
                     else svg_wrap(stagger(mi % 4, dark=True)))
    elif lay == "takeaway":
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")      # 兩關這類並列的結論，可以用換行分成幾條
        q = spec.get("question")        # 先問一個問題，再給答案（讀者才知道這句話在回答什麼）
        kw["QUESTION"] = f'<div class="t abs take-q" style="top:320px">{esc(q)}</div>' if q else ""
        kw["TAKE_STYLE"] = f"top:{320 + math.ceil(len(q) / 15.0) * 73 + 36}px" if q else ""
        lab = spec.get("label")
        kw["LABEL"] = f'<div class="t abs take-label" style="top:370px">{esc(lab)}</div>' if lab else ""
        lines = "".join(
            f'<polyline class="bg" fill="none" stroke="{LIGHT}" stroke-opacity=".28" stroke-width="3" points="' +
            " ".join(f"{x},{y + 7 * math.sin(2 * math.pi * x / wl + ph):.1f}" for x in range(0, WD + 1, 10)) + '"/>'
            for y, wl, ph in ((1090, 520, 0.0), (1130, 470, 1.4), (1170, 560, 2.6)))
        kw["SVG"] = svg_wrap(lines)
    elif lay == "series_map" and series.get("standalone"):    # 獨立貼文的「延伸閱讀」：列出已發布的相關貼文（spec 的 items 是觀念 id）
        y, svg, out = 330, "", ""
        for cid in spec["items"]:
            svg += f'<rect class="bg" x="72" y="{y - 10}" width="936" height="84" rx="6" fill="{DEEP}"/>'
            svg += f'<circle class="g mark" cx="100" cy="{y + 32}" r="9" fill="{LIGHT}"/>'
            out += f'<div class="t abs item cur" style="left:132px;top:{y + 8}px">{esc(planned_title_of(cid))}</div>'
            y += 112
        if horizon:
            svg += h_band(idx, n_sl, y=1020)
        kw["SVG"] = svg_wrap(svg)
        kw["ITEMS"], kw["NAV"], kw["FOOT_CLS"] = out, esc(spec.get("nav", "")), "light" if horizon else ""
    elif lay == "recap":      # 第 2 頁：前面介紹過什麼、這一則要講什麼（內容由系列檔填，不是主張）
        cur = [m["concept"] for m in series["members"]].index(spec["current"])
        svg, out, yend = series_rows(series["members"], cur, 330, labels=True, upto=cur + 1)
        if yend > 1170:      # 列多（系列第 6 則以後）放不下時，拿掉每列上方的「第 N 則」小標籤再排一次
            svg, out, yend = series_rows(series["members"], cur, 330, labels=False, upto=cur + 1)
        if yend > 1170:
            raise ValueError(f"回顧頁放不下：列到 y={yend}，上限 1170；縮短 summary 或減少列數")
        if yend + 130 <= 1190:       # 列多（第 4 則）時下面放不下路線，就不放；最後一頁的系列地圖有
            jsvg, jout = series_journey(series["members"], cur, max(yend + 130, 900))
            svg, out = svg + jsvg, out + jout
        kw["SVG"], kw["ITEMS"] = svg_wrap(svg), out
    elif lay == "series_map" and all(m.get("summary") for m in series["members"]):     # 標題加細節
        cur = [m["concept"] for m in series["members"]].index(spec["current"])
        svg, out, yend = series_rows(series["members"], cur, 330)
        if yend > 1150:
            raise ValueError(f"系列地圖放不下：列到 y={yend}，上限 1150；縮短 summary")
        if yend < 960:      # 下半部有空間：放整個系列的路線
            jsvg, jout = series_journey(series["members"], cur, max(yend + 110, 1000))
            svg, out = svg + jsvg, out + jout
        kw["SVG"], kw["ITEMS"], kw["NAV"] = svg_wrap(svg), out, esc(spec.get("nav", ""))
    elif lay == "series_map":
        items = [m["planned_title"] for m in series["members"]]
        cur = [m["concept"] for m in series["members"]].index(spec["current"])
        y, svg, out = 330, "", ""
        for i, t in enumerate(items):
            if (contour or cards or spot or win or hg or bd or ec or ch or cl) and i == cur:
                svg += f'<rect class="bg" x="72" y="{y - 10}" width="936" height="84" rx="6" fill="{DEEP}"/>'
                svg += f'<circle class="g mark" data-e="1" cx="100" cy="{y + 32}" r="12" fill="{GOLD}"/>'
                out += f'<div class="t abs item cur" style="left:132px;top:{y + 8}px">{esc(t)}</div>'
            elif contour or cards or spot or win or hg or bd or ec or ch or cl:
                svg += f'<circle class="g mark" cx="100" cy="{y + 32}" r="8" fill="{TEAL}"/>'
                out += f'<div class="t abs item" style="left:132px;top:{y + 8}px">{esc(t)}</div>'
            elif i == cur:
                svg += f'<rect class="bg" x="72" y="{y - 10}" width="936" height="84" rx="6" fill="{DEEP}"/>'
                svg += f'<polygon class="g mark" data-e="1" points="100,{y + 20} 112,{y + 32} 100,{y + 44} 88,{y + 32}" fill="{GOLD}"/>'
                out += f'<div class="t abs item cur" style="left:132px;top:{y + 8}px">{esc(t)}</div>'
            else:
                svg += f'<polygon class="g mark" points="100,{y + 24} 108,{y + 32} 100,{y + 40} 92,{y + 32}" fill="{TEAL}"/>'
                out += f'<div class="t abs item" style="left:132px;top:{y + 8}px">{esc(t)}</div>'
            y += 112
        if contour:      # 下半部：粗一點的等深線，一條朝圓心收斂的路徑；每一則是路徑上的一個節點（目前這則金色），最後一則落在最內圈裡
            cx, cy = 790, 935
            svg += contours(cx, cy, [55, 115, 180, 250, 320], MID, .55, sw=4)
            S_, T_ = (150.0, 1060.0), (float(cx), float(cy))
            nx_, ny_ = (T_[1] - S_[1]), -(T_[0] - S_[0])
            nl_ = math.hypot(nx_, ny_); nx_, ny_ = nx_ / nl_, ny_ / nl_
            N_ = 12
            pts_ = []
            for i_ in range(N_ + 1):
                t_ = i_ / N_
                off_ = (1 if i_ % 2 else -1) * 70 * (1 - t_) ** 1.5 * (1 if i_ else 0)
                pts_.append((S_[0] + (T_[0] - S_[0]) * t_ + nx_ * off_, S_[1] + (T_[1] - S_[1]) * t_ + ny_ * off_))
            svg += f'<polyline class="bg" points="{" ".join(f"{x_:.1f},{y_:.1f}" for x_, y_ in pts_)}" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
            marks_ = {round((k_ + 1) / mn * N_) for k_ in range(mn)}
            for i_, (x_, y_) in enumerate(pts_):
                if i_ not in marks_:
                    svg += f'<circle class="bg" cx="{x_:.1f}" cy="{y_:.1f}" r="7" fill="{TEAL}"/>'
            for k_ in range(mn):
                x_, y_ = pts_[round((k_ + 1) / mn * N_)]
                if k_ == mi:
                    svg += (f'<circle class="bg" cx="{x_:.1f}" cy="{y_:.1f}" r="52" fill="{GOLD}" fill-opacity=".30"/>'
                            f'<circle class="bg" cx="{x_:.1f}" cy="{y_:.1f}" r="22" fill="{GOLD}"/>')
                else:
                    svg += f'<circle class="bg" cx="{x_:.1f}" cy="{y_:.1f}" r="16" fill="{CREAM}" stroke="{TEAL}" stroke-width="6"/>'
        if spot:     # 下半部：一片暗處的點線，探照燈落在這一則（每一則落點不同）
            svg += sp_field((90, 790, 990, 1090), 20, 3, mi, 150, thr=200, dark=False)
        if cards:    # 下半部：左邊一份來源文件，右邊一排 mn 張投影片，一張是一則（目前這則金框），相鄰兩張之間有短連線
            svg += source_doc(80, 860, 170, 230)
            cw_, cg_ = 200, 24
            x0_ = 1000 - mn * cw_ - (mn - 1) * cg_
            svg += link(f"M250,975 L{x0_},975")
            for k_ in range(mn):
                x_ = x0_ + k_ * (cw_ + cg_)
                svg += slide_card(x_, 900, cw_, 150, CARD_BULLETS[k_ % 4], gold=(k_ == mi))
                if k_ < mn - 1:
                    svg += link(f"M{x_ + cw_},975 L{x_ + cw_ + cg_},975")
        kw["SVG"] = svg_wrap(svg)
        kw["ITEMS"] = out
        kw["NAV"] = esc(spec.get("nav", ""))
    else:
        raise ValueError(f"未知版型 {lay}")

    if horizon and lay not in ("cover", "takeaway"):
        kw["SVG"] = kw["SVG"].replace("</svg>", h_strip(idx, n_sl) + "</svg>", 1) if kw.get("SVG") else svg_wrap(h_strip(idx, n_sl))
    if seesaw and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        corner = ss_corner(idx, n_sl)      # 頂端右側的小蹺蹺板（文字張與沒有名詞表的脈絡張已經有中段的大蹺蹺板）
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if spot and lay not in ("cover", "takeaway"):
        strip = sp_strip(idx, n_sl)
        kw["SVG"] = kw["SVG"].replace("</svg>", strip + "</svg>") if kw.get("SVG") else svg_wrap(strip)
    if hg and lay not in ("cover", "takeaway"):
        corner = hg_corner(idx, n_sl)
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if jc and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        corner = jc_corner(idx, n_sl)
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if ec and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        corner = ec_corner(idx, n_sl)      # 右上角兩排小字塊（文字張與沒有名詞表的脈絡張下半已經有大的）
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if ch and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        corner = ch_corner(idx, n_sl)      # 右上角三疊小籌碼（文字張與沒有名詞表的脈絡張下半已經有大的）
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if cl and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        corner = cl_corner(idx, n_sl)      # 右上角一小段天花板與四個點（文字張與沒有名詞表的脈絡張下半已經有大的）
        kw["SVG"] = kw["SVG"].replace("</svg>", corner + "</svg>", 1) if kw.get("SVG") else svg_wrap(corner)
    if bd and lay not in ("cover", "takeaway", "text") and not (lay == "context" and not spec.get("rows")):
        strip = bd_strip(idx, n_sl, mi)      # 頂端一條細濃淡帶（文字張與沒有名詞表的脈絡張下半已經有一條）
        kw["SVG"] = kw["SVG"].replace("</svg>", strip + "</svg>", 1) if kw.get("SVG") else svg_wrap(strip)
    if win and lay not in ("cover", "takeaway"):
        dots = progress_dots(idx, n_sl)
        kw["SVG"] = kw["SVG"].replace("</svg>", dots + "</svg>") if kw.get("SVG") else svg_wrap(dots)
    if (contour or cards) and lay not in ("cover", "takeaway"):
        dots = progress_dots(idx, n_sl, panel=split)
        if cards and not split:      # 圖表類版型：右緣的索引欄（金框 = 這一張對應的版本；系列地圖用這一則）
            dots += rail(mi % 4 if lay == "series_map" else (idx - 1) % 4)
        kw["SVG"] = kw["SVG"].replace("</svg>", dots + "</svg>") if kw.get("SVG") else svg_wrap(dots)

    if (jc or ec or ch or cl) and lay != "takeaway":      # 分岔軌道系列：主標照 spec 的 \n 換行（2026-11-10：不換的話 \n 變成空格，中文標題中間多一格空白，例如「先把資料 按形式…」）
        kw["TITLE"] = kw["TITLE"].replace("\n", "<br>")

    # 模板填入
    for k, v in kw.items():
        tpl = tpl.replace("{{" + k + "}}", str(v))
    assert "{{" not in tpl, re.findall(r"\{\{\w+\}\}", tpl)
    # 沒有圖註時，模板裡的空圖註框會被邊界檢查量成 left=0，填完後拿掉
    tpl = re.sub(r'<div class="t abs note"[^>]*></div>', "", tpl)
    return {"body": tpl, "dyn": split}


MEASURE_JS = r"""
() => {
  const tight = e => {const r=document.createRange(); r.selectNodeContents(e); const b=r.getBoundingClientRect();
    return {l:b.left,r:b.right,t:b.top,b:b.bottom}};
  const box = e => {const b=e.getBoundingClientRect(); return {l:b.left,r:b.right,t:b.top,b:b.bottom}};
  const ts=[...document.querySelectorAll('.t')].filter(e=>!e.querySelector('.t')).map(e=>({
     n:e.textContent.trim().slice(0,16), r:tight(e), fs:parseFloat(getComputedStyle(e).fontSize),
     c:getComputedStyle(e).color, ov:e.scrollWidth>e.clientWidth+1}));
  const gs=[...document.querySelectorAll('.g')].map(e=>{const b=box(e), sw=(parseFloat(getComputedStyle(e).strokeWidth)||0)/2;
    return {n:(e.getAttribute('class')||'')+(e.dataset.v||e.dataset.k||''), r:{l:b.l-sw,r:b.r+sw,t:b.t-sw,b:b.b+sw}}});
  const ropes=[...document.querySelectorAll('.rope')].map(e=>({v:+e.dataset.v,len:Math.abs(e.y2.baseVal.value-e.y1.baseVal.value)}));
  const bobs=[...document.querySelectorAll('.bob')].map(e=>{const p=e.points; return {v:+e.dataset.v,cy:(p[0].y+p[2].y)/2}});
  const bars=[...document.querySelectorAll('.bar')].map(e=>({v:+e.dataset.v,len:e.width.baseVal.value,x:e.x.baseVal.value}));
  const axis=[...document.querySelectorAll('.axis')].map(e=>e.x1.baseVal.value);
  const ticks=[...document.querySelectorAll('.tick')].filter(e=>e.x1.baseVal.value===0).map(e=>e.y1.baseVal.value);
  const inbox=[...document.querySelectorAll('[data-box]')].map(e=>{const [l,t,w,h]=e.dataset.box.split(',').map(Number);
    const rg=tight(e); return {n:e.textContent.trim().slice(0,14),out:rg.l<l-1||rg.r>l+w+1||rg.t<t-1||rg.b>t+h+1}});
  const rbars=[...document.querySelectorAll('.rbar')].map(e=>({lo:+e.dataset.lo,hi:+e.dataset.hi,s:+e.dataset.s,x0:+e.dataset.x0,
    x:e.tagName==='rect'?e.x.baseVal.value:null,w:e.tagName==='rect'?e.width.baseVal.value:null}));
  const vbars=[...document.querySelectorAll('.vbar')].map(e=>({p:+e.dataset.p,s:+e.dataset.s,base:+e.dataset.base,y:e.y.baseVal.value,h:e.height.baseVal.value}));
  const dpts=[...document.querySelectorAll('.dpt')].map(e=>({v:+e.dataset.v,s:+e.dataset.s,x0:+e.dataset.x0,cx:e.cx.baseVal.value}));
  const emph=document.querySelectorAll('[data-e="1"]').length;
  function lines(el){
    const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); const chars=[]; let n;
    while(n=w.nextNode()){ if(n.parentElement.closest('.katex')) continue; for(let i=0;i<n.length;i++){const rg=document.createRange(); rg.setStart(n,i); rg.setEnd(n,i+1);
      const r=rg.getClientRects()[0]; chars.push({c:n.data[i], top:r?Math.round(r.top):null});}}
    const text=chars.map(x=>x.c).join(''); const tops=chars.map(x=>x.top);
    const real=tops.filter(t=>t!==null); const uniq=[...new Set(real)].sort((a,b)=>a-b);
    const cl=[]; uniq.forEach(t=>{ if(!cl.length||t-cl[cl.length-1]>6) cl.push(t); });
    const lineOf=t=>cl.reduce((acc,c,i)=>t>=c-6?i:acc,0);
    const L=tops.map(t=>t===null?null:lineOf(t));
    const starts=[]; for(let i=1;i<L.length;i++) if(L[i]!==null&&L[i-1]!==null&&L[i]>L[i-1]) starts.push(i);
    const seg=[...new Intl.Segmenter('zh',{granularity:'word'}).segment(text)];
    const bad=starts.filter(i=>seg.some(g=>g.index<i&&i<g.index+g.segment.length)).map(i=>text.slice(Math.max(0,i-2),i+2));
    const lastLine=Math.max(...L.filter(x=>x!==null)); const lastChars=L.filter(x=>x===lastLine).length;
    const cjk=c=>/[\u4e00-\u9fff]/.test(c||''), num=c=>/[0-9.%]/.test(c||''), sp=c=>/[\s\u00a0]/.test(c||'');
    const badNum=starts.filter(i=>{let j=i-1; while(j>=0&&sp(text[j])) j--;
      return (num(text[j])&&cjk(text[i]))||(cjk(text[j])&&/[0-9]/.test(text[i]))||(text[j]==='-'&&/[0-9A-Za-z]/.test(text[i]))||/[×=+]/.test(text[j]||'')||/[×=]/.test(text[i]||'')||(num(text[j])&&/[+/]/.test(text[i]||''));}).map(i=>text.slice(Math.max(0,i-3),i+3));
    return {lines:cl.length,lastChars,bad,badNum,text};
  }
  const chk={}; document.querySelectorAll('.chk').forEach(e=>chk[e.id]=lines(e));
  const katexErr = window.katex ? document.querySelectorAll('.katex-error').length : null;
  return {ts,gs,ropes,bobs,bars,axis,ticks,emph,chk,inbox,rbars,dpts,vbars,katexErr,
    pageH:document.documentElement.scrollHeight,pageW:document.documentElement.scrollWidth,
    fontOk:document.fonts.check('700 40px DSO')&&document.fonts.check('400 40px DSO')};
}
"""


def lum(c):
    c = [x / 255 for x in c]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


def worst_contrast(ts: list, img: Image.Image) -> tuple:
    """各文字框外緣四角（外推 3px）的實際背景色與字色的最低對比度：(對比度, 文字名, 取樣點與顏色)。"""
    worst = (99, "", "")
    for t in ts:
        r = t["r"]; fg = tuple(int(x) for x in re.findall(r"\d+", t["c"])[:3])
        for (x, y) in ((r["l"] - 3, r["t"] - 3), (r["r"] + 3, r["t"] - 3), (r["l"] - 3, r["b"] + 3), (r["r"] + 3, r["b"] + 3)):
            x = min(max(int(x), 0), WD - 1); y = min(max(int(y), 0), HT - 1)
            bg = img.getpixel((x, y))[:3]
            cr = contrast(fg, bg)
            if cr < worst[0]:
                # 失敗時直接印出取樣點與兩個顏色：常見原因是格子裡的字框太高，角落取到邊線或格子外的底色
                worst = (cr, t["n"], f"取樣點 ({x},{y})、文字 rgb{fg}、背景 rgb{bg}")
    return worst


def inter(a, b):
    return max(0, min(a["r"], b["r"]) - max(a["l"], b["l"])) > 1 and max(0, min(a["b"], b["b"]) - max(a["t"], b["t"])) > 1


def program_b(spec: dict, m: dict, img: Image.Image, series_name: str, tag_texts: list[str]) -> list[tuple]:
    res = []
    chk = lambda n, ok, d="": res.append((n, bool(ok), str(d)))
    lay = spec["layout"]
    chk("尺寸 1080x1350、無捲動溢出", m["pageH"] <= HT and m["pageW"] <= WD, f"scroll={m['pageW']}x{m['pageH']}")
    chk("字型已內嵌載入（Noto Sans CJK TC）", m["fontOk"])
    lo = min(t["r"]["l"] for t in m["ts"]); hi = max(t["r"]["r"] for t in m["ts"])
    chk(f"文字左右邊界 >= {SAFE_X}px", lo >= SAFE_X and hi <= WD - SAFE_X, f"最小左={lo:.0f}, 最大右={hi:.0f}")
    chk("文字框無橫向溢出", not any(t["ov"] for t in m["ts"]), [t["n"] for t in m["ts"] if t["ov"]])
    if m.get("katexErr") is not None:
        chk("LaTeX 算式沒有語法錯誤（KaTeX）", m["katexErr"] == 0, f"{m['katexErr']} 處")
    low = max([t["r"]["b"] for t in m["ts"]] + [g["r"]["b"] for g in m["gs"]])
    chk(f"文字與圖形不超出版面下緣（至少留 20px）", low <= HT - 20, f"最低 {low:.0f}px，版面 {HT}px")
    tt = [(a["n"], b["n"]) for i, a in enumerate(m["ts"]) for b in m["ts"][i + 1:] if inter(a["r"], b["r"])]
    chk("文字與文字不重疊", not tt, tt)
    tg = [(t["n"], g["n"]) for t in m["ts"] for g in m["gs"] if inter(t["r"], g["r"])]
    chk("文字與圖形不重疊（圖形邊界框含線寬）", not tg, tg[:4])
    fs = {t["fs"] for t in m["ts"]}
    chk(f"最小字級 >= {RP['min_font_px']}px", min(fs) >= RP["min_font_px"], f"最小 {min(fs)}px")
    chk("字級都在規定集合內", fs <= ALLOWED_FONT_PX, sorted(fs - ALLOWED_FONT_PX))
    worst = worst_contrast(m["ts"], img)
    chk(f"文字對比度 >= {RP['min_contrast']}（取文字框外緣四角的實際背景色）", worst[0] >= RP["min_contrast"],
        f"最低 {worst[0]:.1f}（{worst[1]}）" + ("" if worst[0] >= RP["min_contrast"] else f"；{worst[2]}"))
    ti = m["chk"].get("title")
    if ti:
        mx = 4 if lay == "takeaway" else (3 if spec.get("_split") else (PARAMS.get("cover_title_max_lines", PARAMS["title_max_lines"]) if lay == "cover" else PARAMS["title_max_lines"]))
        chk(f"標題最多 {mx} 行", ti["lines"] <= mx, f"{ti['lines']} 行")
        chk("標題末行 >= 2 字、換行不拆詞", ti["lastChars"] >= 2 and not ti["bad"], {"lastChars": ti["lastChars"], "bad": ti["bad"]})
        chk("標題的數字與單位不拆成兩行", not ti["badNum"], ti["badNum"])
    bo = m["chk"].get("body")
    if bo:
        if lay in ("table", "chart_bars", "chart_sounding", "diagram"):
            chk("圖表版型補充最多五行、不拆詞", bo["lines"] <= 5 and not bo["bad"], {"lines": bo["lines"], "bad": bo["bad"]})
        else:
            chk("補充不拆詞、末行 >= 2 字", not bo["bad"] and (bo["lines"] == 1 or bo["lastChars"] >= 2), {"lines": bo["lines"], "bad": bo["bad"], "lastChars": bo["lastChars"]})
    if bo:
        chk("補充的數字與單位不拆成兩行", not bo["badNum"], bo["badNum"])
    if m["ropes"]:
        rat = [r["len"] / r["v"] for r in m["ropes"]]
        chk("測深繩長與數值成正比（水面為 0）", max(rat) / min(rat) < 1.01, f"每單位 {min(rat):.3f}~{max(rat):.3f}px")
        S = spec["_S"]
        chk("菱形中心落在繩端", all(abs(b["cy"] - (ZERO_Y + b["v"] * S)) < 1 for b in m["bobs"]))
        gap = [m["ticks"][i + 1] - m["ticks"][i] for i in range(len(m["ticks"]) - 1)]
        if gap:
            chk("刻度等距且間距 = 單位 x 每單位像素", max(gap) - min(gap) < .5 and abs(gap[0] - spec["_unit_ticks"] * S) < .5,
                f"間距 {gap[0]:.1f}px，預期 {spec['_unit_ticks'] * S:.1f}px")
    if m["bars"]:
        rat = [b["len"] / b["v"] for b in m["bars"]]
        chk("橫條長度與數值成正比、軸從 0 起", max(rat) / min(rat) < 1.01 and all(abs(b["x"] - m["axis"][0]) <= 1 for b in m["bars"]),
            f"每單位 {min(rat):.3f}~{max(rat):.3f}px")
    if m["inbox"]:
        bad = [b["n"] for b in m["inbox"] if b["out"]]
        chk("框內文字不超出框（示意圖）", not bad, bad)
    if m["rbars"]:
        ok = all((abs(r["x"] - (r["x0"] + r["lo"] * r["s"])) < 1 and abs(r["w"] - (r["hi"] - r["lo"]) * r["s"]) < 1) for r in m["rbars"] if r["x"] is not None)
        chk("區間條的位置與長度和數值成正比（軸從 0 起）", ok, [(r["lo"], r["hi"]) for r in m["rbars"]])
    if m.get("vbars"):
        chk("直條的高度與數值成正比、從同一條底線起", all(abs(b["h"] - b["p"] * b["s"]) < 1 and abs(b["y"] + b["h"] - b["base"]) < 1 for b in m["vbars"]), [b["p"] for b in m["vbars"]])
    if m["dpts"]:
        chk("前後對比的點落在數值對應的位置（軸從 0 起）", all(abs(p["cx"] - (p["x0"] + p["v"] * p["s"])) < 1 for p in m["dpts"]), [p["v"] for p in m["dpts"]])
    if lay not in ("cover", "context", "takeaway"):
        chk("只有一組強調元素", m["emph"] <= 1, m["emph"])
    chk("系列標籤與系列檔的名稱完全相同", all(t == series_name for t in tag_texts), tag_texts)
    return res


# LaTeX（spec 頂層 "math": true 才啟用）：圖上 `$...$` 由 KaTeX 排版（assets/katex/，MIT，內嵌在 repo，不連網）。
# 只處理 class t 的文字區塊裡的文字節點；output: html（不輸出 MathML，不會干擾程式 B 的行數檢查）。
MATH_HEAD = (f'<link rel="stylesheet" href="{(ROOT / "assets/katex/katex.min.css").as_uri()}">'
             f'<script src="{(ROOT / "assets/katex/katex.min.js").as_uri()}"></script>'
             '<style>.katex{font-size:1.05em;text-indent:0}.katex-html{white-space:nowrap}</style>')
MATH_TAIL = r"""<script>(function(){
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),ns=[];let n;
while(n=w.nextNode()){ if(n.data.includes('$')&&n.parentElement.closest('.t')) ns.push(n); }
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
ns.forEach(t=>{const sp=document.createElement('span');
  sp.innerHTML=t.data.split(/(\$[^$]+\$)/).map(p=>/^\$[^$]+\$$/.test(p)?katex.renderToString(p.slice(1,-1),{output:'html',throwOnError:false}):esc(p)).join('');
  t.replaceWith(sp);});
})();</script>"""


def render_all(spec_path: Path, only: set[int] | None = None, force: bool = False) -> int:
    doc = json.loads(spec_path.read_text(encoding="utf-8"))
    W.guard_published(doc, force)
    series = load_visual(doc)
    tag = series["name"]
    pack, bld = W.pack_dir(spec_path), W.build_dir(spec_path)
    outdir = pack / "ig"
    htmldir = bld / "html"
    outdir.mkdir(parents=True, exist_ok=True); htmldir.mkdir(parents=True, exist_ok=True)
    if not only:      # 整份重渲：先清掉舊的 PNG，失敗或刪了投影片時才不會留下過期的圖（縮圖與審查會讀到舊圖）
        for old in outdir.glob("[0-9][0-9].png"):
            old.unlink()
    css = (series["_tdir"] / "style.css").read_text(encoding="utf-8")
    css = css.replace("{{FONT_REGULAR}}", (ROOT / "assets/fonts/NotoSansCJKtc-Regular.otf").as_uri())
    css = css.replace("{{FONT_BOLD}}", (ROOT / "assets/fonts/NotoSansCJKtc-Bold.otf").as_uri())
    thash = template_hash(series["_tdir"])
    report, alts, failed = [], {}, 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": WD, "height": HT})
        for i, sl in enumerate(doc["slides"], 1):
            if only and i not in only:
                continue
            sl = dict(sl)
            sl["_idx"], sl["_n"] = i, len(doc["slides"])
            mids = [m_["concept"] for m_ in series["members"]]
            sl["_mi"], sl["_mn"] = (mids.index(doc["concept"]) if doc["concept"] in mids else 0), len(mids)
            built = build(sl, series, tag)
            sl["_split"] = bool(built.get("dyn")) and sl["layout"] != "cover"
            page = (f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><style>{css}</style>{MATH_HEAD if doc.get("math") else ""}</head>'
                    f'<body>{built["body"]}{MATH_TAIL if doc.get("math") else ""}</body></html>')
            hp = htmldir / f"{i:02d}.html"
            hp.write_text(page, encoding="utf-8")
            pg.goto(hp.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300 if doc.get("math") else 200)
            if sl["layout"] == "cover" and series.get("style") == "spotlight":    # 探照燈封面主標排到第 3 行時：字縮成 56px（規定字級之一），多半就回到 2 行，副標才放得下（2026-10-28，人決定封面主標可放寬）
                pg.evaluate("() => {const t=document.getElementById('title'); const lh=parseFloat(getComputedStyle(t).lineHeight); "
                            "if (t.getBoundingClientRect().height > lh*2.5) {t.style.fontSize='56px'}}")
            if (sl["layout"] == "cover" and not series.get("standalone") and series.get("style") != "band") or built.get("dyn"):    # 封面與直切版面：補充文字接在標題下面（獨立貼文的封面副標固定在地平線下；濃淡帶封面的副標固定在帶子下方）
                pg.evaluate("() => {const t=document.getElementById('title'), s=document.getElementById('body'); "
                            "if(s) s.style.top=(t.getBoundingClientRect().bottom+36)+'px'}")
            m = pg.evaluate(MEASURE_JS)
            png = outdir / f"{i:02d}.png"
            pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": WD, "height": HT})
            img = Image.open(png).convert("RGB")
            tag_texts = [t["n"] for t in m["ts"] if t["n"] == tag[:16]] or []
            res = program_b(sl, m, img, tag, [tag] if tag_texts else [])
            bad = [r for r in res if not r[1]]
            failed += bool(bad)
            print(f"[{i:02d}] {sl['layout']:15s} {'PASS' if not bad else 'FAIL'}  ({len(res) - len(bad)}/{len(res)})")
            for n, ok, d in res:
                if not ok:
                    print(f"      FAIL {n}  [{d}]")
            report.append({"slide": i, "layout": sl["layout"], "checks": [{"name": n, "ok": ok, "detail": d} for n, ok, d in res]})
            body = plain(sl.get("body", ""))
            if sl["layout"] == "recap":
                cu = [m_["concept"] for m_ in series["members"]].index(sl["current"])
                alts[f"{i:02d}.png"] = plain(sl["title"]) + "。" + "；".join(f"第 {k + 1} 則「{m_['planned_title']}」：{m_['summary']}" for k, m_ in enumerate(series["members"][:cu + 1]))
            elif sl["layout"] == "series_map":
                names = [planned_title_of(c_) for c_ in sl["items"]] if series.get("standalone") else [m_["planned_title"] + ("：" + m_["summary"] if m_.get("summary") else "") for m_ in series["members"]]
                alts[f"{i:02d}.png"] = plain(sl["title"]) + "。" + "、".join(names)
            else:
                alts[f"{i:02d}.png"] = ((sl["question"] + "　" if sl.get("question") else "") + plain(sl.get("title", "")) + ("。" + body if body else "")
                                        + ("。圖上寫：" + "、".join(W.tex_plain(x) for x in D.texts(sl)) if sl["layout"] == "diagram" else "")
                                        + ("。岔路通往：" + "、".join(sl["branches"]) if sl.get("branches") else "")
                                        + (f"（岔口寫著「{sl['fork']}」）" if sl.get("fork") else ""))
        b.close()
    (bld / "alt-text.json").write_text(json.dumps(alts, ensure_ascii=False, indent=2), encoding="utf-8")
    (bld / "checks-b.json").write_text(json.dumps({"template_hash": thash, "slides": report}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"template_hash={thash}  程式 B：{len(report) - failed}/{len(report)} 張通過")
    return 1 if failed else 0


if __name__ == "__main__":
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    sys.exit(render_all(Path(sys.argv[1]).resolve(), only, "--force" in sys.argv))

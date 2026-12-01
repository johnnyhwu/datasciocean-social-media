"""二選一要對調順序考兩次（pairwise-eval-swap-order-twice）：7 張 1080×1350 IG 輪播，Dark Editorial × Bento。

用法（repo 根目錄）：
    uv run python standalone/pairwise-eval-swap-order-twice/render_slides.py

和 bash-vs-typed-tools-results 的 render_slides.py 不同的地方：
1. 圖上的每一段文字都從 `_build/spec.json` 的 title／body／question／note／rows 讀，腳本裡只有版型與結構文字
   （頁碼、翻頁提示、欄標「對／錯」）。spec 是唯一的真相來源，程式 A 與審查者看到的就是圖上的字。
   spec 裡有沒被用到的 row 會直接報錯（避免審查文字和圖不一致）。
2. 內建程式 B（量 DOM 與截圖像素）：文字不超出畫布安全邊界、不超出所在卡片、文字之間不重疊、
   元素沒有捲動溢出、最小字級、對比度 ≥ 4.5、零孤字斷行（末行至少 2 個非標點字）、數字與英文詞不被拆行。
   結果寫 `_build/checks-b.json`、替代文字寫 `_build/alt-text.json`；任何一項失敗結束碼 1。
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / ".playwright-browsers"))
CONCEPT = "pairwise-eval-swap-order-twice"
PKG = ROOT / "out" / "standalone" / CONCEPT
SPEC = PKG / "_build" / "spec.json"
OUT_DIR = PKG / "ig"
FONTS_DIR = ROOT / "assets" / "fonts"
FONT_REGULAR = (FONTS_DIR / "NotoSansCJKtc-Regular.otf").as_uri()
FONT_BOLD = (FONTS_DIR / "NotoSansCJKtc-Bold.otf").as_uri()

BASE_CSS = f"""
@font-face {{ font-family: 'NotoTC'; src: url('{FONT_REGULAR}') format('opentype'); font-weight: 400; }}
@font-face {{ font-family: 'NotoTC'; src: url('{FONT_BOLD}') format('opentype'); font-weight: 700; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1350px; overflow: hidden; background: #090D16; color: #F8FAFC;
  font-family: 'NotoTC', sans-serif; -webkit-font-smoothing: antialiased; word-break: keep-all; overflow-wrap: normal; }}
.slide {{ position: relative; width: 1080px; height: 1350px; padding: 58px 68px 52px; display: flex; flex-direction: column;
  justify-content: space-between; background-color: #090D16; overflow: hidden;
  background-image: linear-gradient(rgba(148,163,184,0.045) 1px, transparent 1px), linear-gradient(90deg, rgba(148,163,184,0.045) 1px, transparent 1px);
  background-size: 48px 48px; }}
.glow {{ position: absolute; width: 720px; height: 720px; border-radius: 50%; pointer-events: none; z-index: 0; }}
.g-em {{ background: radial-gradient(circle, rgba(16,185,129,0.16) 0%, rgba(16,185,129,0) 68%); }}
.g-co {{ background: radial-gradient(circle, rgba(244,63,94,0.15) 0%, rgba(244,63,94,0) 68%); }}
.g-am {{ background: radial-gradient(circle, rgba(245,158,11,0.14) 0%, rgba(245,158,11,0) 68%); }}
.g-bl {{ background: radial-gradient(circle, rgba(56,189,248,0.13) 0%, rgba(56,189,248,0) 68%); }}
.layer {{ position: relative; z-index: 1; }}
.main {{ flex: 1; display: flex; flex-direction: column; justify-content: space-evenly; gap: 22px; padding: 10px 0; }}
.topbar {{ display: flex; align-items: center; justify-content: space-between; }}
.eyebrow {{ display: inline-flex; padding: 10px 20px; border-radius: 999px; background: rgba(16,185,129,0.12);
  border: 1px solid rgba(52,211,153,0.35); color: #6EE7B7; font-size: 21px; font-weight: 700; letter-spacing: 0.06em; }}
.eb-am {{ background: rgba(245,158,11,0.12); border-color: rgba(251,191,36,0.38); color: #FCD34D; }}
.eb-co {{ background: rgba(244,63,94,0.14); border-color: rgba(251,113,133,0.42); color: #FDA4AF; }}
.eb-bl {{ background: rgba(56,189,248,0.12); border-color: rgba(56,189,248,0.38); color: #7DD3FC; }}
.mono {{ font-family: 'SF Mono', 'Menlo', 'Monaco', monospace; }}
.page-num {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 22px; font-weight: 700; color: #8391A7; letter-spacing: 0.08em; }}
.footer {{ display: flex; align-items: center; justify-content: space-between; padding-top: 20px; border-top: 1px solid rgba(148,163,184,0.15); }}
.brand {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 23px; font-weight: 700; color: #94A3B8; }}
.brand span {{ color: #34D399; }}
.swipe {{ font-size: 22px; font-weight: 700; color: #8391A7; }}
.h1 {{ font-size: 74px; font-weight: 700; line-height: 1.2; letter-spacing: -0.02em; }}
.h2 {{ font-size: 56px; font-weight: 700; line-height: 1.24; letter-spacing: -0.015em; }}
.sub {{ font-size: 27px; line-height: 1.55; color: #CBD5E1; margin-top: 16px; }}
.hl {{ color: #34D399; }}
.co {{ color: #FB7185; }} .am {{ color: #FBBF24; }} .bl {{ color: #38BDF8; }} .em {{ color: #34D399; }}
.card {{ background: rgba(19,26,38,0.92); border: 1px solid rgba(148,163,184,0.16); border-radius: 26px; padding: 26px 30px; }}
.c-em {{ background: linear-gradient(180deg, rgba(16,185,129,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(52,211,153,0.42); }}
.c-co {{ background: linear-gradient(180deg, rgba(244,63,94,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(251,113,133,0.36); }}
.c-am {{ background: linear-gradient(180deg, rgba(245,158,11,0.10) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(251,191,36,0.36); }}
.c-bl {{ background: linear-gradient(180deg, rgba(56,189,248,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(56,189,248,0.38); }}
.strip {{ background: rgba(30,41,59,0.78); border-left: 5px solid #34D399; border-radius: 14px; padding: 18px 26px;
  font-size: 25px; line-height: 1.5; color: #E2E8F0; font-weight: 700; }}
.note {{ font-size: 20px; color: #94A3B8; line-height: 1.45; }}
.chip {{ display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; border-radius: 11px;
  font-family: 'SF Mono', 'Menlo', monospace; font-size: 25px; font-weight: 700; background: #1E293B; color: #F8FAFC;
  border: 1.5px solid rgba(148,163,184,0.38); }}
.chip-sm {{ width: 38px; height: 38px; font-size: 22px; border-radius: 10px; }}
.ok {{ color: #34D399; font-weight: 700; }} .ng {{ color: #FB7185; font-weight: 700; }}
.pill {{ display: inline-block; font-size: 20px; font-weight: 700; padding: 5px 14px; border-radius: 999px; }}
.num-badge {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 24px; font-weight: 700; padding: 4px 14px; border-radius: 8px; }}
"""

# ---------------------------------------------------------------- spec 存取（每個 row 都必須被用到）


class Slide:
    def __init__(self, d: dict):
        self.d = d
        self.rows = {k: v for k, v in d.get("rows", [])}
        self.used: set[str] = set()

    def r(self, key: str) -> str:
        self.used.add(key)
        return self.rows[key]

    def parts(self, key: str) -> list[str]:
        return [p.strip() for p in self.r(key).split("｜")]

    def unused(self) -> list[str]:
        return [k for k in self.rows if k not in self.used]


def esc(s: str) -> str:
    """跳脫 HTML，並把「數字與中文字之間的空白」換成不斷行空格（數字與單位不拆行，同 render.py 的 bind_nums）。"""
    if os.environ.get("DSO_NO_NUMBIND") == "1":   # 驗證程式 B 抓得到拆行用（同 render.py）
        return html.escape(s, quote=False)
    s = re.sub(r"(?<=[0-9%]) (?=[\u4e00-\u9fff])|(?<=[\u4e00-\u9fff]) (?=[0-9])", "\u00a0", s)
    s = re.sub(r"(?<=[0-9%]) (?=[×=+/])|(?<=[×=+/]) (?=[0-9])", "\u00a0", s)   # 算式（502 × 2 = 1,004）整段不拆行
    return html.escape(s, quote=False)


def marked(s: str, cls: str = "hl") -> str:
    """[[x]] → 高亮（預設綠；封面的 50% 屬於「只考一次」，用珊瑚紅 co）；其他照字面（跳脫 HTML）。"""
    out, pos = [], 0
    for m in re.finditer(r"\[\[(.+?)\]\]", s):
        out.append(esc(s[pos:m.start()]))
        out.append(f'<span class="{cls}">{esc(m.group(1))}</span>')
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out).replace("\n", "<br/>")


def mark_cell(s: str) -> str:
    """'A ✓' → 晶片＋勾；'✗' → 紅叉。"""
    s = s.strip()
    m = re.fullmatch(r"([AB])\s*([✓✗])?", s)
    if m:
        letter, mk = m.group(1), m.group(2)
        mk_html = f'<span class="t {"ok" if mk == "✓" else "ng"}" style="font-size:30px; margin-left:10px;">{mk}</span>' if mk else ""
        return f'<span class="chip chip-sm"><span class="t">{letter}</span></span>{mk_html}'
    if s in ("✓", "✗"):
        return f'<span class="t {"ok" if s == "✓" else "ng"}" style="font-size:32px;">{s}</span>'
    return f'<span class="t">{esc(s)}</span>'


def frame(n: int, total: int, eyebrow: str, eb_cls: str, swipe: str, swipe_color: str, glows: str, main: str) -> str:
    return f"""
<div class="slide">
  {glows}
  <div class="topbar layer">
    <div class="eyebrow {eb_cls}"><span class="t">{esc(eyebrow)}</span></div>
    <div class="page-num"><span class="t">{n:02d} / {total:02d}</span></div>
  </div>
  <div class="main layer">{main}</div>
  <div class="footer layer">
    <div class="brand"><span class="t"><span>@</span>datasciocean</span></div>
    <div class="swipe" style="color:{swipe_color};"><span class="t">{esc(swipe)}</span></div>
  </div>
</div>"""


# ---------------------------------------------------------------- 七張投影片


def slide1(s: Slide, n, total):
    def sheet_rows(prefix):
        rows = []
        for k in ("第一題", "第二題", "第三題", "第四題"):
            cells = s.parts(prefix + k)
            rows.append("".join(f'<div style="display:flex; align-items:center; justify-content:center; height:52px;">{mark_cell(c)}</div>' for c in cells))
        return "".join(rows)

    def head(prefix):
        return "".join(f'<div class="t" style="font-size:20px; color:#94A3B8; text-align:center; font-weight:700;">{esc(h)}</div>' for h in s.parts(prefix + "欄位"))

    def card(prefix, cls, col, tagstyle, score_col, glow=""):
        return f"""
<div class="card {cls} box" style="padding:24px 22px 22px; display:flex; flex-direction:column; gap:12px; {glow}">
  <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
    <span class="t" style="font-size:29px; font-weight:700; color:{col};">{esc(s.r(prefix + '標題'))}</span>
  </div>
  <div><span class="pill t" style="{tagstyle}">{esc(s.r(prefix + '標籤'))}</span></div>
  <div style="display:grid; grid-template-columns: 1fr 1fr 0.8fr; row-gap:2px; background:rgba(6,9,17,0.6); border:1px solid rgba(148,163,184,0.14); border-radius:16px; padding:12px 8px 8px;">
    {head(prefix)}{sheet_rows(prefix)}
  </div>
  <div style="display:flex; align-items:baseline; gap:14px; margin-top:4px;">
    <span class="t mono" style="font-size:64px; font-weight:700; color:{score_col}; line-height:1;">{esc(s.r(prefix + '分數'))}</span>
  </div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45;">{esc(s.r(prefix + '結語'))}</div>
</div>"""

    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], "co")}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px;">
  {card('左卡', 'c-co', '#FDA4AF', 'color:#FDA4AF; background:rgba(244,63,94,0.16);', '#FDA4AF')}
  {card('右卡', 'c-em', '#6EE7B7', 'color:#064E3B; background:#34D399;', '#34D399', 'box-shadow:0 0 50px rgba(16,185,129,0.12);')}
</div>
<div class="note t" style="font-size:21px;">{esc(s.r('示意註'))}</div>"""
    glows = '<div class="glow g-em" style="top:-180px; right:-160px;"></div><div class="glow g-co" style="bottom:-220px; left:-200px;"></div>'
    return frame(n, total, "LLM 評測 · 二選一的計分陷阱", "", "右滑看怎麼考 →", "#34D399", glows, main)


def slide2(s: Slide, n, total):
    def paper(title_key, opt_key, cls, col):
        opts = []
        for o in s.parts(opt_key):
            letter, text = o.split(" ", 1)
            star = "★" in text
            text = text.replace("★", "").strip()
            opts.append(f"""
<div style="display:flex; align-items:center; gap:16px; padding:20px 18px; border-radius:16px; background:{'rgba(16,185,129,0.14)' if star else 'rgba(6,9,17,0.55)'}; border:1px solid {'rgba(52,211,153,0.45)' if star else 'rgba(148,163,184,0.18)'};">
  <span class="chip"><span class="t">{letter}</span></span>
  <span class="t" style="font-size:29px; font-weight:700; color:#F8FAFC;">{esc(text)}</span>
  {'<span class="t" style="font-size:26px; color:#FBBF24; margin-left:auto;">★</span>' if star else ''}
</div>""")
        return f"""
<div class="card {cls} box" style="padding:26px 22px; display:flex; flex-direction:column; gap:16px;">
  <div class="t" style="font-size:27px; font-weight:700; color:{col};">{esc(s.r(title_key))}</div>
  {''.join(opts)}
</div>"""

    outcomes = []
    styles = [("c-em", "#6EE7B7", "ok"), ("c-co", "#FDA4AF", "ng"), ("", "#CBD5E1", "ng")]
    for key, (cls, col, mk) in zip(("結果一", "結果二", "結果三"), styles):
        what, verdict = s.parts(key)
        outcomes.append(f"""
<div class="card {cls} box" style="padding:24px 30px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
  <span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(what)}</span>
  <span class="t {mk}" style="font-size:28px; white-space:nowrap;">{esc(verdict)}</span>
</div>""")

    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns: 1fr 176px 1fr; align-items:center; gap:14px;">
  {paper('第一次標題', '第一次選項', '', '#CBD5E1')}
  <div class="box" style="display:flex; flex-direction:column; align-items:center; gap:8px;">
    <svg width="110" height="70" viewBox="0 0 110 70"><path d="M10 22 H92" stroke="#34D399" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M80 10 L96 22 L80 34" stroke="#34D399" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 50 H18" stroke="#FBBF24" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M30 38 L14 50 L30 62" stroke="#FBBF24" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <span class="t" style="font-size:22px; font-weight:700; color:#E2E8F0; text-align:center; line-height:1.35;">{esc(s.r('對調箭頭'))}</span>
  </div>
  {paper('第二次標題', '第二次選項', 'c-em', '#6EE7B7')}
</div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(outcomes)}</div>
<div class="note t">{esc(s.d['note'])}</div>"""
    glows = '<div class="glow g-em" style="top:160px; right:-260px;"></div>'
    return frame(n, total, f"01 · {s.d['label']}", "", "亂猜能拿幾分？ →", "#8391A7", glows, main)


def slide3(s: Slide, n, total):
    def pct(v: str) -> float:
        return float(v.rstrip("%"))

    groups = []
    for key in ("橫條一", "橫條二"):
        name, once, twice = s.parts(key)
        bars = ""
        for val, color, txtcol in ((once, "rgba(251,113,133,0.75)", "#FDA4AF"), (twice, "#34D399", "#34D399")):
            w = pct(val)  # 軸 0–100%，長度與數值成正比
            bars += f"""
<div class="bar-track" style="position:relative; width:680px; height:48px;">
  <div class="bar" data-value="{w}" style="position:absolute; left:0; top:7px; height:34px; width:{w / 100 * 680:.1f}px; background:{color}; border-radius:7px; min-width:{0 if w else 4}px;"></div>
  <span class="t mono" style="position:absolute; left:{w / 100 * 680 + 16:.1f}px; top:4px; font-size:28px; font-weight:700; color:{txtcol}; white-space:nowrap;">{esc(val)}</span>
</div>"""
        groups.append(f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <div class="t" style="font-size:27px; font-weight:700; color:#F8FAFC;">{esc(name)}</div>
  {bars}
</div>""")

    ticks = "".join(
        f'<div style="position:absolute; left:{v / 100 * 680:.1f}px; top:0; transform:translateX(-50%);"><span class="t mono" style="font-size:20px; color:#94A3B8;">{v}%</span></div>'
        for v in (0, 25, 50, 75, 100))
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card box" style="padding:24px 30px 20px; display:flex; gap:26px;">
  <div style="flex:1; display:flex; flex-direction:column; gap:16px;">
    <div style="display:flex; gap:26px; font-size:20px; color:#CBD5E1;">
      <span class="t"><span style="display:inline-block;width:14px;height:14px;background:rgba(251,113,133,0.8);border-radius:3px;margin-right:8px;"></span>{esc(s.r('圖例紅'))}</span>
      <span class="t"><span style="display:inline-block;width:14px;height:14px;background:#34D399;border-radius:3px;margin-right:8px;"></span>{esc(s.r('圖例綠'))}</span>
    </div>
    {''.join(groups)}
    <div style="position:relative; width:680px; height:26px; border-top:1px solid rgba(148,163,184,0.3); margin-top:4px; padding-top:4px;">{ticks}</div>
  </div>
</div>
<div style="display:grid; grid-template-columns: 330px 1fr; gap:20px; align-items:stretch;">
  <div class="card c-em box" style="display:flex; align-items:center; justify-content:center; padding:20px;">
    <span class="t mono" style="font-size:34px; font-weight:700; color:#34D399; white-space:nowrap;">{esc(s.r('算式'))}</span>
  </div>
  <div class="strip t" style="font-size:25px; display:flex; align-items:center;">{esc(s.r('所以呢'))}</div>
</div>
<div class="note t">{esc(s.d['note'])}</div>"""
    glows = '<div class="glow g-em" style="bottom:80px; right:-240px;"></div><div class="glow g-co" style="top:-240px; left:-260px;"></div>'
    return frame(n, total, f"02 · {s.d['label']}", "", "真實模型呢？ →", "#8391A7", glows, main)


def slide4(s: Slide, n, total):
    def cell(key, cls, col, sub_col):
        num, verdict = s.parts(key)
        n_, unit = num.split(" ", 1)
        return f"""
<div class="card {cls} box" style="padding:18px 16px; display:flex; flex-direction:column; justify-content:center; align-items:center; gap:6px; height:150px; border-radius:18px;">
  <span style="line-height:1.05;"><span class="t mono" style="font-size:50px; font-weight:700; color:{col};">{esc(n_)}</span><span class="t" style="font-size:26px; font-weight:700; color:{col}; margin-left:8px;">{esc(unit)}</span></span>
  <span class="t" style="font-size:21px; font-weight:700; color:{sub_col}; text-align:center;">{esc(verdict)}</span>
</div>"""

    grid = f"""
<div style="display:grid; grid-template-columns: 112px 1fr 1fr; grid-template-rows: 34px 150px 150px; gap:10px;">
  <div></div>
  <div class="t" style="font-size:21px; font-weight:700; color:#6EE7B7; text-align:center;">{esc(s.r('欄軸'))} 對</div>
  <div class="t" style="font-size:21px; font-weight:700; color:#FDA4AF; text-align:center;">{esc(s.r('欄軸'))} 錯</div>
  <div class="t" style="font-size:21px; font-weight:700; color:#6EE7B7; display:flex; align-items:center; justify-content:center;">{esc(s.r('列軸'))} 對</div>
  {cell('兩次都對', 'c-em', '#34D399', '#A7F3D0')}
  {cell('只有第一次對', 'c-co', '#FDA4AF', '#FECDD3')}
  <div class="t" style="font-size:21px; font-weight:700; color:#FDA4AF; display:flex; align-items:center; justify-content:center;">{esc(s.r('列軸'))} 錯</div>
  {cell('只有第二次對', 'c-co', '#FDA4AF', '#FECDD3')}
  {cell('兩次都錯', '', '#CBD5E1', '#94A3B8')}
</div>"""
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card box" style="padding:20px 24px; display:grid; grid-template-columns: 1fr 230px; gap:20px; align-items:center;">
  <div style="display:flex; flex-direction:column; gap:10px;">
    <div class="t" style="font-size:22px; color:#CBD5E1; font-weight:700;">{esc(s.r('格子標題'))}</div>
    {grid}
  </div>
  <div class="card c-em box" style="padding:22px 18px; text-align:center; display:flex; flex-direction:column; gap:10px;">
    <span class="t" style="font-size:23px; font-weight:700; color:#A7F3D0;">嚴格準確率</span>
    <span class="t mono" style="font-size:24px; color:#E2E8F0; white-space:nowrap;">{esc(s.r('嚴格準確率').split('=')[0].strip())}</span>
    <span class="t mono" style="font-size:52px; font-weight:700; color:#34D399; line-height:1.1; white-space:nowrap;">{esc(s.r('嚴格準確率').split('=')[1].strip())}</span>
    <span class="t" style="font-size:21px; color:#FDE68A; border-top:1px solid rgba(148,163,184,0.25); padding-top:10px;">{esc(s.r('基準線對照'))}</span>
  </div>
</div>
<div class="strip t" style="border-left-color:#FB7185;">{esc(s.r('所以呢'))}</div>"""
    glows = '<div class="glow g-co" style="top:-160px; left:-200px;"></div><div class="glow g-em" style="bottom:-200px; right:-200px;"></div>'
    return frame(n, total, f"03 · {s.d['label']}", "eb-co", "代價是什麼？ →", "#8391A7", glows, main)


def slide5(s: Slide, n, total):
    cards = []
    spec = [("代價一", "c-am", "#090D16", "#FBBF24", "01"), ("代價二", "", "#FBBF24", "rgba(251,191,36,0.16)", "02"), ("補救", "c-bl", "#082F49", "#38BDF8", "+")]
    for key, cls, fg, bg, no in spec:
        cards.append(f"""
<div class="card {cls} box" style="padding:32px 34px; display:grid; grid-template-columns: 1fr 120px; gap:24px; align-items:center;">
  <div>
    <div style="display:flex; align-items:center; gap:16px; margin-bottom:12px;">
      <span class="num-badge t" style="color:{fg}; background:{bg};">{no}</span>
      <span class="t" style="font-size:32px; font-weight:700; color:#F8FAFC;">{esc(s.r(key + '標題'))}</span>
    </div>
    <div class="t" style="font-size:25px; color:#CBD5E1; line-height:1.6;">{esc(s.r(key + '內文'))}</div>
  </div>
  <div class="deco">{ICONS[no]}</div>
</div>""")
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:24px;">{''.join(cards[:2])}</div>
<div style="display:flex; flex-direction:column; gap:10px;">{cards[2]}</div>"""
    glows = '<div class="glow g-am" style="top:60px; right:-240px;"></div><div class="glow g-bl" style="bottom:-240px; left:-220px;"></div>'
    return frame(n, total, f"04 · {s.d['label']}", "eb-am", "存一張檢查表 →", "#FBBF24", glows, main)


def slide6(s: Slide, n, total):
    steps = []
    for i, key in enumerate(("步驟一", "步驟二", "步驟三"), 1):
        steps.append(f"""
<div class="card c-em box" style="padding:30px 30px; display:flex; align-items:center; gap:24px;">
  <span class="t mono" style="font-size:40px; font-weight:700; color:#064E3B; background:#34D399; width:62px; height:62px; border-radius:16px; display:flex; align-items:center; justify-content:center; flex-shrink:0;">{i}</span>
  <span class="t" style="font-size:29px; font-weight:700; color:#F8FAFC; line-height:1.45;">{esc(s.r(key))}</span>
</div>""")
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(steps)}</div>
<div class="card c-bl box" style="padding:26px 30px; display:flex; align-items:center; gap:20px;">
  <span class="pill t" style="color:#082F49; background:#38BDF8; flex-shrink:0;">加分</span>
  <span class="t" style="font-size:26px; color:#E0F2FE; line-height:1.5;">{esc(s.r('加分'))}</span>
</div>
<div style="background:rgba(15,23,42,0.85); border:1px dashed rgba(251,191,36,0.5); border-radius:16px; padding:20px 24px; text-align:center;">
  <span class="t" style="font-size:27px; font-weight:700; color:#FDE68A;">代價：{esc(s.r('代價').replace('推論成本', '推論成本 '))}</span>
</div>"""
    glows = '<div class="glow g-em" style="top:-160px; right:-180px;"></div><div class="glow g-bl" style="bottom:-200px; left:-200px;"></div>'
    return frame(n, total, f"05 · {s.d['label']} · 檢查表", "eb-bl", "最後：3 句帶走 →", "#8391A7", glows, main)


def slide7(s: Slide, n, total):
    items = []
    for i, key in enumerate(("帶走一", "帶走二", "帶走三"), 1):
        items.append(f"""
<div class="card box" style="padding:28px 30px; display:flex; gap:22px; align-items:flex-start;">
  <span style="width:14px; height:14px; border-radius:50%; background:#34D399; flex-shrink:0; margin-top:15px;"></span>
  <span class="t" style="font-size:27px; color:#E2E8F0; line-height:1.55;">{esc(s.r(key))}</span>
</div>""")
    main = f"""
<div>
  <div class="t" style="font-size:28px; color:#94A3B8; font-weight:700; line-height:1.45;">{esc(s.d['question'])}</div>
  <div class="h2 t" style="margin-top:12px;">{marked(s.d['title'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:18px;">{''.join(items)}</div>
<div style="background:rgba(15,23,42,0.85); border:1px solid rgba(148,163,184,0.18); border-radius:18px; padding:16px 26px; display:flex; flex-direction:column; gap:4px;">
  <span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('來源'))}</span>
  <span class="t mono" style="font-size:20px; color:#6EE7B7;">{esc(s.r('連結'))}</span>
</div>
<div class="box" style="background:linear-gradient(90deg, rgba(16,185,129,0.22) 0%, rgba(56,189,248,0.18) 100%); border:1.5px solid rgba(52,211,153,0.45); border-radius:22px; padding:22px 28px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
  <div>
    <div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r('收藏標題'))}</div>
    <div class="t" style="font-size:22px; color:#E2E8F0; margin-top:4px;">{esc(s.r('收藏內文'))}</div>
  </div>
  <span class="t mono" style="font-size:22px; font-weight:700; color:#064E3B; background:#34D399; padding:12px 22px; border-radius:999px; white-space:nowrap;">SAVE ★</span>
</div>"""
    glows = '<div class="glow g-em" style="top:-180px; left:160px;"></div>'
    return frame(n, total, "06 · 30 秒複習", "", "你的評測有對調嗎？留言聊聊", "#34D399", glows, main)


ICONS = {   # 純裝飾、不帶文字的小圖示：兩張考卷（考兩次）、往下的箭頭（分數變低）、一高一矮兩條（兩種計分的差距）
    "01": '<svg width="120" height="110" viewBox="0 0 120 110"><rect x="14" y="10" width="62" height="80" rx="9" fill="none" stroke="#FBBF24" stroke-width="4"/><rect x="40" y="22" width="62" height="80" rx="9" fill="#1A2233" stroke="#FBBF24" stroke-width="4"/><path d="M54 46 H88 M54 62 H88 M54 78 H76" stroke="#FDE68A" stroke-width="4" stroke-linecap="round"/></svg>',
    "02": '<svg width="120" height="110" viewBox="0 0 120 110"><path d="M60 12 V84" stroke="#FBBF24" stroke-width="7" stroke-linecap="round"/><path d="M32 60 L60 90 L88 60" stroke="#FBBF24" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "+": '<svg width="120" height="110" viewBox="0 0 120 110"><rect x="18" y="44" width="30" height="58" rx="5" fill="#34D399"/><rect x="66" y="16" width="30" height="86" rx="5" fill="#38BDF8"/><path d="M104 16 H112 V44 H104" stroke="#E2E8F0" stroke-width="3" fill="none"/></svg>',
}

BUILDERS = [slide1, slide2, slide3, slide4, slide5, slide6, slide7]

# ---------------------------------------------------------------- 程式 B（量 DOM）

CHECK_JS = r"""
() => {
  const W = 1080, H = 1350, SAFE_X = 40, SAFE_Y = 20;
  const res = {bounds: [], box: [], overlap: [], overflow: [], font: [], widow: [], split: [], texts: []};
  const punct = /[\s，。、；：？！「」『』（）()…—\-·,.;:?!/|｜→★✓✗%]/;
  const leaves = [...document.querySelectorAll('.t')].filter(el => !el.querySelector('.t'));
  const rectsOf = el => {
    const r = document.createRange(); r.selectNodeContents(el);
    return [...r.getClientRects()].filter(x => x.width > 0.5 && x.height > 0.5);
  };
  const all = [];
  leaves.forEach((el, i) => {
    const txt = el.textContent.trim(); if (!txt) return;
    const cs = getComputedStyle(el);
    const fs = parseFloat(cs.fontSize);
    if (fs < 20) res.font.push(`${txt.slice(0,20)}: ${fs}px`);
    const rs = rectsOf(el);
    rs.forEach(r => {
      if (r.left < SAFE_X || r.right > W - SAFE_X || r.top < SAFE_Y || r.bottom > H - SAFE_Y) res.bounds.push(`${txt.slice(0,20)} @(${r.left|0},${r.top|0},${r.right|0},${r.bottom|0})`);
      all.push({i, txt, r, el});
    });
    const box = el.closest('.box');
    if (box) {
      const b = box.getBoundingClientRect();
      rs.forEach(r => { if (r.left < b.left + 2 || r.right > b.right - 2 || r.top < b.top - 3 || r.bottom > b.bottom + 3) res.box.push(`${txt.slice(0,20)} 超出卡片`); });
    }
    // 逐字取行：孤字與拆詞
    const chars = [];
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      for (let k = 0; k < node.length; k++) {
        const rg = document.createRange(); rg.setStart(node, k); rg.setEnd(node, k + 1);
        const cr = [...rg.getClientRects()].filter(x => x.width > 0);
        if (cr.length) chars.push({c: node.data[k], top: cr[0].top, h: cr[0].height});
      }
    }
    const lines = [];
    chars.forEach(ch => {
      const last = lines[lines.length - 1];
      if (last && Math.abs(ch.top - last.top) < ch.h * 0.5) last.cs.push(ch.c); else lines.push({top: ch.top, cs: [ch.c]});
    });
    const ls = lines.map(l => l.cs.join('')).filter(l => l.trim());
    if (ls.length > 1 && !el.dataset.vert) {
      const lastReal = [...ls[ls.length - 1]].filter(c => !punct.test(c)).length;
      if (lastReal < 2) res.widow.push(`${txt.slice(0,24)} → 末行「${ls[ls.length-1].trim()}」`);
      for (let k = 0; k + 1 < ls.length; k++) {
        const a = ls[k].trimEnd(), b = ls[k + 1].trimStart();
        if (/[×=+]$/.test(a) || /^[×=+]/.test(b)) res.split.push(`${txt.slice(0,24)}：算式拆行「${a.slice(-6)}／${b.slice(0,6)}」`);
        if (/[0-9A-Za-z.%]$/.test(a) && /^[0-9A-Za-z.%]/.test(b)) res.split.push(`${txt.slice(0,24)}：「${a.slice(-6)}／${b.slice(0,6)}」`);
        if (/[0-9]$/.test(a) && /^[一-鿿]/.test(b)) res.split.push(`${txt.slice(0,24)}：數字與單位拆行「${a.slice(-6)}／${b.slice(0,6)}」`);
      }
    }
    res.texts.push({txt, color: cs.color, fs, rect: rs.length ? [rs[0].left, rs[0].top, rs[0].right, rs[0].bottom] : null, lines: ls.length});
  });
  for (let a = 0; a < all.length; a++) for (let b = a + 1; b < all.length; b++) {
    if (all[a].el === all[b].el) continue;
    if (all[a].el.contains(all[b].el) || all[b].el.contains(all[a].el)) continue;
    const A = all[a].r, B = all[b].r;
    const ix = Math.min(A.right, B.right) - Math.max(A.left, B.left);
    const iy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
    if (ix > 2 && iy > 4) res.overlap.push(`「${all[a].txt.slice(0,14)}」×「${all[b].txt.slice(0,14)}」`);
  }
  document.querySelectorAll('.box, .t, .main').forEach(el => {
    if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).display !== 'inline') res.overflow.push(`${el.className}: ${el.textContent.trim().slice(0,20)}`);
  });
  const main = document.querySelector('.main');
  if (main.scrollHeight > main.clientHeight + 1) res.overflow.push(`主內容高度 ${main.scrollHeight} > ${main.clientHeight}`);
  document.querySelectorAll('.bar').forEach(b => {
    const v = parseFloat(b.dataset.value), w = b.getBoundingClientRect().width;
    if (v > 0 && Math.abs(w - v / 100 * 680) > 1) res.overflow.push(`橫條比例錯：${v}% 寬 ${w}`);
  });
  res.fontsLoaded = document.fonts.check("700 40px NotoTC") && document.fonts.check("400 40px NotoTC");
  return res;
}
"""


def lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def parse_color(s: str):
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)", s)
    return tuple(int(float(x)) for x in m.groups())


def check_contrast(png: Path, texts: list[dict]) -> list[str]:
    im = Image.open(png).convert("RGB")
    bad = []
    for t in texts:
        if not t["rect"]:
            continue
        x0, y0, x1, y1 = t["rect"]
        # 文字框外緣四角（往外 3px）的實際背景色
        pts = [(x0 - 3, y0 + 2), (x1 + 3, y0 + 2), (x0 - 3, y1 - 2), (x1 + 3, y1 - 2)]
        fg = parse_color(t["color"])
        vals = []
        for x, y in pts:
            x = min(max(int(x), 0), im.width - 1)
            y = min(max(int(y), 0), im.height - 1)
            vals.append(contrast(fg, im.getpixel((x, y))))
        worst = sorted(vals)[1]  # 四角取第二差（避開剛好壓到相鄰元素的一角）
        if worst < 4.5:
            bad.append(f"{t['txt'][:20]}：對比 {worst:.2f}")
    return bad


def alt_text(d: dict) -> str:
    parts = [re.sub(r"\[\[(.+?)\]\]", r"\1", d.get("question", "")), re.sub(r"\[\[(.+?)\]\]", r"\1", d["title"]), d.get("body", "")]
    parts += [v for _, v in d.get("rows", [])]
    if d.get("note"):
        parts.append(d["note"])
    return "。".join(p.replace("｜", "，") for p in parts if p)


def main() -> int:
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    slides = spec["slides"]
    assert len(slides) == len(BUILDERS), f"spec 有 {len(slides)} 張，腳本有 {len(BUILDERS)} 張"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    report, alts, failed = [], {}, False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for idx, (d, build) in enumerate(zip(slides, BUILDERS), start=1):
            s = Slide(d)
            body = build(s, idx, len(slides))
            unused = s.unused()
            if unused:
                raise SystemExit(f"第 {idx} 張 spec 有沒用到的 rows：{unused}")
            html_dir = PKG / "_build" / "html"
            html_dir.mkdir(parents=True, exist_ok=True)
            hp = html_dir / f"{idx:02d}.html"
            hp.write_text(f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
            page.goto(hp.as_uri(), wait_until="load")
            page.evaluate("() => document.fonts.ready")
            out_path = OUT_DIR / f"{idx:02d}.png"
            page.screenshot(path=str(out_path))
            r = page.evaluate(CHECK_JS)
            size = page.evaluate("() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]")
            items = {
                "尺寸 1080×1350、無捲動溢出": [] if size == [1080, 1350] else [f"{size}"],
                "字型已內嵌載入": [] if r["fontsLoaded"] else ["NotoTC 沒載入"],
                "文字在安全邊界內": r["bounds"],
                "文字不超出所在卡片": r["box"],
                "文字不重疊": r["overlap"],
                "元素不溢出": r["overflow"],
                "最小字級 20px": r["font"],
                "零孤字斷行（末行 ≥ 2 字）": r["widow"],
                "數字與英文詞不拆行": r["split"],
                "對比度 ≥ 4.5": check_contrast(out_path, r["texts"]),
            }
            ok = all(not v for v in items.values())
            failed |= not ok
            report.append({"slide": idx, "checks": [{"name": k, "ok": not v, "detail": v} for k, v in items.items()]})   # 與 render.py 的 checks-b.json 同格式（build_package／batch_check 讀）
            alts[f"{idx:02d}.png"] = alt_text(d)   # key 與 render.py 相同（build_package 用 "01.png" 查）
            print(f"{'PASS' if ok else 'FAIL'} {out_path.relative_to(ROOT)}")
            for k, v in items.items():
                if v:
                    print(f"   ✗ {k}: {v}")
        browser.close()
    import hashlib
    (PKG / "_build" / "checks-b.json").write_text(json.dumps({
        "renderer": "standalone/pairwise-eval-swap-order-twice/render_slides.py",
        "template_hash": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16],
        "pass": not failed, "slides": report}, ensure_ascii=False, indent=2), encoding="utf-8")
    (PKG / "_build" / "alt-text.json").write_text(json.dumps(alts, ensure_ascii=False, indent=2), encoding="utf-8")
    print("程式 B：" + ("全部通過" if not failed else "有失敗"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

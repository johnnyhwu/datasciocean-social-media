"""Dark Editorial × Bento 自訂渲染的共用核心（spec 驅動＋內建程式 B）。

系列或獨立貼文的 `render_slides.py` 只寫「每一張怎麼排」（builder 函式），其餘都在這裡：
1. 圖上每一段文字都從 `_build/spec.json` 讀（title／body／question／note／rows）；builder 用 `Slide.r()` 取 row，
   spec 裡有沒被用到的 row 直接報錯（審查文字和圖一致）。腳本只能自己寫結構文字（頁碼、翻頁提示、系列名、欄標）。
2. Playwright 先把 HTML 寫成 `_build/html/NN.html` 再 `page.goto(file://)`＋`document.fonts.ready`
   （`set_content()` 在 about:blank 下載入 file:// 字型會靜默退回系統字型）。
3. 程式 B：尺寸、內嵌字型已載入、安全邊界、文字不超出所在 `.box`、文字不重疊、元素不溢出、最小字級 20px、
   截圖像素對比度 ≥ 4.5、零孤字斷行、數字／英文詞／算式不拆行、橫條長度與數值成正比。
   寫 `_build/checks-b.json`（與 render.py 同格式）與 `_build/alt-text.json`（key 帶 `.png`）；任何一項失敗結束碼 1。
   `DSO_NO_NUMBIND=1` 關掉數字綁定，用來驗證程式 B 抓得到拆行（回歸測試 tests/test_bento.py）。

用法（在 render_slides.py 裡）：
    from bento import run, Slide, esc, marked, frame, ...
    BUILDERS = {"<concept id>": [slide1, slide2, ...]}
    if __name__ == "__main__": sys.exit(run(BUILDERS, __file__))
執行：uv run python series/<系列>/render_slides.py out/<系列>/<觀念>/_build/spec.json
"""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path
from typing import Callable

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / ".playwright-browsers"))
FONTS_DIR = ROOT / "assets" / "fonts"
FONT_REGULAR = (FONTS_DIR / "NotoSansCJKtc-Regular.otf").as_uri()
FONT_BOLD = (FONTS_DIR / "NotoSansCJKtc-Bold.otf").as_uri()
TRACK_W = 680   # 橫條軌道寬（程式 B 依 data-value／data-max 驗比例）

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
.g-vi {{ background: radial-gradient(circle, rgba(167,139,250,0.14) 0%, rgba(167,139,250,0) 68%); }}
.layer {{ position: relative; z-index: 1; }}
.main {{ flex: 1; display: flex; flex-direction: column; justify-content: space-evenly; gap: 22px; padding: 10px 0; }}
.topbar {{ display: flex; align-items: center; justify-content: space-between; gap: 20px; }}
.eyebrow {{ display: inline-flex; padding: 10px 20px; border-radius: 999px; background: rgba(16,185,129,0.12);
  border: 1px solid rgba(52,211,153,0.35); color: #6EE7B7; font-size: 21px; font-weight: 700; letter-spacing: 0.06em; }}
.eb-am {{ background: rgba(245,158,11,0.12); border-color: rgba(251,191,36,0.38); color: #FCD34D; }}
.eb-co {{ background: rgba(244,63,94,0.14); border-color: rgba(251,113,133,0.42); color: #FDA4AF; }}
.eb-bl {{ background: rgba(56,189,248,0.12); border-color: rgba(56,189,248,0.38); color: #7DD3FC; }}
.eb-vi {{ background: rgba(167,139,250,0.13); border-color: rgba(167,139,250,0.4); color: #C4B5FD; }}
.mono {{ font-family: 'SF Mono', 'Menlo', 'Monaco', monospace; }}
.page-num {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 22px; font-weight: 700; color: #8391A7; letter-spacing: 0.08em; white-space: nowrap; }}
.footer {{ display: flex; align-items: center; justify-content: space-between; gap: 20px; padding-top: 20px; border-top: 1px solid rgba(148,163,184,0.15); }}
.brand {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 23px; font-weight: 700; color: #94A3B8; white-space: nowrap; }}
.brand span {{ color: #34D399; }}
.series-tag {{ font-size: 20px; font-weight: 700; color: #8391A7; white-space: nowrap; }}
.swipe {{ font-size: 22px; font-weight: 700; color: #8391A7; white-space: nowrap; }}
.h1 {{ font-size: 74px; font-weight: 700; line-height: 1.2; letter-spacing: -0.02em; }}
.h2 {{ font-size: 56px; font-weight: 700; line-height: 1.24; letter-spacing: -0.015em; }}
.sub {{ font-size: 27px; line-height: 1.55; color: #CBD5E1; margin-top: 16px; }}
.hl {{ color: #34D399; }}
.co {{ color: #FB7185; }} .am {{ color: #FBBF24; }} .bl {{ color: #38BDF8; }} .em {{ color: #34D399; }} .vi {{ color: #A78BFA; }}
.card {{ background: rgba(19,26,38,0.92); border: 1px solid rgba(148,163,184,0.16); border-radius: 26px; padding: 26px 30px; }}
.c-em {{ background: linear-gradient(180deg, rgba(16,185,129,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(52,211,153,0.42); }}
.c-co {{ background: linear-gradient(180deg, rgba(244,63,94,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(251,113,133,0.36); }}
.c-am {{ background: linear-gradient(180deg, rgba(245,158,11,0.10) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(251,191,36,0.36); }}
.c-bl {{ background: linear-gradient(180deg, rgba(56,189,248,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(56,189,248,0.38); }}
.c-vi {{ background: linear-gradient(180deg, rgba(167,139,250,0.11) 0%, rgba(15,23,42,0.95) 100%); border: 1.5px solid rgba(167,139,250,0.4); }}
.strip {{ background: rgba(30,41,59,0.78); border-left: 5px solid #34D399; border-radius: 14px; padding: 18px 26px;
  font-size: 25px; line-height: 1.5; color: #E2E8F0; font-weight: 700; }}
.note {{ font-size: 20px; color: #94A3B8; line-height: 1.45; }}
.chip {{ display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; border-radius: 11px;
  font-family: 'SF Mono', 'Menlo', monospace; font-size: 25px; font-weight: 700; background: #1E293B; color: #F8FAFC;
  border: 1.5px solid rgba(148,163,184,0.38); }}
.chip-sm {{ width: 38px; height: 38px; font-size: 22px; border-radius: 10px; }}
.ok {{ color: #34D399; font-weight: 700; }} .ng {{ color: #FB7185; font-weight: 700; }}
.pill {{ display: inline-block; font-size: 20px; font-weight: 700; padding: 5px 14px; border-radius: 999px; white-space: nowrap; }}
.num-badge {{ font-family: 'SF Mono', 'Menlo', monospace; font-size: 24px; font-weight: 700; padding: 4px 14px; border-radius: 8px; white-space: nowrap; }}
.term {{ background: #05080F; border: 1px solid rgba(148,163,184,0.2); border-radius: 14px; padding: 16px 18px;
  font-family: 'SF Mono', 'Menlo', monospace; font-size: 21px; line-height: 1.55; color: #E2E8F0; }}
.code-chip {{ display: inline-block; font-family: 'SF Mono', 'Menlo', monospace; font-size: 20px; padding: 6px 12px; border-radius: 8px;
  background: #0B1220; border: 1px solid rgba(148,163,184,0.28); color: #CBD5E1; white-space: nowrap; }}
"""

# ---------------------------------------------------------------- spec 存取


class Slide:
    """一張投影片的 spec。`r()` 取 row 並記錄用過；render 完檢查每個 row 都被畫上去。"""

    def __init__(self, d: dict, spec: dict | None = None, series: dict | None = None):
        self.d = d
        self.spec = spec or {}
        self.series = series
        self.rows = {k: v for k, v in d.get("rows", [])}
        if len(self.rows) != len(d.get("rows", [])):
            raise SystemExit(f"rows 有重複的鍵：{[k for k, _ in d.get('rows', [])]}")
        self.used: set[str] = set()

    def r(self, key: str) -> str:
        if key not in self.rows:
            raise SystemExit(f"spec 少了 row「{key}」（slide 標題：{self.d.get('title', '')[:20]}）")
        self.used.add(key)
        return self.rows[key]

    def has(self, key: str) -> bool:
        return key in self.rows

    def parts(self, key: str) -> list[str]:
        return [p.strip() for p in self.r(key).split("｜")]

    def keys(self, prefix: str) -> list[str]:
        """依 spec 順序列出以 prefix 開頭的 row 鍵（例如「步驟」→ 步驟一、步驟二…）。"""
        return [k for k in self.rows if k.startswith(prefix)]

    def unused(self) -> list[str]:
        return [k for k in self.rows if k not in self.used]


def esc(s: str) -> str:
    """跳脫 HTML，並把數字與單位、算式兩側的空白換成不斷行空格（同 render.py 的 bind_nums）。"""
    if os.environ.get("DSO_NO_NUMBIND") == "1":
        return html.escape(s, quote=False)
    s = re.sub(r"(?<=[0-9%]) (?=[一-鿿])|(?<=[一-鿿]) (?=[0-9])", " ", s)
    s = re.sub(r"(?<=[\u4e00-\u9fff]) (?=[+−-][0-9])", "\u00a0", s)
    s = re.sub(r"(?<=[\u4e00-\u9fff]) (?=→)", "\u00a0", s)   # 「起來 → Bash」：箭頭跟著前一個字   # 「與 +0.1 pp」：正負號跟著數字
    s = re.sub(r"(?<=[A-Za-z0-9.]) (?=[A-Za-z][a-z])", "\u00a0", s)   # 英文詞組（typed tools、Claude Opus 5）不拆行
    s = re.sub(r"(?<=[0-9%a-z]) (?=[×=+/→−-])|(?<=[×=+/→−]) (?=[0-9A-Za-z$])", " ", s)
    s = html.escape(s, quote=False)
    # 連字號詞（APEX-Agents、Opus-4.8、GPT-5.6）不在連字號處斷行
    return re.sub(r"(?<![\w-])([A-Za-z][A-Za-z0-9.]*(?:-[A-Za-z0-9.]+)+)", r'<span style="white-space:nowrap">\1</span>', s)


def plain(s: str) -> str:
    return re.sub(r"\[\[(.+?)\]\]", r"\1", s)


def marked(s: str, cls: str = "hl") -> str:
    """[[x]] → 高亮（cls 決定語意色：hl/em 綠、co 珊瑚、am 琥珀、bl 藍）；`\\n` → 換行。"""
    out, pos = [], 0
    for m in re.finditer(r"\[\[(.+?)\]\]", s):
        seg = esc(s[pos:m.start()])
        if seg.endswith(" ") and re.match(r"[0-9]", m.group(1)) and os.environ.get("DSO_NO_NUMBIND") != "1":
            seg = seg[:-1] + "\u00a0"   # 「只有 [[59.7%]]」：中文與高亮數字之間也不拆行
        out.append(seg)
        out.append(f'<span class="{cls}" style="white-space:nowrap;">{esc(m.group(1))}</span>')
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out).replace("\n", "<br/>")


def frame(n: int, total: int, eyebrow: str, eb_cls: str, swipe: str, swipe_color: str, glows: str, main: str,
          series_name: str | None = None) -> str:
    tag = f'<div class="series-tag"><span class="t">{esc(series_name)}</span></div>' if series_name else ""
    return f"""
<div class="slide">
  {glows}
  <div class="topbar layer">
    <div class="eyebrow {eb_cls}"><span class="t">{esc(eyebrow)}</span></div>
    <div class="page-num"><span class="t">{n:02d} / {total:02d}</span></div>
  </div>
  <div class="main layer">{main}</div>
  <div class="footer layer">
    <div style="display:flex; align-items:center; gap:18px;"><div class="brand"><span class="t"><span>@</span>datasciocean</span></div>{tag}</div>
    <div class="swipe" style="color:{swipe_color};"><span class="t">{esc(swipe)}</span></div>
  </div>
</div>"""


def glow(cls: str, pos: str) -> str:
    return f'<div class="glow {cls}" style="{pos}"></div>'


# ---------------------------------------------------------------- 常用模組（builder 組合用）


def heading(s: Slide, size: str = "h2", hl: str = "hl", body: bool = True, sub_style: str = "") -> str:
    b = f'<div class="sub t" style="{sub_style}">{esc(s.d["body"])}</div>' if body and s.d.get("body") else ""
    return f'<div><div class="{size} t">{marked(s.d["title"], hl)}</div>{b}</div>'


def note(s: Slide) -> str:
    s._note_used = True
    return f'<div class="note t">{esc(s.d["note"])}</div>' if s.d.get("note") else ""


def strip(text: str, color: str = "#34D399", size: int = 25) -> str:
    return f'<div class="strip t" style="border-left-color:{color}; font-size:{size}px;">{esc(text)}</div>'


COLORS = {   # 語意色：(卡片 class, 主色, 淺字色, 深底字色)
    "em": ("c-em", "#34D399", "#A7F3D0", "#064E3B"),
    "co": ("c-co", "#FB7185", "#FECDD3", "#4C0519"),
    "am": ("c-am", "#FBBF24", "#FDE68A", "#451A03"),
    "bl": ("c-bl", "#38BDF8", "#BAE6FD", "#082F49"),
    "vi": ("c-vi", "#A78BFA", "#DDD6FE", "#2E1065"),
    "sl": ("", "#CBD5E1", "#E2E8F0", "#0F172A"),
}


def badge_card(badge: str, title: str, body: str, tone: str = "sl", title_size: int = 30, body_size: int = 24,
               icon: str = "", pad: str = "28px 32px") -> str:
    cls, main_c, light_c, dark_c = COLORS[tone]
    ic = f'<div class="deco" style="flex-shrink:0;">{icon}</div>' if icon else ""
    b = f'<div class="t" style="font-size:{body_size}px; color:#CBD5E1; line-height:1.6; margin-top:10px;">{esc(body)}</div>' if body else ""
    bd = f'<span class="num-badge t" style="color:{dark_c}; background:{main_c};">{esc(badge)}</span>' if badge else ""
    return f"""
<div class="card {cls} box" style="padding:{pad}; display:flex; gap:24px; align-items:center;">
  <div style="flex:1;">
    <div style="display:flex; align-items:center; gap:16px;">{bd}<span class="t" style="font-size:{title_size}px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(title)}</span></div>
    {b}
  </div>{ic}
</div>"""


def paired_bars(groups: list[tuple[str, list[tuple[str, float, str]]]], legend: list[tuple[str, str]],
                axis_max: float, ticks: list[float], unit: str = "", name_size: int = 26) -> str:
    """成對橫條圖：groups = [(名稱, [(標籤字串, 數值, 色), …])]；軸從 0 起，長度與數值成正比（程式 B 驗）。"""
    out = []
    for name, bars in groups:
        rows = ""
        for label, val, color in bars:
            w = val / axis_max * TRACK_W
            rows += f"""
<div class="bar-track" style="position:relative; width:{TRACK_W}px; height:46px;">
  <div class="bar" data-value="{val}" data-max="{axis_max}" style="position:absolute; left:0; top:7px; height:32px; width:{w:.1f}px; background:{color}; border-radius:7px; min-width:{0 if val else 4}px;"></div>
  <span class="t mono" style="position:absolute; left:{w + 14:.1f}px; top:4px; font-size:26px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span>
</div>"""
        out.append(f'<div style="display:flex; flex-direction:column; gap:4px;"><div class="t" style="font-size:{name_size}px; font-weight:700; color:#F8FAFC;">{esc(name)}</div>{rows}</div>')
    lg = "".join(f'<span class="t"><span style="display:inline-block;width:14px;height:14px;background:{c};border-radius:3px;margin-right:8px;"></span>{esc(t)}</span>' for t, c in legend)
    tk = "".join(f'<div style="position:absolute; left:{v / axis_max * TRACK_W:.1f}px; top:0; transform:translateX(-50%);"><span class="t mono" style="font-size:20px; color:#94A3B8; white-space:nowrap;">{(f'{v:,.0f}' if v >= 1000 else f'{v:g}')}{unit}</span></div>' for v in ticks)
    return f"""
<div class="card box" style="padding:24px 30px 18px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; gap:26px; flex-wrap:wrap; font-size:20px; color:#CBD5E1;">{lg}</div>
  {''.join(out)}
  <div style="position:relative; width:{TRACK_W}px; height:28px; border-top:1px solid rgba(148,163,184,0.3); margin-top:2px; padding-top:4px;">{tk}</div>
</div>"""


def takeaway(s: Slide, n: int, total: int, swipe: str, series_name: str | None = None, hl: str = "hl") -> str:
    """帶走張：question、title、rows「帶走一/二/三」＝「粗體結論｜一行證據」、來源、連結、收藏標題、收藏內文。"""
    items = []
    for i, key in enumerate(s.keys("帶走"), 1):
        lead, ev = s.parts(key)
        items.append(f"""
<div class="card box" style="padding:24px 30px; display:flex; gap:22px; align-items:flex-start;">
  <span class="t mono" style="font-size:30px; font-weight:700; color:#34D399; flex-shrink:0; line-height:1.3;">{i:02d}</span>
  <div><div class="t" style="font-size:29px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.5; margin-top:6px;">{esc(ev)}</div></div>
</div>""")
    q = f'<div class="t" style="font-size:28px; color:#94A3B8; font-weight:700; line-height:1.45;">{esc(s.d["question"])}</div>' if s.d.get("question") else ""
    main = f"""
<div>{q}<div class="h2 t" style="margin-top:12px;">{marked(s.d['title'], hl)}</div></div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(items)}</div>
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
    return frame(n, total, s.d.get("label") or "30 秒複習", "", swipe, "#34D399", glow("g-em", "top:-180px; left:160px;"), main, series_name)


def recap(s: Slide, n: int, total: int, swipe: str = "這一則開始 →") -> str:
    """前情提要（系列第 2 則以後）：標題與細節全由系列檔的 planned_title＋summary 填（結構，build_package 輸出給審查者）。"""
    members = s.series["members"]
    cur = s.d["current"]
    idx = [m["concept"] for m in members].index(cur)
    rows = []
    for k, m in enumerate(members[: idx + 1], 1):
        here = m["concept"] == cur
        rows.append(f"""
<div class="card {'c-em' if here else ''} box" style="padding:24px 28px; display:flex; gap:22px; align-items:flex-start; {'box-shadow:0 0 40px rgba(16,185,129,0.14);' if here else ''}">
  <span class="t mono" style="font-size:24px; font-weight:700; color:{'#064E3B' if here else '#CBD5E1'}; background:{'#34D399' if here else '#1E293B'}; padding:6px 14px; border-radius:10px; flex-shrink:0; white-space:nowrap;">第 {k} 則</span>
  <div><div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(m['planned_title'])}</div>
  <div class="t" style="font-size:22px; color:{'#A7F3D0' if here else '#94A3B8'}; line-height:1.5; margin-top:6px;">{esc(m['summary'])}</div></div>
</div>""")
    dots = "".join(
        f'<div style="display:flex; flex-direction:column; align-items:center; gap:8px; flex:1;"><span style="width:26px; height:26px; border-radius:50%; '
        f'background:{"#34D399" if k == idx else ("#64748B" if k < idx else "transparent")}; border:3px solid {"#34D399" if k <= idx else "#475569"};"></span>'
        f'<span class="t mono" style="font-size:20px; color:{"#34D399" if k == idx else "#94A3B8"}; white-space:nowrap;">{k + 1:02d}</span></div>'
        for k in range(len(members)))
    main = f"""
<div><div class="h2 t">{marked(s.d['title'])}</div></div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(rows)}</div>
<div class="card box" style="padding:22px 30px; position:relative;">
  <div style="position:absolute; left:80px; right:80px; top:34px; height:3px; background:rgba(148,163,184,0.3);"></div>
  <div style="display:flex; position:relative;">{dots}</div>
</div>"""
    return frame(n, total, "前情提要", "", swipe, "#8391A7", glow("g-em", "top:-200px; right:-200px;"), main, s.series["name"])


# ---------------------------------------------------------------- 程式 B（量 DOM）

CHECK_JS = r"""
() => {
  const W = 1080, H = 1350, SAFE_X = 40, SAFE_Y = 20, TRACK = %TRACK%;
  const res = {bounds: [], box: [], overlap: [], overflow: [], font: [], widow: [], split: [], texts: []};
  const punct = /[\s，。、；：？！「」『』（）()…—\-·,.;:?!/|｜→★✓✗%]/;
  const leaves = [...document.querySelectorAll('.t')].filter(el => !el.querySelector('.t'));
  const rectsOf = el => { const r = document.createRange(); r.selectNodeContents(el); return [...r.getClientRects()].filter(x => x.width > 0.5 && x.height > 0.5); };
  const all = [];
  leaves.forEach((el, i) => {
    const txt = el.textContent.trim(); if (!txt) return;
    const cs = getComputedStyle(el); const fs = parseFloat(cs.fontSize);
    if (fs < 20) res.font.push(`${txt.slice(0,20)}: ${fs}px`);
    const rs = rectsOf(el);
    rs.forEach(r => {
      if (r.left < SAFE_X || r.right > W - SAFE_X || r.top < SAFE_Y || r.bottom > H - SAFE_Y) res.bounds.push(`${txt.slice(0,20)} @(${r.left|0},${r.top|0},${r.right|0},${r.bottom|0})`);
      all.push({i, txt, r, el});
    });
    const box = el.closest('.box');
    if (box) { const b = box.getBoundingClientRect();
      rs.forEach(r => { if (r.left < b.left + 2 || r.right > b.right - 2 || r.top < b.top - 3 || r.bottom > b.bottom + 3) res.box.push(`${txt.slice(0,20)} 超出卡片`); }); }
    const chars = []; const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let node;
    while ((node = walker.nextNode())) { for (let k = 0; k < node.length; k++) {
      const rg = document.createRange(); rg.setStart(node, k); rg.setEnd(node, k + 1);
      const cr = [...rg.getClientRects()].filter(x => x.width > 0); if (cr.length) chars.push({c: node.data[k], top: cr[0].top, h: cr[0].height}); } }
    const lines = [];
    chars.forEach(ch => { const last = lines[lines.length - 1];
      if (last && Math.abs(ch.top - last.top) < ch.h * 0.5) last.cs.push(ch.c); else lines.push({top: ch.top, cs: [ch.c]}); });
    const ls = lines.map(l => l.cs.join('')).filter(l => l.trim());
    if (ls.length > 1) {
      const lastReal = [...ls[ls.length - 1]].filter(c => !punct.test(c)).length;
      if (lastReal < 2) res.widow.push(`${txt.slice(0,24)} → 末行「${ls[ls.length-1].trim()}」`);
      for (let k = 0; k + 1 < ls.length; k++) {
        const a = ls[k].trimEnd(), b = ls[k + 1].trimStart();
        if (/[×=+→]$/.test(a) || /^[×=+→]/.test(b)) res.split.push(`${txt.slice(0,24)}：算式拆行「${a.slice(-6)}／${b.slice(0,6)}」`);
        if (/[0-9A-Za-z.%]$/.test(a) && /^[0-9A-Za-z.%]/.test(b)) res.split.push(`${txt.slice(0,24)}：「${a.slice(-6)}／${b.slice(0,6)}」`);
        if (/[0-9]$/.test(a) && /^[一-鿿]/.test(b)) res.split.push(`${txt.slice(0,24)}：數字與單位拆行「${a.slice(-6)}／${b.slice(0,6)}」`);
        if (/[一-鿿]$/.test(a) && /^[0-9]/.test(b)) res.split.push(`${txt.slice(0,24)}：中文與數字拆行「${a.slice(-6)}／${b.slice(0,6)}」`);
      }
    }
    res.texts.push({txt, color: cs.color, fs, rect: rs.length ? [rs[0].left, rs[0].top, rs[0].right, rs[0].bottom] : null, lines: ls.length});
  });
  for (let a = 0; a < all.length; a++) for (let b = a + 1; b < all.length; b++) {
    if (all[a].el === all[b].el) continue;
    if (all[a].el.contains(all[b].el) || all[b].el.contains(all[a].el)) continue;
    const A = all[a].r, B = all[b].r;
    const ix = Math.min(A.right, B.right) - Math.max(A.left, B.left), iy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
    if (ix > 2 && iy > 4) res.overlap.push(`「${all[a].txt.slice(0,14)}」×「${all[b].txt.slice(0,14)}」`);
  }
  document.querySelectorAll('.box, .t, .main').forEach(el => {
    if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).display !== 'inline') res.overflow.push(`${el.className}: ${el.textContent.trim().slice(0,20)}`);
  });
  const main = document.querySelector('.main');
  if (main.scrollHeight > main.clientHeight + 1) res.overflow.push(`主內容高度 ${main.scrollHeight} > ${main.clientHeight}`);
  document.querySelectorAll('.bar').forEach(b => {
    const v = parseFloat(b.dataset.value), mx = parseFloat(b.dataset.max || 100), w = b.getBoundingClientRect().width;
    if (v > 0 && Math.abs(w - v / mx * TRACK) > 1) res.overflow.push(`橫條比例錯：${v}/${mx} 寬 ${w}`);
  });
  res.fontsLoaded = document.fonts.check("700 40px NotoTC") && document.fonts.check("400 40px NotoTC");
  return res;
}
""".replace("%TRACK%", str(TRACK_W))


def _lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _parse_color(s: str):
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)", s)
    return tuple(int(float(x)) for x in m.groups())


def check_contrast(png: Path, texts: list[dict]) -> list[str]:
    im = Image.open(png).convert("RGB")
    bad = []
    for t in texts:
        if not t["rect"]:
            continue
        x0, y0, x1, y1 = t["rect"]
        pts = [(x0 - 3, y0 + 2), (x1 + 3, y0 + 2), (x0 - 3, y1 - 2), (x1 + 3, y1 - 2)]   # 文字框外緣四角的實際背景
        fg = _parse_color(t["color"])
        vals = [contrast(fg, im.getpixel((min(max(int(x), 0), im.width - 1), min(max(int(y), 0), im.height - 1)))) for x, y in pts]
        worst = sorted(vals)[1]   # 第二差（避開剛好壓到相鄰元素的一角）
        if worst < 4.5:
            bad.append(f"{t['txt'][:20]}：對比 {worst:.2f}")
    return bad


def alt_text(d: dict, series: dict | None = None) -> str:
    if d.get("layout") == "recap" and series:
        ms = series["members"]
        idx = [m["concept"] for m in ms].index(d["current"])
        return plain(d["title"]) + "。" + "；".join(f"第 {k} 則「{m['planned_title']}」：{m['summary']}" for k, m in enumerate(ms[: idx + 1], 1))
    parts = [plain(d.get("question", "")), plain(d.get("title", "")), d.get("body", "")]
    parts += [v for _, v in d.get("rows", [])]
    if d.get("note"):
        parts.append(d["note"])
    return "。".join(p.replace("｜", "，").replace("\n", "") for p in parts if p)


def load_series(sid: str | None) -> dict | None:
    if not sid:
        return None
    t = (ROOT / "series" / sid / "series.md").read_text(encoding="utf-8")
    return yaml.safe_load(t.split("---")[1])


def run(builders: dict[str, list[Callable]], script: str, css: str = "") -> int:
    from playwright.sync_api import sync_playwright

    if len(sys.argv) < 2:
        raise SystemExit("用法：render_slides.py <spec.json>")
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    series = load_series(spec.get("series"))
    bld = spec_path.parent
    pkg = bld.parent
    out_dir = pkg / "ig"
    fns = builders[spec["concept"]]
    slides = spec["slides"]
    if len(slides) != len(fns):
        raise SystemExit(f"spec 有 {len(slides)} 張，腳本有 {len(fns)} 張")
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.png"):
        if int(old.stem) > len(slides):
            old.unlink()
    html_dir = bld / "html"
    html_dir.mkdir(parents=True, exist_ok=True)
    report, alts, failed = [], {}, False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for idx, (d, build) in enumerate(zip(slides, fns), start=1):
            s = Slide(d, spec, series)
            body = build(s, idx, len(slides))
            if s.unused():
                raise SystemExit(f"第 {idx} 張 spec 有沒用到的 rows：{s.unused()}")
            if s.d.get("note") and not getattr(s, "_note_used", False):
                raise SystemExit(f"第 {idx} 張 spec 有 note，版型卻沒畫出來（要呼叫 note(s)）")
            hp = html_dir / f"{idx:02d}.html"
            hp.write_text(f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><style>{BASE_CSS}{css}</style></head><body>{body}</body></html>', encoding="utf-8")
            page.goto(hp.as_uri(), wait_until="load")
            page.evaluate("() => document.fonts.ready")
            out_path = out_dir / f"{idx:02d}.png"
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
                "數字、英文詞與算式不拆行": r["split"],
                "對比度 ≥ 4.5": check_contrast(out_path, r["texts"]),
            }
            ok = all(not v for v in items.values())
            failed |= not ok
            report.append({"slide": idx, "checks": [{"name": k, "ok": not v, "detail": v} for k, v in items.items()]})
            alts[f"{idx:02d}.png"] = alt_text(d, series)
            shown = out_path.relative_to(ROOT) if out_path.is_relative_to(ROOT) else out_path
            print(f"{'PASS' if ok else 'FAIL'} {shown}")
            for k, v in items.items():
                if v:
                    print(f"   ✗ {k}: {v}")
        browser.close()
    h = hashlib.sha256(Path(__file__).read_bytes() + Path(script).read_bytes()).hexdigest()[:16]
    (bld / "checks-b.json").write_text(json.dumps({
        "renderer": str(Path(script).resolve().relative_to(ROOT)), "template_hash": h,
        "pass": not failed, "slides": report}, ensure_ascii=False, indent=2), encoding="utf-8")
    (bld / "alt-text.json").write_text(json.dumps(alts, ensure_ascii=False, indent=2), encoding="utf-8")
    print("程式 B：" + ("全部通過" if not failed else "有失敗"))
    return 1 if failed else 0

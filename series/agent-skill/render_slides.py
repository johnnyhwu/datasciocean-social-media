"""系列「Agent Skill 實測」（agent-skill）的版型：Dark Playbook Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。
語意色（philosophy.md）：綠＝治得好、贏、正解；珊瑚＝治不好、輸、選不準；藍灰＝什麼經驗都不給的基準；藍＝中性對照；琥珀＝冷靜濾鏡、示意。
cover、checklist、stack、bars、versus、filters、take 沿用 series/active-saddler/render_slides.py；
這個系列新增 pairs（同一批對象前後兩條）、gantt（服務時間軸，示意）、wins（勝負格）、interval（以 0 為中線的差距範圍）、
wall（Skill 庫格牆），bars 多一個選用的「點陣」。
row 鍵的第一個字決定色調（「壞」珊瑚、「好」綠、「藍」藍、「註」琥珀、「紫」紫），只影響顏色、不上圖。
用法：uv run python series/agent-skill/render_slides.py out/agent-skill/<觀念>/_build/spec.json
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
import bento  # noqa: E402
from bento import (COLORS, TRACK_W, Slide, frame, glow, heading, marked, note,  # noqa: E402
                   run, strip, takeaway)

_esc0 = bento.esc


def esc(s: str) -> str:
    """bento.esc 之外，再把「Opus 5.5」「GPT-5.6 Luna」這類英文名與版本號綁在一起不拆行。"""
    import os
    if os.environ.get("DSO_NO_NUMBIND") != "1":
        s = re.sub(r"(?<=[A-Za-z]) (?=[0-9])", "\u00a0", s)
    return _esc0(s)


bento.esc = esc   # heading()、takeaway() 等共用模組也用這版

CSS = """
.node { background: rgba(19,26,38,0.95); border: 1.5px solid rgba(148,163,184,0.28); border-radius: 16px; padding: 14px 18px; }
.row { display:flex; align-items:center; gap:14px; }
.tag { display:inline-block; font-size: 20px; font-weight: 700; padding: 5px 14px; border-radius: 999px; white-space: nowrap; }
"""

SW = "#8391A7"
TONE_BY_HEAD = {"壞": "co", "好": "em", "藍": "bl", "註": "am", "紫": "vi"}
STRIP_COLOR = {"co": "#FB7185", "em": "#34D399", "bl": "#38BDF8", "am": "#FBBF24", "vi": "#A78BFA"}


def tone_of(key: str, default: str = "bl") -> str:
    return TONE_BY_HEAD.get(key[:1], default)


def num_of(text: str) -> float:
    """從顯示文字取第一個數字（「24.1 倍」→ 24.1、「33.5K」→ 33500、「78,000」→ 78000）。"""
    m = re.search(r"([0-9][0-9,]*\.?[0-9]*)\s*([Kk])?", text)
    if not m:
        raise SystemExit(f"找不到數字：{text}")
    v = float(m.group(1).replace(",", ""))
    return v * 1000 if m.group(2) else v


def lead_sub(text: str, lead_size=26, sub_size=21, lead_col="#F8FAFC", sub_col="#CBD5E1", align="left", gap=4) -> str:
    ps = [p.strip() for p in text.split("｜")]
    sub = "".join(f'<div class="t" style="font-size:{sub_size}px; color:{sub_col}; line-height:1.45; margin-top:{gap}px;">{esc(p)}</div>' for p in ps[1:])
    return f'<div style="text-align:{align};"><div class="t" style="font-size:{lead_size}px; font-weight:700; color:{lead_col}; line-height:1.35;">{esc(ps[0])}</div>{sub}</div>'


def soft_tag(text: str, tone: str) -> str:
    _, main_c, light_c, _ = COLORS[tone]
    return f'<span class="tag t" style="color:{light_c}; background:rgba(15,23,42,0.85); border:1.5px solid {main_c};">{esc(text)}</span>'


def so_what(s: Slide, default_tone: str = "em", size: int = 24) -> str:
    out = ""
    for k in ("所以呢", "結論"):
        if s.has(k):
            out += strip(s.r(k), STRIP_COLOR[default_tone], size)
    return out


def swipe(s: Slide, n: int) -> str:
    return SWIPES.get(s.spec.get("concept"), {}).get(n, "繼續看 →")


# ================================================================ 封面：兩張帳單對決


def cover(s: Slide, n, total):
    vmax = max(num_of(s.r("左大字")), num_of(s.r("右大字")))
    show_meter = s.spec.get("concept") in COVER_METER

    def card(side: str, tone: str, glow_css: str = "") -> str:
        cls, mc, lc, dc = COLORS[tone]
        v = num_of(s.r(side + "大字"))
        meter = "" if not show_meter else (f'<div style="width:100%; height:26px; border-radius:8px; background:rgba(148,163,184,0.14); overflow:hidden;">'
                 f'<div style="width:{max(v / vmax * 100, 3):.1f}%; height:100%; background:{mc}; border-radius:8px;"></div></div>')
        extra = "".join(
            f'<div class="t" style="font-size:25px; color:#CBD5E1; line-height:1.45;">{esc(s.r(k))}</div>' for k in s.keys(side + "說明"))
        return f"""
<div class="card {cls} box" style="padding:28px 26px; display:flex; flex-direction:column; gap:14px; {glow_css}">
  <span class="tag t" style="color:{dc}; background:{mc}; align-self:flex-start;">{esc(s.r(side + '標題'))}</span>
  <div class="t mono" style="font-size:60px; font-weight:700; color:{lc}; line-height:1.15; white-space:nowrap;">{esc(s.r(side + '大字'))}</div>
  {meter}
  <div class="t" style="font-size:27px; color:{lc}; font-weight:700; line-height:1.4;">{esc(s.r(side + '單位'))}</div>
  {extra}
</div>"""
    lt, rt = COVER_TONES.get(s.spec.get("concept"), ("co", "em"))
    bottom = ""
    if s.has("底註"):
        bottom = strip(s.r("底註"), "#FBBF24", 24)
    main = f"""
<div>
  <div class="h1 t" style="font-size:72px;">{marked(s.d['title'], COVER_HL.get(s.spec.get('concept'), 'co'))}</div>
  <div class="sub t" style="font-size:26px;">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{card('左', lt)}{card('右', rt, 'box-shadow:0 0 50px rgba(16,185,129,0.12);')}</div>
{bottom}"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-co", swipe(s, n), "#FDA4AF", glows, main)


COVER_TONES: dict = {}
COVER_HL: dict = {}   # 封面主標高亮色（語意色：省下來的＝em、吃虧的＝co）
COVER_METER: set = set()


# ================================================================ 第 2 張：可收藏清單


def check_box(color="#34D399", size=34) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 34 34" style="flex-shrink:0;"><rect x="2" y="2" width="30" height="30" rx="8" fill="rgba(6,78,59,0.55)" stroke="{color}" stroke-width="3"/>'
            f'<path d="M9 17 L15 23 L25 11" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def checklist(s: Slide, n, total):
    """rows「清單一…」＝「動作｜一句說明｜標籤（可省）」；可選「所以呢」。"""
    items = ""
    for k in s.keys("清單"):
        ps = s.parts(k)
        tg = soft_tag(ps[2], "am") if len(ps) > 2 else ""
        items += f"""
<div class="card box" style="padding:20px 26px; display:flex; gap:20px; align-items:flex-start;">
  <div style="padding-top:2px;">{check_box()}</div>
  <div style="flex:1;"><div style="display:flex; align-items:center; justify-content:space-between; gap:12px;"><span class="t" style="font-size:30px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(ps[0])}</span>{tg}</div>
  <div class="t" style="font-size:24px; color:#CBD5E1; line-height:1.45; margin-top:6px;">{esc(ps[1])}</div></div>
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:11px;">{items}</div>
{so_what(s, 'em')}"""
    return frame(n, total, s.d["label"], "eb-am", swipe(s, n), SW, glow("g-em", "top:-240px; right:-240px;"), main, s.series["name"])


# ================================================================ 卡片堆疊（事故卡、機制卡）


def stack(s: Slide, n, total):
    """rows「壞…／好…／藍…／註…／紫…」＝「標題｜說明」或「大字｜標題｜說明」；可選「所以呢」、note。"""
    cards = ""
    for k in s.rows:
        if k in ("所以呢", "結論"):
            continue
        tone = tone_of(k)
        cls, mc, lc, dc = COLORS[tone]
        ps = s.parts(k)
        if len(ps) == 3:
            big, lead, sub = ps
            cards += f"""
<div class="card {cls} box" style="padding:22px 26px; display:grid; grid-template-columns: 250px 1fr; gap:18px; align-items:center;">
  <div class="t mono" style="font-size:34px; font-weight:700; color:{mc}; line-height:1.15;">{esc(big)}</div>
  {lead_sub(lead + '｜' + sub, 29, 24, lc, '#CBD5E1')}
</div>"""
        else:
            cards += f'<div class="card {cls} box" style="padding:22px 26px;">{lead_sub("｜".join(ps), 29, 24, lc, "#CBD5E1")}</div>'
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "co")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{cards}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; right:-240px;"), main, s.series["name"])


HEAD_TONES: dict = {}
STRIP_TONES: dict = {}


def cell(on: bool, size: int = 44, mark: bool = True) -> str:
    c, bg = ("#34D399", "rgba(16,185,129,0.24)") if on else ("#FB7185", "rgba(244,63,94,0.2)")
    d = "M9 17 L15 23 L25 11" if on else "M11 11 L23 23 M23 11 L11 23"
    ic = f'<path d="{d}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if mark else ""
    return f'<svg width="{size}" height="{size}" viewBox="0 0 34 34" style="flex-shrink:0; display:block;"><rect x="1.5" y="1.5" width="31" height="31" rx="7" fill="{bg}" stroke="{c}" stroke-width="2"/>{ic}</svg>'


def dot_grid(s: Slide) -> str:
    """選用 row「點陣」＝「亮格數／總格數｜說明」（例如「24 / 30｜…」）：畫總格數個小格，前面亮格數個是綠的。"""
    if not s.has("點陣"):
        return ""
    label, desc = s.parts("點陣")
    on, tot = (int(x) for x in re.findall(r"[0-9]+", label)[:2])
    cells = "".join(cell(i < on, 38) for i in range(tot))
    return f"""
<div class="card box" style="padding:22px 30px; display:grid; grid-template-columns:440px 1fr; gap:26px; align-items:center;">
  <div style="display:grid; grid-template-columns:repeat(10, 38px); gap:6px;">{cells}</div>
  <div><div class="t mono" style="font-size:44px; font-weight:700; color:#34D399; line-height:1.2;">{esc(label)}</div>
  <div class="t" style="font-size:22px; color:#E2E8F0; line-height:1.45; margin-top:6px;">{esc(desc)}</div></div>
</div>"""


# ================================================================ 橫條圖（倍率、次數、組數）


def bars(s: Slide, n, total):
    """rows「條…」＝「名稱｜小字｜顯示數字」（數值取顯示數字的第一個數）；可選「滿格」（軸的滿格，顯示在圖下）、「所以呢」、note。
    第二個字決定顏色：條壞＝珊瑚、條好＝綠、其他＝藍灰。"""
    keys = s.keys("條")
    if not keys:
        raise SystemExit("bars 至少要有一條「條…」")
    vals = [num_of(s.parts(k)[-1]) for k in keys]
    mx = num_of(s.r("滿格")) if s.has("滿格") else max(vals) * 1.32
    vmap = dict(zip(keys, vals))
    rows = ""
    for k in s.rows:
        if k.startswith("組"):
            rows += f'<div class="t" style="font-size:22px; font-weight:700; color:#94A3B8; letter-spacing:0.04em; margin-top:4px; border-bottom:1px solid rgba(148,163,184,0.22); padding-bottom:6px;">{esc(s.r(k))}</div>'
            continue
        if k not in vmap:
            continue
        v = vmap[k]
        name, sub, label = s.parts(k)
        tone = TONE_BY_HEAD.get(k[1:2], "sl")
        color = {"co": "#FB7185", "em": "#34D399", "sl": "#94A3B8", "bl": "#38BDF8", "am": "#FBBF24", "vi": "#A78BFA"}[tone]
        w = v / mx * TRACK_W
        lab_left, anchor, lab_col = w + 14, "", color
        rows += f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <div class="row" style="gap:12px; align-items:baseline;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(name)}</span><span class="t" style="font-size:21px; color:#94A3B8;">{esc(sub)}</span></div>
  <div style="position:relative; width:{TRACK_W}px; height:46px;">
    <div class="bar" data-value="{v}" data-max="{mx}" style="position:absolute; left:0; top:7px; height:32px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t mono" style="position:absolute; left:{lab_left:.1f}px; top:4px; font-size:26px; font-weight:700; color:{lab_col}; white-space:nowrap; {anchor}">{esc(label)}</span>
  </div>
</div>"""
    axis = ""
    if s.has("滿格"):
        axis = f'<div class="t" style="font-size:20px; color:#94A3B8; border-top:1px solid rgba(148,163,184,0.3); padding-top:8px; width:{TRACK_W}px;">{esc(s.r("滿格"))}</div>'
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "co")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
<div class="card box" style="padding:24px 30px 20px; display:flex; flex-direction:column; gap:14px;">{rows}{axis}</div>
{dot_grid(s)}
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; left:-240px;"), main, s.series["name"])


# ================================================================ 左右對照


def versus(s: Slide, n, total):
    """rows「左標題」「左項…」「右標題」「右項…」；可選「大字」＝「數字｜說明」、「所以呢」、note。左珊瑚、右綠（可由 VS_TONES 改）。"""
    lt, rt = VS_TONES.get((s.spec.get("concept"), n), ("co", "em"))

    def col(side, tone):
        cls, mc, lc, dc = COLORS[tone]
        items = ""
        for k in s.keys(side + "項"):
            ps = s.parts(k)
            if len(ps) == 2:
                items += f'<div class="node" style="padding:12px 16px;"><div class="t" style="font-size:20px; color:#94A3B8;">{esc(ps[0])}</div><div class="t mono" style="font-size:32px; font-weight:700; color:{lc}; margin-top:2px; white-space:nowrap;">{esc(ps[1])}</div></div>'
            else:
                items += f'<div class="node" style="padding:18px 20px;"><span class="t" style="font-size:27px; color:{lc}; line-height:1.45;">{esc(ps[0])}</span></div>'
        return f"""
<div class="card {cls} box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="tag t" style="color:{dc}; background:{mc}; align-self:flex-start;">{esc(s.r(side + '標題'))}</span>
  {items}
</div>"""
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "co")
    big = ""
    if s.has("大字"):
        num, sub = s.parts("大字")
        big = f'<div class="card co box" style="padding:22px 28px; display:flex; align-items:center; gap:26px;"><span class="t mono" style="font-size:54px; font-weight:700; color:{COLORS["co"][1]}; white-space:nowrap;">{esc(num)}</span><span class="t" style="font-size:26px; color:#F8FAFC; line-height:1.45;">{esc(sub)}</span></div>'
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
{big}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px; align-items:stretch;">{col('左', lt)}{col('右', rt)}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "bottom:-240px; right:-240px;"), main, s.series["name"])


VS_TONES: dict = {}


# ================================================================ 冷靜濾鏡（編號琥珀卡）


def filters(s: Slide, n, total):
    cards = ""
    for i, k in enumerate(s.keys("濾鏡"), 1):
        lead, sub = s.parts(k)
        cards += f"""
<div class="card c-am box" style="padding:22px 26px; display:grid; grid-template-columns: 56px 1fr; gap:16px; align-items:start;">
  <span class="t mono" style="font-size:24px; font-weight:700; color:#451A03; background:#FBBF24; padding:4px 0; border-radius:8px; text-align:center;">{i:02d}</span>
  {lead_sub(lead + '｜' + sub, 29, 24, '#FDE68A', '#E2E8F0')}
</div>"""
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{cards}</div>
{so_what(s, 'am')}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", swipe(s, n), SW, glow("g-am", "bottom:-240px; left:-240px;"), main, s.series["name"])


def take(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], TAKE_HL.get(s.spec.get("concept"), "em"))


TAKE_HL: dict = {}   # 帶走張主標高亮色（語意色：治不好的＝co）


# ================================================================ 前後成對橫條


def page(s: Slide, n, total, inner: str, default_hl: str = "em", strip_default: str = "em") -> str:
    hl = HEAD_TONES.get((s.spec.get("concept"), n), default_hl)
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
{inner}
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), strip_default))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; right:-240px;"), main, s.series["name"])


def pairs(s: Slide, n, total):
    """rows「圖例」＝「灰條是什麼｜彩色條是什麼」；「組…」＝分組小標；「對好…」「對壞…」＝「名稱｜前｜後」。
    全圖同一比例尺、從 0 起（程式 B 驗）；灰＝前，彩色＝後（好綠、壞珊瑚）。"""
    keys = s.keys("對")
    mx = max(num_of(v) for k in keys for v in s.parts(k)[1:]) * 1.22
    a, b = s.parts("圖例")
    sw = lambda *cs: "".join(f'<span style="display:inline-block; width:16px; height:16px; border-radius:4px; background:{c}; margin-right:6px; vertical-align:-2px;"></span>' for c in cs)
    tones = []
    for k in keys:
        c = COLORS[TONE_BY_HEAD[k[1]]][1]
        if c not in tones:
            tones.append(c)
    rows = f'<div style="display:flex; gap:30px;"><span class="t" style="font-size:21px; color:#CBD5E1;">{sw("#94A3B8")}{esc(a)}</span><span class="t" style="font-size:21px; color:#CBD5E1;">{sw(*tones)}{esc(b)}</span></div>'
    for k in s.rows:
        if k.startswith("組"):
            rows += f'<div class="t" style="font-size:22px; font-weight:700; color:#94A3B8; margin-top:4px; border-bottom:1px solid rgba(148,163,184,0.22); padding-bottom:6px;">{esc(s.r(k))}</div>'
        if not k.startswith("對"):
            continue
        name, va, vb = s.parts(k)
        mc = COLORS[TONE_BY_HEAD[k[1]]][1]
        lines = ""
        for lab, c in ((va, "#94A3B8"), (vb, mc)):
            v = num_of(lab)
            w = v / mx * TRACK_W
            lines += f"""
<div style="position:relative; width:{TRACK_W}px; height:34px;">
  <div class="bar" data-value="{v}" data-max="{mx}" style="position:absolute; left:0; top:4px; height:26px; width:{w:.1f}px; background:{c}; border-radius:6px;"></div>
  <span class="t mono" style="position:absolute; left:{w + 14:.1f}px; top:0; font-size:24px; line-height:34px; font-weight:700; color:{c}; white-space:nowrap;">{esc(lab)}</span>
</div>"""
        rows += f'<div style="display:flex; flex-direction:column; gap:2px;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>{lines}</div>'
    return page(s, n, total, f'<div class="card box" style="padding:22px 30px; display:flex; flex-direction:column; gap:12px;">{rows}</div>')


# ================================================================ 服務時間軸（示意）

GANTT = {"上": [(0, 300), (0, 503), (503, 915)], "下": [(0, 300), (0, 503), (300, 712)]}   # 只有總長是實測值，段落長短是示意（圖註要標）
GANTT_MAX = 1000


def gantt(s: Slide, n, total):
    """rows「服務」＝三個服務名；「上標題」「上總長」「上說明」「下標題」「下總長」「下說明」；「上限」＝「說明｜毫秒」。
    上＝第三個服務等前兩個都回來；下＝第一個一回來就發動第三個。總長與上限照比例，段落長短是示意。"""
    names = s.parts("服務")
    cap_txt, cap_label = s.parts("上限")
    LW, W = 130, 740
    px = lambda v: v / GANTT_MAX * W
    cap = num_of(cap_label)
    out = ""
    for side, tone in (("上", "co"), ("下", "em")):
        cls, mc, lc, dc = COLORS[tone]
        tot = num_of(s.r(side + "總長"))
        if tot != GANTT[side][2][1]:
            raise SystemExit(f"{side}總長 {tot} 和時間軸 {GANTT[side][2][1]} 對不上")
        rows = ""
        for i, (nm, (a, b)) in enumerate(zip(names, GANTT[side])):
            col = mc if i == 2 else "#64748B"
            rows += (f'<div style="position:relative; height:42px;"><span class="t" style="position:absolute; left:0; top:4px; font-size:22px; line-height:34px; color:#E2E8F0; white-space:nowrap;">{esc(nm)}</span>'
                     f'<div style="position:absolute; left:{LW + px(a):.1f}px; top:5px; width:{px(b - a):.1f}px; height:32px; border-radius:7px; background:{col};"></div></div>')
        line = f'<div style="position:absolute; left:{LW + px(cap):.1f}px; top:-6px; bottom:-6px; border-left:3px dashed #FBBF24;"></div>'
        out += f"""
<div class="card {cls} box" style="padding:20px 30px; display:flex; flex-direction:column; gap:12px;">
  <div class="row" style="justify-content:space-between;"><span class="t" style="font-size:26px; font-weight:700; color:{lc};">{esc(s.r(side + '標題'))}</span><span class="t mono" style="font-size:32px; font-weight:700; color:{mc}; white-space:nowrap;">{esc(s.r(side + '總長'))}</span></div>
  <div style="position:relative;">{rows}{line}</div>
  <div class="t" style="font-size:22px; color:#E2E8F0; line-height:1.45;">{esc(s.r(side + '說明'))}</div>
</div>"""
    lg = f'<div class="row"><span style="display:inline-block; height:26px; border-left:3px dashed #FBBF24;"></span><span class="t" style="font-size:21px; color:#FDE68A;">{esc(cap_txt)} {esc(cap_label)}</span></div>'
    return page(s, n, total, f'<div style="display:flex; flex-direction:column; gap:16px;">{lg}{out}</div>')


# ================================================================ 勝負格


def wins(s: Slide, n, total):
    """rows「格好…」「格壞…」＝「來源組成｜小字｜結果（第一個數字＝格數）」：好＝打勾、壞＝打叉。"""
    out = ""
    for k in s.keys("格"):
        name, sub, res = s.parts(k)
        tone = TONE_BY_HEAD[k[1]]
        cls, mc, lc, dc = COLORS[tone]
        cells = "".join(cell(tone == "em", 70) for _ in range(int(num_of(res))))
        out += f"""
<div class="card {cls} box" style="padding:22px 28px; display:grid; grid-template-columns:270px 1fr; gap:20px; align-items:center;">
  {lead_sub(name + '｜' + sub, 28, 21, lc, '#CBD5E1')}
  <div style="display:flex; flex-direction:column; gap:10px;"><div style="display:flex; gap:12px;">{cells}</div>
  <span class="t" style="font-size:25px; font-weight:700; color:{mc};">{esc(res)}</span></div>
</div>"""
    return page(s, n, total, f'<div style="display:flex; flex-direction:column; gap:16px;">{out}</div>', "co")


# ================================================================ 差距範圍（以 0 為中線）


def interval(s: Slide, n, total):
    """rows「軸」＝「左端｜中線｜右端」；「距好…」「距註…」＝「名稱｜平均差距｜低 到 高｜判語」。左右同一比例尺。"""
    W, M = 860, 12.5
    x = lambda v: (v + M) / (2 * M) * W
    l, z, r = s.parts("軸")
    signed = lambda t: [float(v.replace("−", "-").replace("+", "")) for v in re.findall(r"[+−-][0-9.]+", t)]
    out = f'<div style="display:flex; justify-content:space-between; width:{W}px;"><span class="t" style="font-size:21px; color:#94A3B8;">{esc(l)}</span><span class="t" style="font-size:21px; color:#E2E8F0; font-weight:700;">{esc(z)}</span><span class="t" style="font-size:21px; color:#94A3B8;">{esc(r)}</span></div>'
    for k in s.keys("距"):
        name, avg, rng, verdict = s.parts(k)
        cls, mc, lc, dc = COLORS[TONE_BY_HEAD[k[1]]]
        a, (lo, hi) = signed(avg)[0], signed(rng)
        out += f"""
<div style="display:flex; flex-direction:column; gap:6px; width:{W}px; border-top:1px solid rgba(148,163,184,0.2); padding-top:14px;">
  <div class="row" style="justify-content:space-between;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(name)}</span><span class="tag t" style="color:{dc}; background:{mc};">{esc(verdict)}</span></div>
  <div style="position:relative; height:54px;">
    <div style="position:absolute; left:{x(0) - 1.5:.1f}px; top:0; width:3px; height:54px; background:rgba(226,232,240,0.75);"></div>
    <div style="position:absolute; left:{x(lo):.1f}px; top:16px; width:{x(hi) - x(lo):.1f}px; height:22px; border-radius:11px; background:{mc}; opacity:0.45;"></div>
    <div style="position:absolute; left:{x(a) - 13:.1f}px; top:14px; width:26px; height:26px; border-radius:50%; background:{mc}; border:3px solid #090D16;"></div>
  </div>
  <div class="row" style="gap:18px;"><span class="t mono" style="font-size:26px; font-weight:700; color:{mc}; white-space:nowrap;">{esc(avg)}</span><span class="t" style="font-size:21px; color:#CBD5E1;">{esc(rng)}</span></div>
</div>"""
    return page(s, n, total, f'<div class="card box" style="padding:22px 40px; display:flex; flex-direction:column; gap:14px;">{out}</div>', "am")


# ================================================================ Skill 庫格牆


def wall(s: Slide, n, total):
    """rows「左標題」「左數量」「左算式」「右標題」「右數量」「右算式」、「圖例」＝「正解｜干擾」：每邊畫「數量」個格子，1 格是正解。"""
    a, b = s.parts("圖例")

    def side(p, tone, hit, cols, size, gap):
        cls, mc, lc, dc = COLORS[tone]
        tot = int(num_of(s.r(p + "數量")))
        cells = "".join(f'<div style="width:{size}px; height:{size}px; border-radius:{max(size // 6, 5)}px; background:{"#34D399" if i == hit else "rgba(148,163,184,0.22)"}; border:1.5px solid {"#A7F3D0" if i == hit else "rgba(148,163,184,0.4)"};"></div>' for i in range(tot))
        return f"""
<div class="card {cls} box" style="padding:24px 26px; display:flex; flex-direction:column; gap:16px; justify-content:space-between;">
  <div class="row" style="justify-content:space-between;"><span class="tag t" style="color:{dc}; background:{mc};">{esc(s.r(p + '標題'))}</span><span class="t" style="font-size:22px; font-weight:700; color:{lc}; white-space:nowrap;">{esc(s.r(p + '數量'))}</span></div>
  <div style="height:396px; display:flex; align-items:center; justify-content:center;"><div style="display:grid; grid-template-columns:repeat({cols}, {size}px); gap:{gap}px;">{cells}</div></div>
  <div class="t mono" style="font-size:33px; font-weight:700; color:{mc}; white-space:nowrap; text-align:center;">{esc(s.r(p + '算式'))}</div>
</div>"""
    lg = "".join(f'<span class="t" style="font-size:21px; color:#CBD5E1;"><span style="display:inline-block; width:16px; height:16px; border-radius:4px; background:{c}; margin-right:8px; vertical-align:-2px;"></span>{esc(t)}</span>' for t, c in ((a, "#34D399"), (b, "#475569")))
    inner = f'<div style="display:flex; gap:30px;">{lg}</div><div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{side("左", "bl", 2, 5, 62, 10)}{side("右", "co", 46, 10, 33, 6)}</div>'
    return page(s, n, total, inner, "co")


# ================================================================ 每則的排列與細節


P1 = "agent-skill-fixes-slips-not-judgment"
P2 = "agent-skill-distill-from-successes"
P3 = "agent-skill-library-precision-vs-success"

SWIPES = {
    P1: {1: "差多少？ →", 2: "為什麼會這樣？ →", 3: "看一個例子 →", 4: "那寫「記得驗證」呢？ →", 5: "還有副作用 →",
         6: "先別急著下結論 →", 7: "那要怎麼寫？ →", 8: "三點帶走 →"},
    P2: {1: "差多少？ →", 2: "混著用行不行？ →", 3: "沒有紀錄呢？ →", 4: "平均起來呢？ →", 5: "那還值得寫嗎？ →",
         6: "先別急著照抄 →", 7: "那要怎麼寫？ →", 8: "三點帶走 →"},
    P3: {1: "放在一起比 →", 2: "為什麼掉這麼多？ →", 3: "選準就會做成？ →", 4: "哪種 Skill 容易找錯？ →", 5: "先別急著放心 →",
         6: "那要怎麼整理？ →", 7: "三點帶走 →"},
}

COVER_HL.update({P1: "co", P2: "co", P3: "co"})
COVER_TONES.update({P1: ("em", "co"), P2: ("co", "em"), P3: ("co", "em")})
TAKE_HL.update({P1: "co"})
HEAD_TONES.update({(P1, 2): "co", (P1, 3): "em", (P1, 4): "em", (P1, 5): "co", (P1, 6): "co",
                   (P2, 2): "co", (P2, 3): "co", (P2, 4): "co", (P2, 5): "am", (P2, 6): "em",
                   (P3, 2): "em", (P3, 3): "co", (P3, 4): "bl", (P3, 5): "co"})
STRIP_TONES.update({(P2, 5): "am"})
VS_TONES.update({(P1, 5): ("co", "em"), (P3, 4): ("bl", "bl")})

BUILDERS = {
    P1: [cover, pairs, bars, gantt, versus, stack, filters, checklist, take],
    P2: [cover, wins, bars, bars, interval, bars, filters, checklist, take],
    P3: [cover, pairs, wall, versus, pairs, filters, checklist, take],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

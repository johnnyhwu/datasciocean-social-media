"""系列「Agent 外殼優化：先修哪一題」（active-saddler）的版型：Dark Triage Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。版型是通用的積木，由 BUILDERS 依觀念排列。
語意色（philosophy.md）：綠＝勝出的做法、省下來的；珊瑚＝吃虧、失控、多付的錢；藍＝外殼元件、工具集、中性對照；
琥珀＝冷靜濾鏡、本站推論、示意；紫＝模型本身。
基礎積木（cover、checklist、stack、bars、versus、filters、take）沿用 series/harness-tax/render_slides.py 的寫法；
diverge、matrix、segbar、prefix 沿用 series/harness-design/render_slides.py；這個系列新增 timeline（分診時間軸：一輪一格，標回頭修或探新題），
bars 支援「組…」分組小標（同一張比兩個基準）。
row 鍵的第一個字決定色調（「壞」珊瑚、「好」綠、「藍」藍、「註」琥珀、「紫」紫），只影響顏色、不上圖。
用法：uv run python series/active-saddler/render_slides.py out/active-saddler/<觀念>/_build/spec.json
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
            f'<div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45;">{esc(s.r(k))}</div>' for k in s.keys(side + "說明"))
        return f"""
<div class="card {cls} box" style="padding:28px 26px; display:flex; flex-direction:column; gap:14px; {glow_css}">
  <span class="tag t" style="color:{dc}; background:{mc}; align-self:flex-start;">{esc(s.r(side + '標題'))}</span>
  <div class="t mono" style="font-size:54px; font-weight:700; color:{lc}; line-height:1.15; white-space:nowrap;">{esc(s.r(side + '大字'))}</div>
  {meter}
  <div class="t" style="font-size:22px; color:{lc}; font-weight:700; line-height:1.4;">{esc(s.r(side + '單位'))}</div>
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
<div class="card box" style="padding:14px 22px; display:flex; gap:18px; align-items:flex-start;">
  <div style="padding-top:2px;">{check_box()}</div>
  <div style="flex:1;"><div style="display:flex; align-items:center; justify-content:space-between; gap:12px;"><span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(ps[0])}</span>{tg}</div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(ps[1])}</div></div>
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
<div class="card {cls} box" style="padding:16px 22px; display:grid; grid-template-columns: 250px 1fr; gap:18px; align-items:center;">
  <div class="t mono" style="font-size:34px; font-weight:700; color:{mc}; line-height:1.15;">{esc(big)}</div>
  {lead_sub(lead + '｜' + sub, 25, 21, lc, '#CBD5E1')}
</div>"""
        else:
            cards += f'<div class="card {cls} box" style="padding:16px 22px;">{lead_sub("｜".join(ps), 25, 21, lc, "#CBD5E1")}</div>'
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
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; left:-240px;"), main, s.series["name"])


# ================================================================ 兩組小橫條（同頁兩種單位）


def duo(s: Slide, n, total):
    """rows「甲標題」「甲一」「甲二」「乙標題」「乙一」「乙二」：每組各自一條軸（從 0 起）。值＝「名稱｜顯示數字」。"""
    panels = ""
    for side in ("甲", "乙"):
        ks = [k for k in s.keys(side) if k != side + "標題"]
        vals = [num_of(s.parts(k)[-1]) for k in ks]
        mx = max(vals) * 1.15
        tw = 300
        rows = ""
        for i, (k, v) in enumerate(zip(ks, vals)):
            name, label = s.parts(k)
            color = "#A78BFA" if i == 0 else "#38BDF8"
            w = v / mx * tw
            rows += f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <span class="t" style="font-size:23px; font-weight:700; color:#E2E8F0;">{esc(name)}</span>
  <div style="display:flex; align-items:center; gap:12px;"><div style="width:{w:.1f}px; height:30px; border-radius:7px; background:{color}; flex-shrink:0;"></div>
  <span class="t mono" style="font-size:28px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span></div>
</div>"""
        panels += f"""
<div class="card box" style="padding:22px 24px; display:flex; flex-direction:column; gap:16px;">
  {lead_sub(s.r(side + '標題'), 25, 20, '#F8FAFC', '#94A3B8')}
  {rows}
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{panels}</div>
{so_what(s, 'vi')}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", swipe(s, n), SW, glow("g-vi", "top:-240px; right:-240px;"), main, s.series["name"])


# ================================================================ 左右對照


def versus(s: Slide, n, total):
    """rows「左標題」「左項…」「右標題」「右項…」；可選「所以呢」、note。左珊瑚、右綠（可由 VS_TONES 改）。"""
    lt, rt = VS_TONES.get((s.spec.get("concept"), n), ("co", "em"))

    def col(side, tone):
        cls, mc, lc, dc = COLORS[tone]
        items = ""
        for k in s.keys(side + "項"):
            ps = s.parts(k)
            if len(ps) == 2:
                items += f'<div class="node" style="padding:12px 16px;"><div class="t" style="font-size:20px; color:#94A3B8;">{esc(ps[0])}</div><div class="t mono" style="font-size:32px; font-weight:700; color:{lc}; margin-top:2px; white-space:nowrap;">{esc(ps[1])}</div></div>'
            else:
                items += f'<div class="node" style="padding:12px 16px;"><span class="t" style="font-size:22px; color:{lc}; line-height:1.45;">{esc(ps[0])}</span></div>'
        return f"""
<div class="card {cls} box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="tag t" style="color:{dc}; background:{mc}; align-self:flex-start;">{esc(s.r(side + '標題'))}</span>
  {items}
</div>"""
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "co")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px; align-items:stretch;">{col('左', lt)}{col('右', rt)}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "bottom:-240px; right:-240px;"), main, s.series["name"])


VS_TONES: dict = {}


# ================================================================ token 堆疊條


def stackbar(s: Slide, n, total):
    """rows「總量」＝「名稱｜總數」；「段一…」＝「名稱｜顯示數字」，最後一段顯示文字沒有數字時＝總數減前面各段；
    可選「對照」＝「名稱｜顯示數字」（另一條、同比例尺）；可選「所以呢」、note。"""
    t_name, t_label = s.parts("總量")
    tot = num_of(t_label)
    segs, used = [], 0.0
    ks = s.keys("段")
    for i, k in enumerate(ks):
        name, label = s.parts(k)
        if re.search(r"[0-9]", label):
            v = num_of(label)
        else:
            v = tot - used
        used += v
        segs.append((name, label, v))
    W = 944 - 60
    colors = ["#34D399", "#FBBF24", "#FB7185", "#38BDF8"]
    bar = ""
    legend = ""
    for (name, label, v), c in zip(segs, colors):
        w = max(v / tot * W, 6)
        bar += f'<div style="width:{w:.1f}px; height:64px; background:{c}; flex-shrink:0;"></div>'
        legend += f'<div class="row" style="gap:12px;"><span style="width:18px; height:18px; border-radius:4px; background:{c}; flex-shrink:0;"></span><span class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(name)}</span><span class="t mono" style="font-size:23px; color:{c}; margin-left:auto; white-space:nowrap;">{esc(label)}</span></div>'
    cmp = ""
    if s.has("對照"):
        c_name, c_label = s.parts("對照")
        cw = num_of(c_label) / tot * W
        cmp = f"""
<div style="display:flex; flex-direction:column; gap:8px; margin-top:6px;">
  <div class="row"><span class="t" style="font-size:23px; font-weight:700; color:#A7F3D0;">{esc(c_name)}</span><span class="t mono" style="font-size:23px; color:#34D399; margin-left:auto;">{esc(c_label)}</span></div>
  <div style="width:{cw:.1f}px; height:40px; border-radius:6px; background:#34D399;"></div>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div class="card box" style="padding:22px 30px; display:flex; flex-direction:column; gap:12px;">
  <div class="row"><span class="t" style="font-size:24px; font-weight:700; color:#FECDD3;">{esc(t_name)}</span><span class="t mono" style="font-size:24px; color:#FB7185; margin-left:auto;">{esc(t_label)}</span></div>
  <div style="display:flex; border-radius:10px; overflow:hidden; width:{W}px;">{bar}</div>
  <div style="display:flex; flex-direction:column; gap:8px;">{legend}</div>
  {cmp}
</div>
{so_what(s, 'co')}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", swipe(s, n), SW, glow("g-co", "top:-240px; right:-240px;"), main, s.series["name"])


# ================================================================ 冷靜濾鏡（編號琥珀卡）


def filters(s: Slide, n, total):
    cards = ""
    for i, k in enumerate(s.keys("濾鏡"), 1):
        lead, sub = s.parts(k)
        cards += f"""
<div class="card c-am box" style="padding:16px 22px; display:grid; grid-template-columns: 56px 1fr; gap:16px; align-items:start;">
  <span class="t mono" style="font-size:24px; font-weight:700; color:#451A03; background:#FBBF24; padding:4px 0; border-radius:8px; text-align:center;">{i:02d}</span>
  {lead_sub(lead + '｜' + sub, 25, 21, '#FDE68A', '#E2E8F0')}
</div>"""
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{cards}</div>
{so_what(s, 'am')}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", swipe(s, n), SW, glow("g-am", "bottom:-240px; left:-240px;"), main, s.series["name"])


def take(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "em")


# ================================================================ 翻轉條（以 0 為中心）


def diverge(s: Slide, n, total):
    """rows「軸」＝「左端說明｜右端說明」；「組…」＝分組小標；「條左…」「條右…」＝「名稱｜小字｜顯示數字」或「名稱｜顯示數字」
    （往左或往右長，數值取顯示數字的第一個數）；可選「所以呢」、note。左右同一比例尺，中線是 0（程式 B 依 data-max＝兩倍滿格驗比例）。"""
    lt, rt = DIV_TONES.get((s.spec.get("concept"), n), ("em", "bl"))
    keys = [k for k in s.rows if k.startswith("條")]
    mx = max(num_of(s.parts(k)[-1]) for k in keys) * 1.12
    half = TRACK_W / 2
    left_lab, right_lab = s.parts("軸")
    _, lmc, llc, _ = COLORS[lt]
    _, rmc, rlc, _ = COLORS[rt]
    rows = f"""
<div style="display:flex; justify-content:space-between; width:{TRACK_W}px; margin-left:auto; margin-right:auto;">
  <span class="t" style="font-size:22px; font-weight:700; color:{llc};">{esc(left_lab)}</span>
  <span class="t" style="font-size:22px; font-weight:700; color:{rlc};">{esc(right_lab)}</span>
</div>"""
    for k in s.rows:
        if k.startswith("組"):
            rows += f'<div class="t" style="font-size:22px; font-weight:700; color:#94A3B8; letter-spacing:0.04em; margin-top:6px; border-bottom:1px solid rgba(148,163,184,0.22); padding-bottom:6px;">{esc(s.r(k))}</div>'
            continue
        if not k.startswith("條"):
            continue
        ps = s.parts(k)
        name, label = ps[0], ps[-1]
        sub = ps[1] if len(ps) == 3 else ""
        v = num_of(label)
        left = k.startswith("條左")
        mc = lmc if left else rmc
        w = v / mx * half
        x = half - w if left else half
        subh = f'<span class="t" style="font-size:20px; color:#94A3B8;">{esc(sub)}</span>' if sub else ""
        rows += f"""
<div style="display:flex; flex-direction:column; gap:4px; width:{TRACK_W}px; margin-left:auto; margin-right:auto;">
  <div class="row" style="gap:12px; align-items:baseline; {'justify-content:flex-start;' if left else 'justify-content:flex-end;'}">
    <span class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>{subh}
    <span class="t mono" style="font-size:25px; font-weight:700; color:{mc}; white-space:nowrap;">{esc(label)}</span>
  </div>
  <div style="position:relative; width:{TRACK_W}px; height:36px;">
    <div style="position:absolute; left:{half - 1:.1f}px; top:0; width:2px; height:36px; background:rgba(226,232,240,0.55);"></div>
    <div class="bar" data-value="{v}" data-max="{mx * 2}" style="position:absolute; left:{x:.1f}px; top:5px; height:26px; width:{w:.1f}px; background:{mc}; border-radius:6px;"></div>
  </div>
</div>"""
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "em")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
<div class="card box" style="padding:22px 30px 22px; display:flex; flex-direction:column; gap:10px;">{rows}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; right:-240px;"), main, s.series["name"])


DIV_TONES: dict = {}


# ================================================================ 開關矩陣（封面與內頁共用）

MATRIX_TONES = {"救命": "em", "省錢": "em", "Bash 勝出": "em", "工具集勝出": "bl", "依任務分裂": "am", "吃虧": "co"}


def matrix_grid(s: Slide, cell_size: int = 21, tag_size: int = 22) -> str:
    """rows「欄」＝「角落標籤｜欄名一｜欄名二…」；「列…」＝「列名｜格一｜格二…」，格＝「標籤：細節」（標籤決定顏色，見 MATRIX_TONES）。"""
    heads = s.parts("欄")
    ncol = len(heads) - 1
    tmpl = f"150px repeat({ncol}, 1fr)"
    out = f'<div style="display:grid; grid-template-columns:{tmpl}; gap:12px; align-items:stretch;">'
    out += f'<div class="t" style="font-size:20px; color:#94A3B8; font-weight:700; align-self:end;">{esc(heads[0])}</div>'
    for h in heads[1:]:
        out += f'<div class="node box" style="padding:10px 12px; text-align:center; border-color:rgba(167,139,250,0.55);"><span class="t" style="font-size:23px; font-weight:700; color:#DDD6FE;">{esc(h)}</span></div>'
    for k in s.keys("列"):
        ps = s.parts(k)
        if len(ps) != ncol + 1:
            raise SystemExit(f"矩陣「{k}」有 {len(ps) - 1} 格，欄有 {ncol} 個")
        out += f'<div class="node box" style="padding:12px 14px; display:flex; align-items:center;"><span class="t" style="font-size:24px; font-weight:700; color:#BAE6FD;">{esc(ps[0])}</span></div>'
        for c in ps[1:]:
            tag, _, detail = c.partition("：")
            tone = MATRIX_TONES.get(tag.strip())
            if tone is None:
                raise SystemExit(f"矩陣格的標籤「{tag}」沒有對應的顏色（MATRIX_TONES）")
            cls, mc, lc, dc = COLORS[tone]
            det = f'<div class="t" style="font-size:{cell_size}px; color:#E2E8F0; line-height:1.42; margin-top:8px;">{esc(detail)}</div>' if detail else ""
            out += f'<div class="card {cls} box" style="padding:14px 14px; border-radius:18px;"><span class="tag t" style="color:{dc}; background:{mc}; font-size:{tag_size}px;">{esc(tag)}</span>{det}</div>'
    return out + "</div>"


def matrix(s: Slide, n, total):
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "em")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
{matrix_grid(s)}
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'am'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-vi", "top:-240px; right:-240px;"), main, s.series["name"])


def cover_matrix(s: Slide, n, total):
    bottom = strip(s.r("底註"), "#FBBF24", 24) if s.has("底註") else ""
    main = f"""
<div>
  <div class="h1 t" style="font-size:72px;">{marked(s.d['title'], 'em')}</div>
  <div class="sub t" style="font-size:26px;">{esc(s.d['body'])}</div>
</div>
{matrix_grid(s, 22, 24)}
{bottom}"""
    glows = glow("g-vi", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-vi", swipe(s, n), "#C4B5FD", glows, main)


# ================================================================ 對話歷史三段條

SEG_W = [0.2, 0.5, 0.3]   # 示意寬度（近期視窗約佔 30%，其餘只是示意），圖註要標「示意」
SEG_TONES = ["bl", "am", "bl"]


def segbar(s: Slide, n, total):
    """rows「流入」（選用）＝箭頭上的一句話；「段一～段三」＝「名稱｜條上的小標籤｜說明」；可選「所以呢」、note。"""
    ks = s.keys("段")
    if len(ks) != 3:
        raise SystemExit("segbar 要剛好 3 段")
    W = 944 - 60
    bar, legend = "", ""
    for k, wf, tone in zip(ks, SEG_W, SEG_TONES):
        name, tag, desc = s.parts(k)
        cls, mc, lc, dc = COLORS[tone]
        bg = "rgba(245,158,11,0.22)" if tone == "am" else "rgba(56,189,248,0.16)"
        dash = "dashed" if tone == "am" else "solid"
        bar += (f'<div class="box" style="width:{W * wf - 8:.1f}px; height:118px; border-radius:14px; background:{bg}; border:2px {dash} {mc}; '
                f'display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px; flex-shrink:0;">'
                f'<span class="t" style="font-size:25px; font-weight:700; color:{lc};">{esc(name)}</span>'
                f'<span class="t" style="font-size:20px; color:#E2E8F0;">{esc(tag)}</span></div>')
        legend += f'<div class="card {cls} box" style="padding:14px 22px;">{lead_sub(name + "｜" + desc, 24, 21, lc, "#CBD5E1")}</div>'
    flow = ""
    if s.has("流入"):
        flow = f'<div class="t" style="font-size:22px; color:#FDA4AF; font-weight:700;">{esc(s.r("流入"))}</div>'
    main = f"""
{heading(s, hl=HEAD_TONES.get((s.spec.get('concept'), n), 'co'), sub_style='font-size:24px;')}
<div class="card box" style="padding:22px 30px; display:flex; flex-direction:column; gap:14px;">
  {flow}
  <div style="display:flex; gap:8px; width:{W}px;">{bar}</div>
</div>
<div style="display:flex; flex-direction:column; gap:10px;">{legend}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", swipe(s, n), SW, glow("g-bl", "top:-240px; right:-240px;"), main, s.series["name"])


# ================================================================ Prefix Cache 序列條


def prefix(s: Slide, n, total):
    """rows「變動」＝每回合會換掉的那一塊的名稱；「上標題」「上塊」「上結果」「下標題」「下塊」「下結果」：
    塊＝「名稱｜名稱…」由左到右；變動那一塊之前＝綠（命中快取）、它自己＝琥珀、之後＝珊瑚（快取失效）；
    名稱含「歷史」的塊畫寬一點（示意）。「圖例」＝「綠的說明｜琥珀的說明｜珊瑚的說明」；可選「所以呢」、note。"""
    changed = s.r("變動")
    W = 944 - 60

    def row(side: str, tone: str) -> str:
        names = s.parts(side + "塊")
        if changed not in names:
            raise SystemExit(f"「{side}塊」裡沒有變動的那一塊「{changed}」")
        ci = names.index(changed)
        weights = [3.2 if "歷史" in nm else 1 for nm in names]
        tot = sum(weights)
        blocks = ""
        for i, (nm, wt) in enumerate(zip(names, weights)):
            t = "em" if i < ci else ("am" if i == ci else "co")
            _, mc, lc, dc = COLORS[t]
            bg = {"em": "rgba(16,185,129,0.22)", "am": "rgba(245,158,11,0.28)", "co": "rgba(244,63,94,0.2)"}[t]
            blocks += (f'<div class="box" style="width:{W * wt / tot - 8:.1f}px; height:86px; border-radius:12px; background:{bg}; border:2px solid {mc}; '
                       f'display:flex; align-items:center; justify-content:center; flex-shrink:0;"><span class="t" style="font-size:23px; font-weight:700; color:{lc};">{esc(nm)}</span></div>')
        cls, mc, lc, _ = COLORS[tone]
        return f"""
<div class="card {cls} box" style="padding:20px 30px; display:flex; flex-direction:column; gap:12px;">
  <span class="t" style="font-size:26px; font-weight:700; color:{lc};">{esc(s.r(side + '標題'))}</span>
  <div style="display:flex; gap:8px; width:{W}px;">{blocks}</div>
  <span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.45;">{esc(s.r(side + '結果'))}</span>
</div>"""
    lg = ""
    for (txt, c) in zip(s.parts("圖例"), ("#34D399", "#FBBF24", "#FB7185")):
        lg += f'<span class="t" style="font-size:20px; color:#CBD5E1;"><span style="display:inline-block; width:16px; height:16px; border-radius:4px; background:{c}; margin-right:8px; vertical-align:-2px;"></span>{esc(txt)}</span>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
{row('上', 'em')}
{row('下', 'co')}
<div style="display:flex; gap:24px; flex-wrap:wrap;">{lg}</div>
{so_what(s, 'am')}
{note(s)}"""
    return frame(n, total, s.d["label"], "", swipe(s, n), SW, glow("g-em", "top:-240px; left:-240px;"), main, s.series["name"])


# ================================================================ 分診時間軸（一輪一格）

TL_TAG = {"DRAW": "bl", "PULL": "vi"}


def timeline(s: Slide, n, total):
    """rows「步…」＝「時間點｜動作標籤｜說明」：動作標籤是 DRAW／PULL 時用藍／紫，否則看鍵的第二個字（壞、好、藍、註、紫）；
    至少 3 步、最多 5 步；可選「所以呢」、note。左邊一條縱軸串起每一步（畫出先後順序）。"""
    ks = s.keys("步")
    if not 3 <= len(ks) <= 5:
        raise SystemExit(f"timeline 要 3～5 步，現在 {len(ks)} 步")
    items = ""
    for i, k in enumerate(ks):
        ps = s.parts(k)
        if len(ps) != 3:
            raise SystemExit(f"timeline「{k}」要寫成「時間點｜動作標籤｜說明」")
        when, act, desc = ps
        tone = TL_TAG.get(act) or TONE_BY_HEAD.get(k[1:2], "bl")
        cls, mc, lc, dc = COLORS[tone]
        last = i == len(ks) - 1
        line = "" if last else f'<div style="position:absolute; left:23px; top:50px; bottom:-14px; width:3px; background:rgba(148,163,184,0.35);"></div>'
        items += f"""
<div style="position:relative; display:grid; grid-template-columns:50px 1fr; gap:16px; align-items:start;">
  {line}
  <div style="width:48px; height:48px; border-radius:50%; background:{mc}; display:flex; align-items:center; justify-content:center; position:relative; z-index:1;"><span class="t mono" style="font-size:22px; font-weight:700; color:{dc};">{i + 1}</span></div>
  <div class="card {cls} box" style="padding:14px 20px; display:flex; flex-direction:column; gap:6px;">
    <div class="row" style="gap:14px;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(when)}</span><span class="tag t" style="color:{dc}; background:{mc};">{esc(act)}</span></div>
    <div class="t" style="font-size:21px; color:#E2E8F0; line-height:1.45;">{esc(desc)}</div>
  </div>
</div>"""
    hl = HEAD_TONES.get((s.spec.get("concept"), n), "vi")
    main = f"""
{heading(s, hl=hl, sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:14px;">{items}</div>
{so_what(s, STRIP_TONES.get((s.spec.get('concept'), n), 'em'))}
{note(s)}"""
    eb = {"co": "eb-co", "em": "", "am": "eb-am", "bl": "eb-bl", "vi": "eb-vi"}[hl]
    return frame(n, total, s.d["label"], eb, swipe(s, n), SW, glow("g-" + hl, "top:-240px; left:-240px;"), main, s.series["name"])


# ================================================================ 每則的排列與細節


P1 = "activesaddler-curriculum-overview-results"
P2 = "activesaddler-llm-arm-scoring"
P3 = "activesaddler-explore-pull-draw"

SWIPES = {
    P1: {1: "先看清單 →", 2: "拆成哪兩件事？ →", 3: "固定排程哪裡浪費？ →", 4: "差多少？ →", 5: "換個條件還成立嗎？ →",
         6: "帳怎麼算？ →", 7: "先別急著照抄 →", 8: "三點帶走 →"},
    P2: {1: "先看清單 →", 2: "失敗模式是什麼？ →", 3: "分組要多細？ →", 4: "怎麼歸類？ →", 5: "過關就修好了嗎？ →",
         6: "分數怎麼排？ →", 7: "修好了多少？ →", 8: "三點帶走 →"},
    P3: {1: "先看清單 →", 2: "兩種動作 →", 3: "怎麼決定？ →", 4: "真實軌跡 →", 5: "差多少？ →",
         6: "只數數量呢？ →", 7: "還有漏網之魚 →", 8: "三點帶走 →"},
}

COVER_METER.update({P1})   # 百分比的封面不畫長條（長條以兩者較大值為滿格，會被讀成 50% 是滿分）
COVER_HL.update({P1: "co", P2: "co", P3: "bl"})
COVER_TONES.update({P1: ("co", "em"), P2: ("co", "em"), P3: ("co", "em")})
HEAD_TONES.update({(P1, 3): "bl", (P1, 4): "co", (P1, 5): "em", (P1, 6): "em", (P1, 7): "em",
                   (P2, 3): "vi", (P2, 4): "co", (P2, 5): "bl", (P2, 6): "co", (P2, 7): "am", (P2, 8): "co",
                   (P3, 3): "vi", (P3, 4): "bl", (P3, 6): "em", (P3, 7): "co", (P3, 8): "co"})
STRIP_TONES.update({(P1, 4): "co", (P2, 4): "em", (P2, 6): "co", (P3, 8): "em"})
VS_TONES.update({(P2, 4): ("co", "co"), (P3, 3): ("bl", "vi")})
DIV_TONES.update({(P1, 5): ("co", "em")})

BUILDERS = {
    P1: [cover, checklist, stack, stack, diverge, stack, bars, filters, take],
    P2: [cover, checklist, stack, versus, stack, timeline, bars, bars, take],
    P3: [cover, checklist, versus, stack, timeline, bars, bars, stack, take],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

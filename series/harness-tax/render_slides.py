"""系列「Coding Agent 外殼實測」（harness-tax）的版型：Dark Invoice Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。版型是通用的積木，由 BUILDERS 依觀念排列。
語意色（philosophy.md）：珊瑚＝多付的錢、失控、事故；綠＝省下來的、正確做法；藍＝外殼與系統元件、中性對照；
琥珀＝冷靜濾鏡、本站推論、示意例子；紫＝模型本身。
row 鍵的第一個字決定色調（「壞」珊瑚、「好」綠、「藍」藍、「註」琥珀、「紫」紫），只影響顏色、不上圖。
用法：uv run python series/harness-tax/render_slides.py out/harness-tax/<觀念>/_build/spec.json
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
  <div class="h1 t" style="font-size:72px;">{marked(s.d['title'], 'co')}</div>
  <div class="sub t" style="font-size:26px;">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{card('左', lt)}{card('右', rt, 'box-shadow:0 0 50px rgba(16,185,129,0.12);')}</div>
{bottom}"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-co", swipe(s, n), "#FDA4AF", glows, main)


COVER_TONES: dict = {}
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
    vals = [num_of(s.parts(k)[-1]) for k in keys]
    mx = num_of(s.r("滿格")) if s.has("滿格") else max(vals) * 1.32
    rows = ""
    for k, v in zip(keys, vals):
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


# ================================================================ 每則的排列與細節


P1 = "harness-tax-success-model-cost-harness"
P2 = "harness-component-ablations"
P3 = "compaction-threshold-escape-valve"
P4 = "harness-system-failure-modes"

SWIPES = {
    P1: {1: "先看檢查清單 →", 2: "外殼真的有差？ →", 3: "那換模型呢？ →", 4: "多付幾倍？ →", 5: "錢燒在哪？ →",
         6: "長任務呢？ →", 7: "先別急著換 →", 8: "三點帶走 →"},
    P2: {1: "先看開關清單 →", 2: "怎麼測的？ →", 3: "貴在哪？ →", 4: "子代理在幹嘛？ →", 5: "那什麼真的省？ →",
         6: "先別急著照抄 →", 7: "三點帶走 →"},
    P3: {1: "先看清單 →", 2: "壓縮是什麼？ →", 3: "實測成績 →", 4: "錢去哪了？ →", 5: "調更低呢？ →",
         6: "那乾脆不壓？ →", 7: "三點帶走 →"},
    P4: {1: "先看清單 →", 2: "第一種：撐爆 →", 3: "第二種：卡死 →", 4: "第三種：誤殺 →", 5: "第四種：漏傳 →",
         6: "還有兩個極端 →", 7: "三點帶走 →"},
}

COVER_METER.update({P1, P3})
COVER_TONES.update({P1: ("co", "em"), P2: ("co", "em"), P3: ("co", "em"), P4: ("co", "em")})
HEAD_TONES.update({(P1, 5): "em", (P1, 9): "em", (P2, 6): "em", (P4, 3): "co"})
STRIP_TONES.update({(P1, 3): "co", (P1, 5): "co"})

BUILDERS = {
    P1: [cover, checklist, bars, duo, versus, stackbar, bars, filters, take],
    P2: [cover, checklist, stack, bars, stack, bars, filters, take],
    P3: [cover, checklist, stack, bars, stack, stack, versus, take],
    P4: [cover, checklist, stack, versus, stack, bars, stack, take],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

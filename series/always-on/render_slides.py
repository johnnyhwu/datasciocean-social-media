"""系列「24 小時 AI 助理怎麼做」（always-on）的版型：Dark Night-Shift Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。
語意色（philosophy.md）：綠＝常駐架構的正確做法、擋下、沉默；珊瑚＝天真寫法、事故、攻擊、過期核准；
藍＝Event Inbox、Worker、後端元件；琥珀＝冷靜濾鏡、本站推論、示意計算；紫＝時間與人類（計時器、審批、糾正）。
用法：uv run python series/always-on/render_slides.py out/always-on/<觀念>/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, TRACK_W, Slide, badge_card, esc, frame, glow, heading, marked, note,  # noqa: E402
                   run, strip, takeaway)

CSS = """
.node { background: rgba(19,26,38,0.95); border: 1.5px solid rgba(148,163,184,0.28); border-radius: 16px; padding: 14px 18px; }
.n-co { border-color: rgba(251,113,133,0.55); background: rgba(76,5,25,0.35); }
.n-em { border-color: rgba(52,211,153,0.55); background: rgba(6,78,59,0.30); }
.n-vi { border-color: rgba(167,139,250,0.55); background: rgba(46,16,101,0.35); }
.n-bl { border-color: rgba(56,189,248,0.55); background: rgba(8,47,73,0.42); }
.n-am { border-color: rgba(251,191,36,0.55); background: rgba(69,26,3,0.35); }
.n-dim { border-style: dashed; border-color: rgba(148,163,184,0.32); background: rgba(15,23,42,0.6); }
.row { display:flex; align-items:center; gap:14px; }
.trow { display:grid; grid-template-columns: 180px 1fr 230px; gap:14px; align-items:center; padding: 12px 18px; border-radius: 10px;
  background: rgba(6,9,17,0.62); border: 1px solid rgba(148,163,184,0.16); }
.strike { text-decoration: line-through; text-decoration-color: #FB7185; text-decoration-thickness: 3px; }
.tag { display:inline-block; font-size: 20px; font-weight: 700; padding: 5px 14px; border-radius: 999px; white-space: nowrap; }
"""

SW = "#8391A7"


def parts(s: Slide, key: str) -> list[str]:
    return s.parts(key)


def lead_sub(text: str, lead_size=26, sub_size=21, lead_col="#F8FAFC", sub_col="#CBD5E1", align="left", gap=4) -> str:
    ps = [p.strip() for p in text.split("｜")]
    sub = f'<div class="t" style="font-size:{sub_size}px; color:{sub_col}; line-height:1.45; margin-top:{gap}px;">{esc(ps[1])}</div>' if len(ps) > 1 else ""
    return f'<div style="text-align:{align};"><div class="t" style="font-size:{lead_size}px; font-weight:700; color:{lead_col}; line-height:1.35;">{esc(ps[0])}</div>{sub}</div>'


def arrow_down(color="#64748B", h=30) -> str:
    return (f'<svg width="30" height="{h}" viewBox="0 0 30 {h}" style="display:block; margin:0 auto;"><path d="M15 2 V{h - 10}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M6 {h - 16} L15 {h - 5} L24 {h - 16}" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def arrow_right(color="#64748B", w=50) -> str:
    return (f'<svg width="{w}" height="30" viewBox="0 0 {w} 30" style="display:block; flex-shrink:0;"><path d="M2 15 H{w - 10}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{w - 16} 6 L{w - 5} 15 L{w - 16} 24" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def tag(text: str, tone: str) -> str:
    _, main_c, _, dark_c = COLORS[tone]
    return f'<span class="tag t" style="color:{dark_c}; background:{main_c};">{esc(text)}</span>'


def soft_tag(text: str, tone: str) -> str:
    _, main_c, light_c, _ = COLORS[tone]
    return f'<span class="tag t" style="color:{light_c}; background:rgba(15,23,42,0.85); border:1.5px solid {main_c};">{esc(text)}</span>'


def chip(text: str, tone: str = "sl", size=22) -> str:
    _, main_c, light_c, _ = COLORS[tone]
    return (f'<span class="t" style="display:inline-block; font-size:{size}px; font-weight:700; color:{light_c}; padding:8px 16px; border-radius:12px; '
            f'background:rgba(6,9,17,0.7); border:1.5px solid {main_c}; white-space:nowrap;">{esc(text)}</span>')


def loop_icon(color="#FB7185", size=96) -> str:
    """一直轉的 while 迴圈（純裝飾，無字）。"""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="34" stroke="{color}" stroke-width="7" fill="none" stroke-dasharray="170 44" stroke-linecap="round"/>'
            f'<path d="M78 22 L86 44 L63 41 Z" fill="{color}"/></svg>')


def sleep_timeline(w=420, h=110, spikes=(0.34, 0.78)) -> str:
    """睡眠時間軸：長平線（睡）＋幾根短短的喚醒（純裝飾，無字）。"""
    pts, x0 = [], 10
    base = h - 26
    path = f"M{x0} {base}"
    for sp in spikes:
        cx = x0 + sp * (w - 20)
        path += f" L{cx - 14:.0f} {base} L{cx - 6:.0f} 18 L{cx + 6:.0f} 18 L{cx + 14:.0f} {base}"
        pts.append(cx)
    path += f" L{w - 10} {base}"
    dots = "".join(f'<circle cx="{cx:.0f}" cy="14" r="7" fill="#34D399"/>' for cx in pts)
    zz = "".join(f'<path d="M{x} {base - 30} h12 l-12 12 h12" stroke="#64748B" stroke-width="3" fill="none"/>' for x in (40, 230, 370) if x < w - 30)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;"><path d="{path}" stroke="#34D399" stroke-width="5" fill="none" stroke-linejoin="round"/>'
            f'<line x1="{x0}" y1="{h - 8}" x2="{w - 10}" y2="{h - 8}" stroke="rgba(148,163,184,0.35)" stroke-width="2"/>{dots}{zz}</svg>')


def alarm_icon(color="#A78BFA", size=34) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 40 40" style="flex-shrink:0;"><circle cx="20" cy="22" r="13" stroke="{color}" stroke-width="3.5" fill="none"/>'
            f'<path d="M20 14 V22 L26 26" stroke="{color}" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M6 10 L12 4 M34 10 L28 4" stroke="{color}" stroke-width="3.5" stroke-linecap="round"/></svg>')


def moon_icon(color="#A78BFA", size=40) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 40 40" style="flex-shrink:0;"><path d="M27 6 A15 15 0 1 0 34 27 A12 12 0 1 1 27 6 Z" fill="{color}"/></svg>')


# ================================================================ 第 1 則：always-on-sleep-wake-event-inbox


def a1_cover(s: Slide, n, total):
    l1, l2 = s.parts("左卡內容")
    left = f"""
<div class="card c-co box" style="padding:24px 24px; display:flex; flex-direction:column; gap:14px;">
  <span class="tag t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <div style="display:flex; align-items:center; gap:16px;">{loop_icon()}<div>{lead_sub(l1 + '｜' + l2, 26, 22, '#FECDD3', '#CBD5E1')}</div></div>
  <div class="node n-co"><span class="t" style="font-size:24px; font-weight:700; color:#FECDD3; line-height:1.4;">✗ {esc(s.r('左卡結果'))}</span></div>
</div>"""
    right = f"""
<div class="card c-em box" style="padding:24px 24px; display:flex; flex-direction:column; gap:12px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="tag t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  {sleep_timeline(400, 96)}
  <div class="row"><span class="t" style="font-size:22px; color:#94A3B8;">●</span><span class="t" style="font-size:22px; color:#CBD5E1;">{esc(s.r('右卡睡'))}</span></div>
  <div class="row"><span class="t" style="font-size:22px; color:#34D399;">▲</span><span class="t" style="font-size:22px; color:#A7F3D0; font-weight:700;">{esc(s.r('右卡醒'))}</span></div>
  <div class="row"><span class="t" style="font-size:22px; color:#34D399;">✓</span><span class="t" style="font-size:22px; color:#A7F3D0; font-weight:700;">{esc(s.r('右卡結果'))}</span></div>
</div>"""
    main = f"""
<div>
  <div class="h1 t" style="font-size:70px;">{marked(s.d['title'], 'em')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>
"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-bl", "先看懶人清單 →", "#7DD3FC", glows, main)




def a1_incidents(s: Slide, n, total):
    cards = []
    ks = s.keys("事故")
    fs = s.keys("解法")
    for i, (k, f) in enumerate(zip(ks, fs), 1):
        name, body = s.parts(k)
        cards.append(f"""
<div class="card c-co box" style="padding:22px 22px; display:flex; flex-direction:column; gap:10px;">
  <div class="row"><span class="t mono" style="font-size:24px; font-weight:700; color:#4C0519; background:#FB7185; padding:2px 10px; border-radius:8px;">{i:02d}</span>
  <span class="t" style="font-size:27px; font-weight:700; color:#FECDD3;">{esc(name)}</span></div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.5; flex:1;">{esc(body)}</div>
  <div>{soft_tag('→ ' + s.r(f), 'em')}</div>
</div>""")
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:{'1fr 1fr' if len(cards) % 2 == 0 else '1fr'}; gap:16px;">{''.join(cards)}</div>
{strip(s.r('所以呢'), '#38BDF8', 26)}"""
    return frame(n, total, s.d["label"], "eb-co", SWIPES.get((s.spec.get("concept"), "incidents"), "那張表長怎樣？ →"), SW, glow("g-co", "top:-240px; left:-260px;"), main, s.series["name"])


def a1_handler(s: Slide, n, total):
    srcs = "".join(chip(x, "sl", 22) for x in s.parts("來源"))
    h_lead, h_steps = s.parts("Handler")
    steps = [x.strip() for x in h_steps.split("→")]
    chain = f'<div style="display:flex; align-items:center; gap:6px; flex-wrap:nowrap;">'
    for i, st in enumerate(steps):
        last = i == len(steps) - 1
        chain += f'<div class="node {"n-em" if last else "n-bl"}" style="padding:12px 14px;"><span class="t" style="font-size:23px; font-weight:700; color:{"#A7F3D0" if last else "#BAE6FD"}; white-space:nowrap;">{esc(st)}</span></div>'
        if not last:
            chain += arrow_right("#38BDF8", 36)
    chain += "</div>"
    rows = ""
    for k in ("表列一", "表列二", "表列三"):
        eid, what, st = s.parts(k)
        dup = k == "表列三"
        rows += f"""
<div class="trow" style="{'border:1.5px dashed rgba(251,113,133,0.6); background:rgba(76,5,25,0.3);' if dup else ''}">
  <span class="t mono {'strike' if dup else ''}" style="font-size:22px; color:{'#FDA4AF' if dup else '#7DD3FC'};">{esc(eid)}</span>
  <span class="t {'strike' if dup else ''}" style="font-size:22px; color:{'#FECDD3' if dup else '#E2E8F0'};">{esc(what)}</span>
  <span style="justify-self:end;">{tag(st, 'co') if dup else soft_tag(st, 'bl')}</span>
</div>"""
    table = f"""
<div class="card c-bl box" style="padding:20px 22px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; justify-content:center; gap:12px;">{srcs}</div>
  {arrow_down('#38BDF8', 28)}
  <div style="display:flex; flex-direction:column; align-items:center; gap:10px;">
    <span class="t" style="font-size:24px; font-weight:700; color:#7DD3FC;">{esc(h_lead)}</span>
    {chain}
  </div>
  {arrow_down('#38BDF8', 28)}
  <div style="display:flex; flex-direction:column; gap:8px;">{rows}</div>
  <div>{tag(s.r('解掉'), 'em')}</div>
</div>"""
    main = f"""
{heading(s, hl='bl', sub_style='font-size:25px;')}
{table}
{strip(s.r('所以呢'), '#FBBF24', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "誰來處理這些列？ →", SW, glow("g-bl", "top:-240px; right:-240px;"), main, s.series["name"])


def a1_worker(s: Slide, n, total):
    ib_l, ib_s = s.parts("收件匣")
    bubbles = "".join(f'<div class="row" style="padding:8px 12px; border-radius:10px; background:rgba(6,9,17,0.6); border:1px solid rgba(56,189,248,0.3);"><div style="width:{w}px; height:18px; border-radius:9px; background:rgba(148,163,184,0.45);"></div><span class="tag t" style="margin-left:auto; color:#BAE6FD; border:1.5px solid #38BDF8;">pending</span></div>' for w in (150, 110, 170))
    lock = '<svg width="34" height="38" viewBox="0 0 34 38" style="flex-shrink:0;"><rect x="3" y="16" width="28" height="20" rx="4" fill="#34D399"/><path d="M9 16 V11 A8 8 0 0 1 25 11 V16" stroke="#34D399" stroke-width="4" fill="none"/></svg>'
    wa_l, wa_s = s.parts("鎖")
    wb_l, wb_s = s.parts("擋下")
    m_l, m_s = s.parts("合併")
    inbox = f"""
<div class="card c-bl box" style="padding:18px 22px; display:grid; grid-template-columns: 1fr 300px; gap:18px; align-items:center;">
  <div style="display:flex; flex-direction:column; gap:8px;">
    {lead_sub(ib_l + '｜' + ib_s, 26, 20, '#7DD3FC', '#BAE6FD')}
    {bubbles}
    <span class="t" style="font-size:20px; color:#CBD5E1;">{esc(s.r('訊息'))}</span>
  </div>
  <div style="display:flex; flex-direction:column; gap:12px;">
    <div class="node n-em" style="padding:12px 14px;"><div class="row">{lock}<div>{lead_sub(wa_l + '｜' + wa_s, 23, 20, '#A7F3D0', '#CBD5E1', gap=2)}</div></div></div>
    <div class="node n-dim" style="padding:12px 14px;"><div class="row"><span class="t ng" style="font-size:26px;">✗</span><div>{lead_sub(wb_l + '｜' + wb_s, 23, 20, '#94A3B8', '#FDA4AF', gap=2)}</div></div></div>
  </div>
</div>"""
    run_box = f'<div class="node n-em" style="padding:14px 20px;">{lead_sub("↓ " + m_l + "｜" + m_s, 25, 21, "#A7F3D0", "#CBD5E1")}</div>'
    tm_l, tm_s = s.parts("計時器")
    side = f"""
<div class="card c-vi box" style="padding:16px 22px;"><div class="row">{alarm_icon('#A78BFA', 34)}<span class="t" style="font-size:24px; font-weight:700; color:#DDD6FE;">{esc(tm_l)}</span></div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.5; margin-top:6px;">{esc(tm_s)}</div></div>"""
    if s.has("所以呢"):
        side += strip(s.r("所以呢"), "#34D399", 24)
    main = f"""
{heading(s, hl='bl', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{inbox}{run_box}</div>
{side}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "跑到一半被打斷呢？ →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])


def a1_durable(s: Slide, n, total):
    steps = ""
    for k in ("甲步驟一", "甲步驟二"):
        a, b = s.parts(k)
        steps += f'<div class="node n-bl" style="padding:12px 14px; flex:1;">{lead_sub(a + "｜✓ " + b, 23, 20, "#BAE6FD", "#6EE7B7", "center")}</div>' + arrow_right("#38BDF8", 34)
    steps += f'<div class="node n-co" style="padding:12px 14px; flex:1.15;"><div class="t" style="font-size:22px; font-weight:700; color:#FECDD3; text-align:center; line-height:1.4;">✗ {esc(s.r("甲中斷"))}</div></div>'
    rp_lead, rp_sub = s.parts("甲重播")
    durable = f"""
<div class="card c-bl box" style="padding:20px 22px; display:flex; flex-direction:column; gap:12px;">
  {lead_sub(s.r('甲標題'), 26, 21, '#7DD3FC', '#CBD5E1')}
  <div style="display:flex; align-items:center; gap:6px;">{steps}</div>
  <div class="node n-em" style="padding:14px 18px;">{lead_sub('↻ ' + rp_lead + '｜' + rp_sub, 23, 20, '#A7F3D0', '#CBD5E1')}</div>
</div>"""
    f1, f2 = s.parts("乙特性")
    z1, z2 = s.parts("乙休眠")
    actor = f"""
<div class="card c-vi box" style="padding:20px 22px; display:flex; flex-direction:column; gap:12px;">
  {lead_sub(s.r('乙標題'), 26, 21, '#DDD6FE', '#CBD5E1')}
  <div style="display:flex; gap:12px; flex-wrap:wrap;">{chip(f1, 'vi', 21)}{chip(f2, 'vi', 21)}</div>
  <div class="row" style="padding:12px 16px; border-radius:12px; background:rgba(6,9,17,0.6);">{moon_icon('#A78BFA', 42)}
    <div><div class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(z1)}</div><div class="t" style="font-size:21px; color:#A7F3D0; margin-top:2px;">{esc(z2)}</div></div></div>
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:16px;">{durable}{actor}</div>
{strip(s.r('所以呢'), '#A78BFA', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-em", "三點帶走 →", SW, glow("g-vi", "bottom:-260px; right:-260px;"), main, s.series["name"])




def a1_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "bl")


# ================================================================ 第 2 則：always-on-deferred-approval-toctou ＋ always-on-security-insider-threat


def a2_cover(s: Slide, n, total):
    days = ""
    for k, tone in (("第一天", "bl"), ("第二天", "co"), ("第四天", "vi")):
        d, t = s.parts(k)
        _, mc, lc, _ = COLORS[tone]
        days += f"""
<div class="row" style="align-items:flex-start;">
  <span class="t mono" style="font-size:22px; font-weight:700; color:{mc}; white-space:nowrap; width:80px; flex-shrink:0; padding-top:2px;">{esc(d)}</span>
  <span class="t" style="font-size:22px; color:{lc}; line-height:1.45;">{esc(t)}</span>
</div>"""
    left = f"""
<div class="card c-co box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="tag t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  {days}
</div>"""
    r1, r2 = s.parts("右卡內容")
    right = f"""
<div class="card c-em box" style="padding:22px 22px; display:flex; flex-direction:column; gap:14px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="tag t" style="color:#BAE6FD; background:rgba(56,189,248,0.16); border:1.5px solid #38BDF8; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  <div class="t mono" style="font-size:34px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(r1)}</div>
  <div class="node n-co" style="padding:10px 14px;"><span class="t" style="font-size:26px; font-weight:700; color:#FB7185;">{esc(r2)}</span></div>
  <div class="row"><span class="t ok" style="font-size:24px;">✓</span><span class="t" style="font-size:23px; font-weight:700; color:#A7F3D0; line-height:1.4;">{esc(s.r('右卡結果'))}</span></div>
</div>"""
    main = f"""
<div>
  <div class="h1 t" style="font-size:66px;">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1.15fr 1fr; gap:20px; align-items:stretch;">{left}{right}</div>
"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-bl", "先看檢查清單 →", "#7DD3FC", glows, main)




def a2_deferred(s: Slide, n, total):
    items = []
    tones = {"步驟一": "co", "步驟二": "bl", "步驟三": "vi", "步驟四": "em"}
    for i, k in enumerate(("步驟一", "步驟二", "步驟三", "步驟四"), 1):
        a, b = s.parts(k)
        _, mc, lc, dc = COLORS[tones[k]]
        extra = ""
        items.append(f"""
<div class="row" style="align-items:flex-start; gap:16px;">
  <span class="t mono" style="font-size:22px; font-weight:700; color:{dc}; background:{mc}; padding:4px 11px; border-radius:8px; flex-shrink:0;">{i}</span>
  <div style="flex:1;"><div class="t" style="font-size:27px; font-weight:700; color:{lc}; line-height:1.35;">{esc(a)}</div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(b)}</div>{extra}</div>
</div>""")
    flow = f'<div class="card box" style="padding:26px 28px; display:flex; flex-direction:column; gap:22px;">{"".join(items)}</div>'
    main = f"""
{heading(s, hl='bl', sub_style='font-size:25px;')}
{flow}
{strip(s.r('所以呢'), '#38BDF8', 24)}"""
    return frame(n, total, s.d["label"], "eb-vi", "等了三天，會怎樣？ →", SW, glow("g-vi", "top:-240px; right:-240px;"), main, s.series["name"])


def a2_toctou(s: Slide, n, total):
    cols = ""
    for k, tone in (("天一", "bl"), ("天二", "co"), ("天四", "vi")):
        d, h, b = s.parts(k)
        cls, mc, lc, dc = COLORS[tone]
        cols += f"""
<div class="card {cls} box" style="padding:18px 18px; display:flex; flex-direction:column; gap:8px;">
  <span class="t mono" style="font-size:24px; font-weight:700; color:{dc}; background:{mc}; padding:2px 10px; border-radius:8px; align-self:flex-start;">{esc(d)}</span>
  <span class="t" style="font-size:23px; font-weight:700; color:{lc}; line-height:1.35;">{esc(h)}</span>
  <span class="t" style="font-size:20px; color:#CBD5E1; line-height:1.5;">{esc(b)}</span>
</div>"""
    mine = f'<div class="node n-co box" style="padding:16px 22px; display:flex; align-items:center; gap:14px;"><span class="t ng" style="font-size:30px;">✗</span><span class="t" style="font-size:25px; font-weight:700; color:#FECDD3; line-height:1.4;">{esc(s.r("地雷"))}</span></div>'
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px;">{cols}</div>
{mine}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "四道防線 →", SW, glow("g-co", "top:-240px; left:-240px;"), main, s.series["name"])


def a2_defenses(s: Slide, n, total):
    rows = ""
    order = (("防線四", "4", "vi"), ("防線一", "1", "bl"), ("防線三", "3", "am"), ("防線二", "2", "em"))
    for i, (k, num, tone) in enumerate(order):
        name, where, how = s.parts(k)
        cls, mc, lc, dc = COLORS[tone]
        rows += f"""
<div class="card {cls} box" style="padding:14px 20px; display:grid; grid-template-columns: 54px 1fr; gap:14px; align-items:start;">
  <span style="display:block; width:54px; height:54px; border-radius:50%; background:{mc}; box-shadow:0 0 0 6px rgba(15,23,42,0.9), 0 0 0 8px {mc};"></span>
  <div><div class="row" style="flex-wrap:wrap; gap:10px;"><span class="t" style="font-size:25px; font-weight:700; color:{lc};">{esc(name)}</span>{soft_tag('@ ' + where, tone)}</div>
  <div class="t" style="font-size:20px; color:#CBD5E1; line-height:1.5; margin-top:4px;">{esc(how)}</div></div>
</div>"""
        if i < 3:
            rows += arrow_down("#64748B", 22)
    f1, f2 = s.parts("濾鏡")
    filt = f'<div class="card c-am box" style="padding:12px 20px;"><span class="tag t" style="color:#451A03; background:#FBBF24;">{esc(f1)}</span><div class="t" style="font-size:20px; color:#FDE68A; line-height:1.45; margin-top:6px;">{esc(f2)}</div></div>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:23px;')}
<div style="display:flex; flex-direction:column; gap:4px;">{rows}</div>
{filt}"""
    return frame(n, total, s.d["label"], "eb-em", "錢擋住了，程式碼呢？ →", SW, glow("g-em", "bottom:-260px; right:-260px;"), main, s.series["name"])


def shield_svg(inside: bool) -> str:
    if not inside:
        arrows = "".join(f'<path d="M{x} {y} L{x2} {y2}" stroke="#FB7185" stroke-width="4" stroke-linecap="round" marker-end="url(#ah)"/>' for x, y, x2, y2 in ((10, 20, 52, 48), (10, 110, 52, 86), (190, 20, 148, 48), (190, 110, 148, 86)))
        core = '<rect x="62" y="30" width="76" height="70" rx="12" fill="rgba(56,189,248,0.18)" stroke="#38BDF8" stroke-width="4"/>'
    else:
        arrows = "".join(f'<path d="M100 65 L{x} {y}" stroke="#FB7185" stroke-width="4" stroke-linecap="round" marker-end="url(#ah)"/>' for x, y in ((40, 20), (160, 20), (40, 112), (160, 112), (18, 65), (182, 65)))
        core = '<rect x="62" y="30" width="76" height="70" rx="12" fill="rgba(244,63,94,0.22)" stroke="#FB7185" stroke-width="4"/>'
    return (f'<svg width="200" height="130" viewBox="0 0 200 130" style="display:block; margin:0 auto;"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 1 L10 5 L0 9 z" fill="#FB7185"/></marker></defs>{core}{arrows}</svg>')


def a2_insider(s: Slide, n, total):
    def card(k, inside):
        a, b = s.parts(k + "內容")
        cls = "c-co" if inside else "c-bl"
        col = "#FECDD3" if inside else "#BAE6FD"
        return f"""
<div class="card {cls} box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r(k + '標題'))}</span>
  {shield_svg(inside)}
  <span class="t" style="font-size:23px; font-weight:700; color:{col}; line-height:1.4;">{esc(a)}</span>
  <span class="t" style="font-size:21px; color:#CBD5E1; line-height:1.5;">{esc(b)}</span>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{card('甲', False)}{card('乙', True)}</div>
{strip(s.r('所以呢'), '#34D399', 24)}"""
    return frame(n, total, s.d["label"], "eb-co", "實際怎麼擋？ →", SW, glow("g-co", "top:-240px; right:-240px;"), main, s.series["name"])


def a2_repobot(s: Slide, n, total):
    rows = ""
    for i, k in enumerate(("招一", "招二", "招三", "招四"), 1):
        atk, dfn, how = s.parts(k)
        rows += f"""
<div class="card box" style="padding:14px 18px; display:grid; grid-template-columns: 300px 1fr; gap:16px; align-items:start;">
  <div class="node n-co" style="padding:10px 12px;"><span class="t mono" style="font-size:20px; font-weight:700; color:#FB7185;">招 {i}</span>
    <div class="t" style="font-size:21px; font-weight:700; color:#FECDD3; line-height:1.4; margin-top:2px;">{esc(atk)}</div></div>
  <div><div class="row"><span class="t ok" style="font-size:22px;">✓</span><span class="t" style="font-size:23px; font-weight:700; color:#A7F3D0;">{esc(dfn)}</span></div>
    <div class="t" style="font-size:20px; color:#CBD5E1; line-height:1.5; margin-top:4px;">{esc(how)}</div></div>
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:23px;')}
<div style="display:flex; flex-direction:column; gap:10px;">{rows}</div>
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "三點帶走 →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])




def a2_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "em")



# ================================================================ 第 3 則：always-on-discernment-start-quiet ＋ memory-anti-rot ＋ goal-engineering


def bubble(text: str, tone: str = "sl", size: int = 22, who: str = "") -> str:
    cls, mc, lc, _ = COLORS[tone]
    bg = "rgba(76,5,25,0.45)" if tone == "co" else "rgba(30,41,59,0.85)"
    return (f'<div style="padding:12px 16px; border-radius:16px 16px 16px 4px; background:{bg}; border:1.5px solid {mc if tone != "sl" else "rgba(148,163,184,0.3)"};">'
            f'<span class="t" style="font-size:{size}px; color:{lc if tone != "sl" else "#E2E8F0"}; line-height:1.45;">{esc(text)}</span></div>')


def a3_cover(s: Slide, n, total):
    l1, l2 = s.parts("左卡內容")
    left = f"""
<div class="card c-co box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="tag t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <div style="display:flex; flex-direction:column; gap:8px;">
    <div style="width:70%; height:22px; border-radius:11px; background:rgba(148,163,184,0.3);"></div>
    <div style="width:55%; height:22px; border-radius:11px; background:rgba(148,163,184,0.3);"></div>
  </div>
  {bubble(l1 + '，' + l2, 'co', 24)}
  <span class="tag t" style="color:#4C0519; background:#FB7185; align-self:flex-start;">{esc(s.r('左卡結果'))}</span>
</div>"""
    exits = ""
    for i, k in enumerate(("收尾一", "收尾二", "收尾三")):
        last = i == 2
        exits += (f'<div class="node {"n-em" if last else ""}" style="padding:12px 16px; display:flex; align-items:center; gap:12px;">'
                  f'<span class="t" style="font-size:22px; color:{"#34D399" if last else "#94A3B8"};">{"▲" if last else "●"}</span>'
                  f'<span class="t" style="font-size:22px; font-weight:700; color:{"#A7F3D0" if last else "#E2E8F0"}; line-height:1.4;">{esc(s.r(k))}</span></div>')
    right = f"""
<div class="card c-em box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="tag t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  {exits}
</div>"""
    main = f"""
<div>
  <div class="h1 t" style="font-size:66px;">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{left}{right}</div>
"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-bl", "先看懶人清單 →", "#7DD3FC", glows, main)




def a3_judge(s: Slide, n, total):
    eng = "".join(f'<div class="row"><span style="width:34px; height:34px; border-radius:50%; background:#334155; flex-shrink:0;"></span><div style="width:{w}px; height:20px; border-radius:10px; background:rgba(148,163,184,0.3);"></div></div>' for w in (420, 330))
    chan = f"""
<div class="card box" style="padding:20px 24px; display:flex; flex-direction:column; gap:12px;">
  <span class="t mono" style="font-size:24px; font-weight:700; color:#94A3B8;">{esc(s.r('頻道'))}</span>
  {eng}
  <span class="t" style="font-size:20px; color:#94A3B8;">{esc(s.r('對話'))}</span>
  <div style="display:flex; flex-direction:column; gap:8px; margin-left:40px;">
    {bubble(s.r('插嘴一'), 'co', 21)}
    {bubble(s.r('插嘴二'), 'co', 21)}
    {bubble(s.r('插嘴三'), 'co', 21)}
  </div>
  <span class="tag t" style="color:#4C0519; background:#FB7185; align-self:flex-end;">{esc(s.r('評語'))}</span>
</div>"""
    c1, c2 = s.parts("原因")
    e1, e2 = s.parts("極端")
    cause = f'''<div class="card c-am box" style="padding:16px 22px;">{lead_sub(c1 + "｜" + c2, 23, 20, "#FDE68A", "#E2E8F0")}
  <div style="display:flex; gap:12px; margin-top:10px; flex-wrap:wrap;">{chip("✗ " + e1, "co", 21)}{chip("✗ " + e2, "co", 21)}</div></div>'''
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
{chan}
{cause}"""
    return frame(n, total, s.d["label"], "eb-am", "那要怎麼設計？ →", SW, glow("g-am", "top:-240px; right:-240px;"), main, s.series["name"])


def a3_exits(s: Slide, n, total):
    outs = ""
    for k, tone in (("收尾一", "em"), ("收尾二", "vi"), ("收尾三", "bl")):
        a, b = s.parts(k)
        cls, mc, lc, _ = COLORS[tone]
        big = 'box-shadow:0 0 40px rgba(16,185,129,0.18);' if tone == "em" else ""
        outs += f'<div class="card {cls} box" style="padding:16px 16px; {big}">{lead_sub(a + "｜" + b, 24, 20, lc, "#CBD5E1", "center")}</div>'
    svg = ('<svg width="944" height="56" viewBox="0 0 944 56" style="display:block;"><path d="M472 0 V22 M157 22 H787 M157 22 V54 M472 22 V54 M787 22 V54" stroke="#64748B" stroke-width="3" fill="none"/></svg>')
    lane_a, lane_b = s.parts("車道")
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div>
  <div style="display:flex; justify-content:center;"><div class="node n-bl" style="padding:14px 30px;"><span class="t" style="font-size:26px; font-weight:700; color:#BAE6FD;">{esc(s.r('中心'))}</span></div></div>
  {svg}
  <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px;">{outs}</div>
</div>
<div class="card box" style="padding:18px 22px;">{lead_sub(lane_a + '｜' + lane_b, 23, 21, '#F8FAFC', '#CBD5E1')}</div>
{strip(s.r('所以呢'), '#34D399', 24)}"""
    return frame(n, total, s.d["label"], "eb-em", "怎麼賺到主動權？ →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])


def a3_earn(s: Slide, n, total):
    steps = ""
    for i, (k, tone) in enumerate((("階一", "vi"), ("階二", "bl"), ("階三", "em"))):
        a, b = s.parts(k)
        cls, mc, lc, dc = COLORS[tone]
        extra = ""
        if k == "階二":
            r1, r2, r3 = s.parts("反應")
            extra = f'<div style="display:flex; gap:10px; margin-top:10px; flex-wrap:wrap;">{chip("✓ " + r1, "em", 20)}{chip("! " + r2, "am", 20)}{chip("… " + r3, "sl", 20)}</div>'
        if k == "階三":
            m1, m2 = s.parts("指標")
            extra = f'<div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:10px;"><div class="node" style="padding:8px 12px;"><span class="t" style="font-size:20px; color:#A7F3D0;">{esc(m1)}</span></div><div class="node" style="padding:8px 12px;"><span class="t" style="font-size:20px; color:#A7F3D0;">{esc(m2)}</span></div></div>'
        steps += f"""
<div class="card {cls} box" style="padding:16px 20px;">
  {lead_sub(a + '｜' + b, 24, 20, lc, '#CBD5E1')}{extra}
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{steps}</div>
{strip(s.r('所以呢'), '#34D399', 25)}"""
    return frame(n, total, s.d["label"], "eb-em", "三點帶走 →", SW, glow("g-em", "top:-240px; right:-240px;"), main, s.series["name"])


def a3_memory(s: Slide, n, total):
    files = ""
    for k, tone in (("檔一", "co"), ("檔二", "bl"), ("檔三", "bl"), ("檔四", "vi"), ("檔五", "sl")):
        name, how, why = s.parts(k)
        cls, mc, lc, _ = COLORS[tone]
        files += f"""
<div style="display:grid; grid-template-columns: 26px 1fr; gap:10px; align-items:start;">
  <span class="t mono" style="font-size:22px; color:#94A3B8; line-height:1.4;">├</span>
  <div class="node" style="padding:10px 16px; border-color:{mc};">
    <div class="row" style="flex-wrap:wrap; gap:10px;"><span class="t" style="font-size:23px; font-weight:700; color:{lc if tone != 'sl' else '#E2E8F0'};">{esc(name)}</span>{soft_tag(how, tone if tone != 'sl' else 'em')}</div>
    <div class="t" style="font-size:20px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(why)}</div>
  </div>
</div>"""
    tree = f"""
<div class="card box" style="padding:18px 22px; display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#94A3B8;">{esc(s.r('根目錄'))}</span>
  {files}
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:23px; line-height:1.5;')}
{tree}
{strip(s.r('對應'), '#38BDF8', 23)}"""
    return frame(n, total, s.d["label"], "eb-bl", "記憶怎麼不腐爛？ →", SW, glow("g-bl", "top:-240px; right:-240px;"), main, s.series["name"])


def a3_antirot(s: Slide, n, total):
    h1, src1 = s.parts("招一標題")
    chain = f"""
<div style="display:grid; grid-template-columns: 1fr 50px 1fr; gap:8px; align-items:center; margin-top:8px;">
  <div class="node n-dim" style="padding:10px 14px;"><span class="t strike" style="font-size:22px; color:#CBD5E1;">{esc(s.r('舊事實'))}</span></div>
  {arrow_right('#34D399', 46)}
  <div class="node n-em" style="padding:10px 14px;"><span class="t" style="font-size:22px; font-weight:700; color:#A7F3D0;">{esc(s.r('新事實'))}</span></div>
</div>"""
    def card(title_key, desc_key, tone, extra=""):
        a, b = s.parts(title_key)
        cls, mc, lc, _ = COLORS[tone]
        return f"""
<div class="card {cls} box" style="padding:16px 22px;">
  <div class="row" style="flex-wrap:wrap; gap:10px;"><span class="t" style="font-size:25px; font-weight:700; color:{lc};">{esc(a)}</span>{soft_tag(b, tone)}</div>
  {extra}
  <div class="t" style="font-size:20px; color:#CBD5E1; line-height:1.5; margin-top:8px;">{esc(s.r(desc_key))}</div>
</div>"""
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">
  {card('招一標題', '招一說明', 'em', chain)}
  {card('招二標題', '招二說明', 'vi')}
  {card('鎖標題', '鎖說明', 'am')}
</div>
{strip(s.r('所以呢'), '#FBBF24', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", "糾正怎麼只教一次？ →", SW, glow("g-vi", "bottom:-260px; right:-260px;"), main, s.series["name"])


def a3_goal(s: Slide, n, total):
    a_h, a_s = s.parts("甲標題")
    custs = s.parts("甲客戶")
    agents = "".join(f'<div class="node n-co" style="padding:8px 10px; text-align:center;"><span class="t" style="font-size:20px; color:#FECDD3; font-weight:700;">{esc(c)}</span><div class="t" style="font-size:20px; color:#FB7185;">✎</div></div>' for c in custs)
    left = f"""
<div class="card c-co box" style="padding:16px 18px; display:flex; flex-direction:column; gap:10px;">
  {lead_sub(a_h + '｜' + a_s, 22, 20, '#FECDD3', '#CBD5E1')}
  <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px;">{agents}</div>
  <div class="t" style="font-size:20px; color:#FDA4AF; line-height:1.45;">✗ {esc(s.r('甲結果'))}</div>
</div>"""
    b_h, b_s = s.parts("乙標題")
    one = f'<div class="node n-em" style="padding:10px; text-align:center;"><span class="t" style="font-size:22px; font-weight:700; color:#A7F3D0;">✎ {esc(s.r('乙代理'))}</span></div>'
    left_r = f"""
<div class="card c-em box" style="padding:16px 18px; display:flex; flex-direction:column; gap:10px;">
  {lead_sub(b_h + '｜' + b_s, 22, 20, '#A7F3D0', '#CBD5E1')}
  {one}
  <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px;">{''.join(f'<div class="node" style="padding:6px; text-align:center;"><span class="t" style="font-size:20px; color:#A7F3D0;">✓ {esc(c)}</span></div>' for c in custs)}</div>
  <div class="t" style="font-size:20px; color:#A7F3D0; line-height:1.45;">✓ {esc(s.r('乙結果'))}</div>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:22px; line-height:1.5;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; align-items:stretch;">{left}{left_r}</div>
{strip(s.r('所以呢'), '#34D399', 24)}"""
    return frame(n, total, s.d["label"], "eb-co", "三點帶走 →", SW, glow("g-co", "top:-240px; left:-240px;"), main, s.series["name"])


def a3_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "em")



# ================================================================ 共用：第 2 張懶人清單（四則共用）

SWIPES = {
    ("always-on-sleep-wake-event-inbox", "checklist"): "為什麼要這樣做？ →",
    ("always-on-deferred-approval-toctou", "checklist"): "為什麼要這樣做？ →",
    ("always-on-discernment-start-quiet", "checklist"): "它為什麼愛插嘴？ →",
    ("always-on-memory-anti-rot", "checklist"): "全塞進資料庫會怎樣？ →",
    ("always-on-memory-anti-rot", "incidents"): "記憶該怎麼分？ →",
}


def check_box(color="#34D399", size=34) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 34 34" style="flex-shrink:0;"><rect x="2" y="2" width="30" height="30" rx="8" fill="rgba(6,78,59,0.55)" stroke="{color}" stroke-width="3"/>'
            f'<path d="M9 17 L15 23 L25 11" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def checklist(s: Slide, n, total):
    """rows「清單一…」＝「動作｜一句說明｜標籤（可省）」；可選「所以呢」（綠條）、「濾鏡」（琥珀條：本站推論｜說明）。"""
    items = ""
    for k in s.keys("清單"):
        ps = s.parts(k)
        lead, sub = ps[0], ps[1]
        tg = ""
        if len(ps) > 2:
            tg = soft_tag(ps[2], "am" if "推論" in ps[2] else "bl")
        items += f"""
<div class="card box" style="padding:14px 22px; display:flex; gap:18px; align-items:flex-start;">
  <div style="padding-top:2px;">{check_box()}</div>
  <div style="flex:1;"><div style="display:flex; align-items:center; justify-content:space-between; gap:12px;"><span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(lead)}</span>{tg}</div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(sub)}</div></div>
</div>"""
    foot = ""
    if s.has("濾鏡"):
        a, b = s.parts("濾鏡")
        foot += f'<div class="card c-am box" style="padding:14px 22px;"><span class="t" style="font-size:21px; color:#FDE68A; line-height:1.5;"><b>{esc(a)}</b>　{esc(b)}</span></div>'
    if s.has("所以呢"):
        foot += strip(s.r("所以呢"), "#34D399", 24)
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{items}</div>
{foot}"""
    sw = SWIPES.get((s.spec.get("concept"), "checklist"), "為什麼？ →")
    return frame(n, total, s.d["label"], "eb-em", sw, SW, glow("g-em", "top:-240px; right:-240px;"), main, s.series["name"])


# ================================================================ 第 4 則：always-on-memory-anti-rot ＋ goal-engineering


def a4_cover(s: Slide, n, total):
    stack = ""
    for i, k in enumerate(s.keys("左卡摘要")):
        txt = s.r(k)
        bad = i == len(s.keys("左卡摘要")) - 1
        stack += (f'<div class="node {"n-co" if bad else ""}" style="padding:8px 14px;"><span class="t" style="font-size:21px; color:{"#FECDD3" if bad else "#CBD5E1"}; line-height:1.4;">{esc(txt)}</span></div>')
    left = f"""
<div class="card c-co box" style="padding:22px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="tag t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.4;">{esc(s.r('左卡內容'))}</span>
  {stack}
  <span class="tag t" style="color:#4C0519; background:#FB7185; align-self:flex-start; margin-top:4px;">{esc(s.r('左卡結果'))}</span>
</div>"""
    rules = ""
    for k in s.keys("右卡規則"):
        rules += (f'<div class="node n-em" style="padding:12px 16px; display:flex; align-items:center; gap:12px;">'
                  f'<span class="t" style="font-size:22px; color:#34D399;">✓</span>'
                  f'<span class="t" style="font-size:22px; font-weight:700; color:#A7F3D0; line-height:1.4;">{esc(s.r(k))}</span></div>')
    right = f"""
<div class="card c-em box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="tag t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  {rules}
</div>"""
    main = f"""
<div>
  <div class="h1 t" style="font-size:66px;">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{left}{right}</div>
"""
    glows = glow("g-co", "top:-220px; left:-240px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-bl", "先看懶人清單 →", "#7DD3FC", glows, main)



BUILDERS = {
    "always-on-sleep-wake-event-inbox": [a1_cover, checklist, a1_incidents, a1_handler, a1_worker, a1_durable, a1_takeaway],
    "always-on-deferred-approval-toctou": [a2_cover, checklist, a2_deferred, a2_toctou, a2_defenses, a2_insider, a2_repobot, a2_takeaway],
    "always-on-discernment-start-quiet": [a3_cover, checklist, a3_judge, a3_exits, a3_earn, a3_takeaway],
    "always-on-memory-anti-rot": [a4_cover, checklist, a1_incidents, a3_memory, a3_antirot, a3_goal, a3_takeaway],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

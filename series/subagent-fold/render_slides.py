"""系列「該不該拆 Subagent？」（subagent-fold）的版型：Dark Org-Chart Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。
語意色（philosophy.md）：珊瑚＝拆成 subagent／摘要／掉的細節；綠＝單一 loop；紫＝skill 與知識；藍＝tool 與 harness；琥珀＝冷靜濾鏡。
用法：uv run python series/subagent-fold/render_slides.py out/subagent-fold/<觀念>/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, Slide, badge_card, esc, frame, glow, heading, marked, note, recap,  # noqa: E402
                   run, strip, takeaway)

CSS = """
.node { background: rgba(19,26,38,0.95); border: 1.5px solid rgba(148,163,184,0.28); border-radius: 16px; padding: 14px 16px; text-align: center; }
.n-co { border-color: rgba(251,113,133,0.5); background: rgba(76,5,25,0.35); }
.n-em { border-color: rgba(52,211,153,0.5); background: rgba(6,78,59,0.3); }
.n-vi { border-color: rgba(167,139,250,0.5); background: rgba(46,16,101,0.35); }
.n-bl { border-color: rgba(56,189,248,0.5); background: rgba(8,47,73,0.4); }
.n-dim { border-style: dashed; border-color: rgba(148,163,184,0.3); background: rgba(15,23,42,0.6); }
.memo { background: #FEF3C7; color: #451A03; border-radius: 6px; padding: 16px 20px; box-shadow: 0 8px 24px rgba(0,0,0,0.45); transform: rotate(-2deg); }
.docline { display:flex; align-items:center; gap:12px; padding: 12px 14px; border-radius: 10px; background: rgba(6,9,17,0.6); border: 1px solid rgba(148,163,184,0.16); }
.strike { text-decoration: line-through; text-decoration-color: #FB7185; text-decoration-thickness: 3px; }
"""

SERIES_SWIPE = "#8391A7"


def lead_sub(text: str, lead_size=26, sub_size=21, lead_col="#F8FAFC", sub_col="#CBD5E1", align="center") -> str:
    parts = [p.strip() for p in text.split("｜")]
    sub = f'<div class="t" style="font-size:{sub_size}px; color:{sub_col}; line-height:1.4; margin-top:4px;">{esc(parts[1])}</div>' if len(parts) > 1 else ""
    return f'<div style="text-align:{align};"><div class="t" style="font-size:{lead_size}px; font-weight:700; color:{lead_col}; line-height:1.35;">{esc(parts[0])}</div>{sub}</div>'


def lost_line(text: str, size=23) -> str:
    """掉落的那一行：虛線珊瑚框，字照常可讀，右邊貼一張「沒寫進…」的標籤。"""
    what, tag = [p.strip() for p in text.split("｜")]
    return (f'<div class="docline" style="border:2px dashed rgba(251,113,133,0.7); background:rgba(76,5,25,0.35); flex-wrap:wrap;">'
            f'<span class="t ng" style="font-size:{size}px;">✗</span><span class="t" style="font-size:{size}px; color:#FECDD3; font-weight:700;">{esc(what)}</span>'
            f'<span class="pill t" style="color:#4C0519; background:#FB7185; margin-left:auto;">{esc(tag)}</span></div>')


def arrow_down(color="#64748B", h=34) -> str:
    return f'<svg width="30" height="{h}" viewBox="0 0 30 {h}" style="display:block; margin:0 auto;"><path d="M15 2 V{h - 10}" stroke="{color}" stroke-width="4" stroke-linecap="round"/><path d="M6 {h - 16} L15 {h - 5} L24 {h - 16}" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def arrow_right(color="#64748B", w=60) -> str:
    return f'<svg width="{w}" height="30" viewBox="0 0 {w} 30" style="display:block;"><path d="M2 15 H{w - 10}" stroke="{color}" stroke-width="4" stroke-linecap="round"/><path d="M{w - 16} 6 L{w - 5} 15 L{w - 16} 24" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


# ================================================================ 第 1 則：subagent-boundary-lossy-handoff ＋ single-loop-progressive-disclosure


def h1_cover(s: Slide, n, total):
    l1, l2 = s.parts("左卡步驟")
    r1, r2 = s.parts("右卡步驟")
    left = f"""
<div class="card c-co box" style="padding:24px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <div class="node"><span class="t" style="font-size:25px; color:#E2E8F0;">{esc(l1)}</span></div>
  {arrow_down('#FB7185', 28)}
  <div style="display:flex; justify-content:center;"><div class="memo box"><span class="t" style="font-size:34px; font-weight:700;">{esc(l2)}</span></div></div>
  {lost_line(s.r('左卡掉落'), 23)}
  <div class="t" style="font-size:24px; color:#FECDD3; line-height:1.45;">{esc(s.r('左卡結果'))}</div>
</div>"""
    right = f"""
<div class="card c-em box" style="padding:24px 22px; display:flex; flex-direction:column; gap:12px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="pill t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  <div class="node n-em"><span class="t" style="font-size:25px; color:#E2E8F0;">{esc(r1)}</span></div>
  {arrow_down('#34D399', 28)}
  <div class="docline" style="border-color:rgba(52,211,153,0.45);"><span class="t ok" style="font-size:24px;">✓</span><span class="t" style="font-size:24px; color:#A7F3D0;">{esc(r2)}</span></div>
  <div class="docline" style="border-color:rgba(52,211,153,0.45);"><span class="t ok" style="font-size:24px;">✓</span><span class="t" style="font-size:24px; color:#A7F3D0;">{esc(s.r('右卡結果'))}</span></div>
</div>"""
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:start;">{left}{right}</div>
"""
    glows = glow("g-co", "top:-200px; left:-220px;") + glow("g-em", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-vi", "右滑看交接怎麼掉 →", "#C4B5FD", glows, main)


def h1_orgchart(s: Slide, n, total):
    top = s.r("頂層")
    lows = [s.r(k) for k in ("下層一", "下層二", "下層三")]
    low_html = "".join(f'<div class="node n-co" style="padding:14px 10px;">{lead_sub(x, 23, 20, "#FECDD3", "#CBD5E1")}</div>' for x in lows)
    low_html += f'<div class="node n-dim" style="display:flex; align-items:center; justify-content:center;"><span class="t" style="font-size:23px; font-weight:700; color:#FDA4AF;">{esc(s.r("下層其餘"))}</span></div>'
    chart = f"""
<div class="card box" style="padding:26px 26px 22px; display:flex; flex-direction:column; align-items:stretch; gap:0;">
  <div style="display:flex; justify-content:center;"><div class="node" style="min-width:420px;">{lead_sub(top, 26, 20)}</div></div>
  <svg width="888" height="56" viewBox="0 0 888 56" style="display:block; margin:0 auto;">
    <path d="M444 0 V22 M111 22 H777 M111 22 V56 M333 22 V56 M555 22 V56 M777 22 V56" stroke="#64748B" stroke-width="3" fill="none"/>
  </svg>
  <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:14px;">{low_html}</div>
</div>"""
    case = badge_card(s.r("案例標題"), s.r("案例內文"), "", "co", title_size=25, pad="22px 28px")
    main = f"""
{heading(s, hl='co', sub_style='font-size:26px;')}
{chart}
{case}
{strip(s.r('所以呢'), '#34D399', 25)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "交接時掉了什麼？ →", SERIES_SWIPE, glow("g-co", "top:-240px; right:-240px;"), main, s.series["name"])


def h1_memo(s: Slide, n, total):
    sh, sb = s.parts("軟體標題")
    ah, ab = s.parts("agent標題")
    packet = "".join(f'<div style="height:14px; border-radius:4px; background:rgba(125,211,252,{a});"></div>' for a in (0.75, 0.6, 0.75, 0.5))
    lane1 = f"""
<div class="card c-bl box" style="padding:22px 26px; display:grid; grid-template-columns: 300px 1fr; gap:22px; align-items:center;">
  <div>{lead_sub(sh + '｜' + sb, 26, 21, '#7DD3FC', '#CBD5E1', 'left')}</div>
  <div style="display:grid; grid-template-columns: 1fr 70px 1fr; align-items:center; gap:8px;">
    <div style="display:flex; flex-direction:column; gap:6px; padding:12px; border:1px solid rgba(56,189,248,0.4); border-radius:10px;">{packet}</div>
    {arrow_right('#38BDF8', 66)}
    <div style="display:flex; flex-direction:column; gap:6px; padding:12px; border:1px solid rgba(56,189,248,0.4); border-radius:10px;">{packet}</div>
  </div>
</div>
<div class="t" style="font-size:22px; color:#BAE6FD; margin:-8px 0 0 6px;">✓ {esc(s.r('軟體內容'))}</div>"""
    lane2 = f"""
<div class="card c-co box" style="padding:22px 26px; display:flex; flex-direction:column; gap:14px;">
  <div>{lead_sub(ah + '｜' + ab, 26, 21, '#FDA4AF', '#CBD5E1', 'left')}</div>
  <div style="display:grid; grid-template-columns: 1fr 80px 210px; align-items:center; gap:10px;">
    <div style="display:flex; flex-direction:column; gap:10px;">
      <div class="docline"><span class="t ok" style="font-size:22px;">●</span><span class="t" style="font-size:23px; color:#E2E8F0;">{esc(s.r('原文一'))}</span></div>
      {lost_line(s.r('原文二'), 22)}
    </div>
    {arrow_right('#FB7185', 76)}
    <div style="display:flex; justify-content:center;"><div class="memo box" style="padding:18px 26px;"><span class="t" style="font-size:36px; font-weight:700;">{esc(s.r('摘要內容'))}</span></div></div>
  </div>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:16px;">{lane1}{lane2}</div>
{strip(s.r('所以呢'), '#FB7185', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "還有哪些毛病？ →", SERIES_SWIPE, glow("g-co", "top:200px; left:-300px;"), main, s.series["name"])


def h1_five(s: Slide, n, total):
    items = []
    for i, k in enumerate(("毛病一", "毛病二", "毛病三", "毛病四", "毛病五")):
        name, body = s.parts(k)
        first = i == 0
        tag = f'<span class="pill t" style="color:#4C0519; background:#FB7185; margin-left:12px;">{esc(s.r("標記"))}</span>' if first else ""
        big = ""
        if k == "毛病五":
            big = f'<div style="display:flex; align-items:baseline; gap:14px; margin-top:8px;"><span class="t mono" style="font-size:44px; font-weight:700; color:#34D399; white-space:nowrap;">約快 2 倍</span><span class="pill t" style="color:#451A03; background:#FBBF24;">{esc(s.r("案例註"))}</span></div>'
        items.append(f"""
<div class="card {'c-co' if first else ''} box" style="padding:{'20px 26px' if first else '15px 26px'}; display:flex; gap:18px; align-items:flex-start;">
  <span class="t" style="font-size:24px; color:{'#FB7185' if first else '#94A3B8'}; flex-shrink:0; line-height:1.4;">●</span>
  <div style="flex:1;"><div style="display:flex; align-items:center;"><span class="t" style="font-size:{28 if first else 26}px; font-weight:700; color:{'#FECDD3' if first else '#F8FAFC'};">{esc(name)}</span>{tag}</div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(body)}</div>{big}</div>
</div>""")
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:11px;">{''.join(items)}</div>"""
    return frame(n, total, s.d["label"], "eb-co", "那為什麼當初要拆？ →", SERIES_SWIPE, glow("g-co", "bottom:-260px; right:-260px;"), main, s.series["name"])


def h1_disclosure(s: Slide, n, total):
    d1, d2 = s.parts("定義")
    loaded = []
    for k, tone, ic in (("載入一", "vi", "▼"), ("載入二", "bl", "▶")):
        name, how = s.parts(k)
        col = COLORS[tone][1]
        loaded.append(f"""
<div class="node n-{tone} box" style="text-align:left; display:flex; align-items:center; gap:14px; padding:16px 20px;">
  <span class="t" style="font-size:22px; color:{col};">{ic}</span>
  <span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>
  <span class="t" style="font-size:22px; color:{COLORS[tone][2]}; margin-left:auto;">{esc(how)}</span>
</div>""")
    un_name, un_how = s.parts("未用")
    loaded.append(f"""
<div class="node n-dim box" style="text-align:left; display:flex; align-items:center; gap:14px; padding:16px 20px;">
  <span class="t" style="font-size:22px; color:#94A3B8;">○</span>
  <span class="t" style="font-size:24px; font-weight:700; color:#94A3B8;">{esc(un_name)}</span>
  <span class="t" style="font-size:21px; color:#94A3B8; margin-left:auto;">{esc(un_how)}</span>
</div>""")
    window = f"""
<div class="card c-vi box" style="padding:22px 24px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; align-items:center; justify-content:space-between; gap:12px;">
    <span class="t mono" style="font-size:21px; font-weight:700; color:#C4B5FD;">context</span>
    <span class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(s.r('提問'))}</span>
  </div>
  <div class="t" style="font-size:21px; color:#DDD6FE; line-height:1.45; padding:12px 16px; border-radius:12px; background:rgba(6,9,17,0.55);">{esc(s.r('常駐'))}</div>
  {''.join(loaded)}
</div>"""
    defs = f"""
<div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
  <div class="t" style="font-size:21px; color:#DDD6FE; padding:12px 18px; border-radius:12px; border:1px solid rgba(167,139,250,0.35);">{esc(d1)}</div>
  <div class="t" style="font-size:21px; color:#BAE6FD; padding:12px 18px; border-radius:12px; border:1px solid rgba(56,189,248,0.35);">{esc(d2)}</div>
</div>"""
    main = f"""
{heading(s, hl='vi', sub_style='font-size:25px;')}
{defs}
{window}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "loop 怎麼跑？ →", SERIES_SWIPE, glow("g-vi", "top:-220px; right:-220px;"), main, s.series["name"])


def h1_loop(s: Slide, n, total):
    steps = [s.r(k) for k in ("步驟一", "步驟二", "步驟三", "步驟四")]
    tones = ["em", "em", "bl", "em"]
    cells = []
    for i, (st, tone) in enumerate(zip(steps, tones), 1):
        cells.append(f'<div class="node n-{tone} box" style="padding:18px 16px; display:flex; align-items:center; gap:14px; text-align:left;"><span class="t mono" style="font-size:24px; font-weight:700; color:{COLORS[tone][1]};">{i}</span>{lead_sub(st, 24, 20, "#F8FAFC", COLORS[tone][2], "left")}</div>')
    loop = f"""
<div class="card box" style="padding:26px 26px; position:relative;">
  <div style="display:grid; grid-template-columns: 1fr 64px 1fr; grid-template-rows: auto 52px auto; align-items:center;">
    {cells[0]}<div style="display:flex; justify-content:center;">{arrow_right('#34D399', 54)}</div>{cells[1]}
    <div style="display:flex; justify-content:center; transform:rotate(180deg);">{arrow_down('#34D399', 44)}</div><div></div><div style="display:flex; justify-content:center;">{arrow_down('#38BDF8', 44)}</div>
    {cells[3]}<div style="display:flex; justify-content:center; transform:rotate(180deg);">{arrow_right('#34D399', 54)}</div>{cells[2]}
  </div>
</div>"""
    hh, hb = s.parts("harness")
    harness = f"""
<div class="card c-bl box" style="padding:22px 28px;">
  <div class="t" style="font-size:26px; font-weight:700; color:#7DD3FC;">{esc(hh)}</div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.55; margin-top:8px;">{esc(hb)}</div>
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
{loop}
{harness}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "證據有多硬？ →", SERIES_SWIPE, glow("g-em", "top:-240px; left:-240px;") + glow("g-bl", "bottom:-260px; right:-260px;"), main, s.series["name"])


def h1_filters(s: Slide, n, total):
    cards = []
    for i, k in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        cards.append(f"""
<div class="card c-am box" style="padding:20px 28px;">
  <div style="display:flex; align-items:center; gap:14px;">
    <span class="num-badge t" style="color:#451A03; background:#FBBF24;">{i:02d}</span>
    <span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r(k + '標題'))}</span>
    <span class="pill t" style="margin-left:auto; color:#FDE68A; border:1.5px solid rgba(251,191,36,0.6);">{esc(s.r(k + '標籤'))}</span>
  </div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.55; margin-top:10px;">{esc(s.r(k + '內文'))}</div>
</div>""")
    main = f"""
{heading(s, hl='am', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:14px;">{''.join(cards)}</div>
{strip(s.r('保留'), '#FBBF24', 23)}"""
    return frame(n, total, s.d["label"], "eb-am", "30 秒複習 →", SERIES_SWIPE, glow("g-am", "top:-240px; right:-240px;"), main, s.series["name"])


def h1_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "em")


# ================================================================ 第 2 則：judgment-skill-hard-rules-tool-code

DEST_TONE = {"模型": "vi", "skills": "vi", "tools 內部": "bl", "tools": "bl", "不需要了": "sl"}


def h2_cover(s: Slide, n, total):
    left = f"""
<div class="card c-co box" style="padding:26px 24px; display:flex; flex-direction:column; gap:16px;">
  <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <div class="term" style="font-size:22px; color:#FECDD3; line-height:1.5;"><span class="t">{esc(s.r('左卡內容'))}</span></div>
  <div class="t" style="font-size:64px; font-weight:700; color:#FB7185; text-align:center; padding:10px 0;">{esc(s.r('左卡圖示'))}</div>
  <div class="t" style="font-size:24px; color:#FECDD3; line-height:1.45; font-weight:700;">{esc(s.r('左卡結語'))}</div>
</div>"""
    right = f"""
<div class="card c-bl box" style="padding:26px 24px; display:flex; flex-direction:column; gap:16px; box-shadow:0 0 50px rgba(56,189,248,0.12);">
  <span class="pill t" style="color:#082F49; background:#38BDF8; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  <div class="term" style="font-size:22px; color:#BAE6FD; line-height:1.5;"><span class="t">{esc(s.r('右卡內容'))}</span></div>
  <div class="t" style="font-size:64px; font-weight:700; color:#38BDF8; text-align:center; padding:10px 0;">{esc(s.r('右卡圖示'))}</div>
  <div class="t" style="font-size:24px; color:#BAE6FD; line-height:1.45; font-weight:700;">{esc(s.r('右卡結語'))}</div>
</div>"""
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>
<div class="note t" style="font-size:21px;">{esc(s.r('示意註'))}</div>"""
    glows = glow("g-co", "top:-200px; left:-220px;") + glow("g-bl", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-vi", "右滑看 tool 怎麼擋 →", "#C4B5FD", glows, main)


def h2_recap(s: Slide, n, total):
    return recap(s, n, total)


def h2_moves(s: Slide, n, total):
    piles = []
    for i, tone in ((1, "vi"), (2, "bl"), (3, "sl")):
        cn = {1: "一", 2: "二", 3: "三"}[i]
        head, dest = s.parts(f"堆{cn}標題")
        _, c, light, dark = COLORS[tone]
        chip_bg = c if tone != "sl" else "#334155"
        chip_fg = dark if tone != "sl" else "#F8FAFC"
        items = []
        for k in (f"堆{cn}項一", f"堆{cn}項二"):
            what, where = s.parts(k)
            items.append(f'<div style="display:flex; flex-direction:column; gap:2px;"><span class="t" style="font-size:22px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(what)}</span><span class="t" style="font-size:20px; color:#94A3B8; line-height:1.4;">→ {esc(where)}</span></div>')
        piles.append(f"""
<div class="card {COLORS[tone][0] if tone != 'sl' else ''} box" style="padding:16px 22px; display:grid; grid-template-columns: 230px 1fr; gap:20px; align-items:center;">
  <div style="display:flex; flex-direction:column; gap:8px;"><span class="t" style="font-size:25px; font-weight:700; color:{light if tone != 'sl' else '#E2E8F0'};">{esc(head)}</span>
  <span class="t" style="font-size:21px; font-weight:700; color:{chip_fg}; background:{chip_bg}; padding:6px 12px; border-radius:10px; align-self:flex-start; white-space:nowrap;">{esc(dest)}</span></div>
  <div style="display:flex; flex-direction:column; gap:10px;">{''.join(items)}</div>
</div>""")
    main = f"""
{heading(s, hl='vi', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{''.join(piles)}</div>
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "團隊要交什麼？ →", SERIES_SWIPE, glow("g-vi", "top:-240px; right:-240px;"), main, s.series["name"])


def h2_refund(s: Slide, n, total):
    lines = []
    for k in s.keys("對話"):
        who, msg = s.parts(k)
        is_tool = "tool" in who
        ok = is_tool and "已送出" in msg
        col = "#38BDF8" if is_tool else "#34D399"
        msg_col = "#A7F3D0" if ok else ("#FECDD3" if is_tool else "#E2E8F0")
        lines.append(f"""
<div style="display:flex; gap:16px; align-items:flex-start; {'padding-left:56px;' if is_tool else ''}">
  <span class="t mono" style="font-size:21px; font-weight:700; color:{col}; white-space:nowrap; min-width:140px;">{esc(who)}</span>
  <span class="t" style="font-size:24px; color:{msg_col}; line-height:1.45; {'font-weight:700;' if is_tool else ''}">{esc(msg)}</span>
</div>""")
    log = f'<div class="card box" style="padding:24px 26px; display:flex; flex-direction:column; gap:16px; background:#05080F;">{"".join(lines)}</div>'
    main = f"""
{heading(s, hl='bl', sub_style='font-size:25px;')}
{log}
{strip(s.r('所以呢'), '#38BDF8', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "權限也一樣 →", SERIES_SWIPE, glow("g-bl", "top:-240px; left:-240px;"), main, s.series["name"])


def h2_perm(s: Slide, n, total):
    u1n, u1p = s.parts("使用者一")
    u2n, u2p = s.parts("使用者二")
    tn, tc = s.parts("工具")
    user = lambda nme, perm: f'<div class="node box" style="padding:16px;">{lead_sub(nme + "｜" + perm, 27, 22)}</div>'
    res = lambda key, tone: f'<div class="node n-{tone} box" style="padding:16px;"><span class="t" style="font-size:25px; font-weight:700; color:{COLORS[tone][2]};">{esc(s.r(key))}</span></div>'
    diagram = f"""
<div class="card box" style="padding:26px 24px; display:grid; grid-template-columns: 220px 50px 1fr 50px 250px; align-items:center; gap:6px;">
  <div style="display:flex; flex-direction:column; gap:40px;">{user(u1n, u1p)}{user(u2n, u2p)}</div>
  <div>{arrow_right('#64748B', 46)}</div>
  <div style="display:flex; flex-direction:column; gap:12px;">
    <div class="node n-em box" style="padding:14px;"><span class="t" style="font-size:26px; font-weight:700; color:#A7F3D0;">{esc(s.r('迴圈'))}</span></div>
    {arrow_down('#38BDF8', 30)}
    <div class="node n-bl box" style="padding:14px;">{lead_sub(tn + "｜" + tc, 24, 20, "#F8FAFC", "#BAE6FD")}</div>
  </div>
  <div>{arrow_right('#38BDF8', 46)}</div>
  <div style="display:flex; flex-direction:column; gap:40px;">{res('結果一', 'em')}{res('結果二', 'co')}</div>
</div>"""
    alt = f'<div class="docline" style="border:2px dashed rgba(148,163,184,0.4); justify-content:center;"><span class="t ng" style="font-size:24px;">✗</span><span class="t" style="font-size:24px; color:#CBD5E1; font-weight:700;">{esc(s.r("對照"))}</span></div>'
    main = f"""
{heading(s, hl='bl')}
{diagram}
{alt}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "tool 要切多細？ →", SERIES_SWIPE, glow("g-bl", "bottom:-240px; right:-240px;"), main, s.series["name"])


def h2_intent(s: Slide, n, total):
    chips = "".join(f'<span class="code-chip t" style="font-size:24px;">{esc(x)}</span>' for x in s.parts("左工具"))
    left = f"""
<div class="card c-co box" style="padding:24px 22px; display:flex; flex-direction:column; gap:14px;">
  <span class="t" style="font-size:28px; font-weight:700; color:#FDA4AF;">{esc(s.r('左標題'))}</span>
  <div style="display:flex; flex-direction:column; gap:10px; align-items:flex-start;">{chips}</div>
  <div class="t" style="font-size:24px; color:#FECDD3; line-height:1.45;">? {esc(s.r('左結語'))}</div>
</div>"""
    right = f"""
<div class="card c-em box" style="padding:24px 22px; display:flex; flex-direction:column; gap:14px;">
  <span class="t" style="font-size:28px; font-weight:700; color:#6EE7B7;">{esc(s.r('右標題'))}</span>
  <div style="border:2px solid rgba(52,211,153,0.55); border-radius:14px; padding:12px 14px; display:flex; flex-direction:column; gap:8px;">
    <span class="code-chip t" style="font-size:24px; color:#A7F3D0; align-self:flex-start;">{esc(s.r('右工具'))}</span>
    <span class="t" style="font-size:20px; color:#CBD5E1;">{esc(s.r('右內部'))}</span>
  </div>
  <div class="t" style="font-size:24px; color:#A7F3D0; line-height:1.45;">✓ {esc(s.r('右結語'))}</div>
</div>"""
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{left}{right}</div>
{strip(s.r('警示'), '#FBBF24', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "其他東西放哪？ →", SERIES_SWIPE, glow("g-em", "bottom:-240px; right:-240px;"), main, s.series["name"])


def h2_carriers(s: Slide, n, total):
    cards = []
    for k, tone in (("載體一", "bl"), ("載體二", "vi"), ("載體三", "am")):
        name, when = s.parts(k)
        _, c, light, dark = COLORS[tone]
        cards.append(f"""
<div class="card {COLORS[tone][0]} box" style="padding:20px 26px; display:grid; grid-template-columns: 210px 1fr; gap:20px; align-items:center;">
  <span class="t" style="font-size:28px; font-weight:700; color:{dark}; background:{c}; padding:10px 16px; border-radius:14px; text-align:center;">{esc(name)}</span>
  <span class="t" style="font-size:24px; color:{light}; line-height:1.45;">{esc(when)}</span>
</div>""")
    main = f"""
{heading(s, hl='am', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:14px;">{''.join(cards)}</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
  <div class="card c-em box" style="padding:18px 22px; display:flex; flex-direction:column; gap:8px;">
    <span class="t" style="font-size:22px; font-weight:700; color:#6EE7B7;">✓ 知識庫兩種放法</span>
    <span class="t" style="font-size:21px; color:#D1FAE5; line-height:1.45;">{esc(s.r('放法一'))}</span>
    <span class="t" style="font-size:21px; color:#D1FAE5; line-height:1.45;">{esc(s.r('放法二'))}</span>
  </div>
  <div class="card c-co box" style="padding:18px 22px; display:flex; flex-direction:column; gap:8px;">
    <span class="t" style="font-size:22px; font-weight:700; color:#FDA4AF;">✗ 要避免</span>
    <span class="t" style="font-size:21px; color:#FECDD3; line-height:1.45;">{esc(s.r('避免'))}</span>
    <span class="t" style="font-size:20px; color:#94A3B8; line-height:1.45;">{esc(s.r('避免理由'))}</span>
  </div>
</div>"""
    return frame(n, total, s.d["label"], "eb-am", "30 秒複習 →", SERIES_SWIPE, glow("g-am", "top:-240px; right:-240px;"), main, s.series["name"])


def h2_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "bl")


# ================================================================ 第 3 則：conway-law-agent-org-chart ＋ subagent-fold-eval-gated-migration


def h3_cover(s: Slide, n, total):
    teams = s.parts("左卡團隊")
    agents = s.parts("右卡元件")
    def column(title, items, tone, title_col):
        nodes = "".join(f'<div class="node n-{tone} box" style="padding:12px 10px;"><span class="t" style="font-size:22px; font-weight:700; color:#F8FAFC;">{esc(x)}</span></div>' for x in items)
        return f"""
<div class="card box" style="padding:22px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="t" style="font-size:25px; font-weight:700; color:{title_col}; text-align:center;">{esc(title)}</span>
  {nodes}
</div>"""
    left = column(s.r("左卡標題"), teams, "dim", "#CBD5E1")
    right = column(s.r("右卡標題"), agents, "co", "#FDA4AF")
    mirror = f'<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; gap:10px;">{arrow_right("#A78BFA", 80)}<span class="t" style="font-size:22px; font-weight:700; color:#C4B5FD;">照抄</span></div>'
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'vi')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 120px 1fr; gap:10px; align-items:stretch;">{left}{mirror}{right}</div>
{strip(s.r('鏡像說明'), '#A78BFA', 24)}
<div class="note t" style="font-size:21px;">{esc(s.r('示意註'))}</div>"""
    glows = glow("g-vi", "top:-200px; left:-220px;") + glow("g-co", "bottom:-200px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-vi", "右滑看為什麼會這樣 →", "#C4B5FD", glows, main)


def h3_recap(s: Slide, n, total):
    return recap(s, n, total)


def h3_conway(s: Slide, n, total):
    steps = []
    for i, k in enumerate(("步驟一", "步驟二", "步驟三"), 1):
        steps.append(f'<div class="node box" style="padding:16px 20px; display:flex; gap:16px; align-items:center; text-align:left;"><span class="num-badge t" style="color:#2E1065; background:#A78BFA;">{i}</span><span class="t" style="font-size:23px; color:#E2E8F0; line-height:1.45;">{esc(s.r(k))}</span></div>')
        if i < 3:
            steps.append(arrow_down("#A78BFA", 28))
    flow = f'<div class="card c-vi box" style="padding:22px 24px; display:flex; flex-direction:column; gap:6px;">{"".join(steps)}{arrow_down("#FB7185", 28)}<div class="node n-co box" style="padding:16px 20px;"><span class="t" style="font-size:24px; font-weight:700; color:#FECDD3;">{esc(s.r("結果"))}</span></div></div>'
    main = f"""
{heading(s, hl='vi', sub_style='font-size:24px;')}
{flow}
{strip(s.r('為什麼特別傷'), '#FB7185', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "那怎麼分辨？ →", SERIES_SWIPE, glow("g-vi", "top:-240px; right:-240px;"), main, s.series["name"])


def h3_question(s: Slide, n, total):
    keeps = "".join(f'<div class="t" style="font-size:22px; color:#FDE68A; line-height:1.45;">● {esc(s.r(k))}</div>' for k in ("保留一", "保留二", "保留三"))
    q = f'<div class="card box" style="padding:24px 28px; border:2px solid rgba(167,139,250,0.6); background:rgba(46,16,101,0.35);"><span class="t" style="font-size:30px; font-weight:700; color:#F5F3FF; line-height:1.4;">「{esc(s.r("問題"))}」</span></div>'
    yes = f"""
<div class="card c-am box" style="padding:20px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:25px; font-weight:700; color:#FBBF24;">{esc(s.r('會存在標題'))}</span>
  {keeps}
</div>"""
    no = f"""
<div class="card c-co box" style="padding:20px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:25px; font-weight:700; color:#FB7185;">{esc(s.r('不會存在標題'))}</span>
  <span class="t" style="font-size:22px; color:#FECDD3; line-height:1.45;">✗ {esc(s.r('不會存在內文'))}</span>
</div>"""
    main = f"""
{heading(s, hl='vi')}
{q}
<div style="display:grid; grid-template-columns:1.35fr 1fr; gap:16px; align-items:stretch;">{yes}{no}</div>
<div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.55; padding:0 6px;">{esc(s.r('例子'))}</div>
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "邊界該改，怎麼改？ →", SERIES_SWIPE, glow("g-vi", "bottom:-240px; left:-240px;"), main, s.series["name"])


def h3_reorg(s: Slide, n, total):
    contribs = "".join(f'<span class="pill t" style="color:#2E1065; background:#A78BFA; font-size:22px;">{esc(x)}</span>' for x in s.parts("團隊內容"))
    top = f"""
<div class="card c-vi box" style="padding:20px 24px; display:flex; align-items:center; gap:18px; flex-wrap:wrap;">
  <span class="t" style="font-size:25px; font-weight:700; color:#DDD6FE;">{esc(s.r('團隊標題'))}</span>{contribs}
</div>
{arrow_down('#A78BFA', 30)}
<div class="card c-em box" style="padding:20px 24px;">
  <div class="t" style="font-size:26px; font-weight:700; color:#6EE7B7;">{esc(s.r('中央標題'))}</div>
  <div class="t" style="font-size:22px; color:#D1FAE5; line-height:1.5; margin-top:6px;">{esc(s.r('中央內容'))}</div>
</div>"""
    main = f"""
{heading(s, hl='vi', sub_style='font-size:23px;')}
<div style="display:flex; flex-direction:column; gap:8px;">{top}</div>
<div class="card c-bl box" style="padding:16px 22px;"><span class="t" style="font-size:21px; color:#BAE6FD; line-height:1.5;">{esc(s.r('eval分層'))}</span></div>
<div class="card c-am box" style="padding:16px 22px;"><span class="t" style="font-size:21px; color:#FDE68A; line-height:1.5;">{esc(s.r('氾濫'))}</span></div>"""
    return frame(n, total, s.d["label"], "eb-vi", "那現有的怎麼折？ →", SERIES_SWIPE, glow("g-em", "top:-240px; right:-240px;"), main, s.series["name"])


def h3_migrate(s: Slide, n, total):
    stages = []
    for i, k in enumerate(("階段一", "階段二", "階段三")):
        tag, name, why = s.parts(k)
        stages.append(f"""
<div class="card c-bl box" style="padding:18px 24px; display:grid; grid-template-columns: 64px 1fr; gap:18px; align-items:center;">
  <span class="t mono" style="font-size:36px; font-weight:700; color:#082F49; background:#38BDF8; border-radius:14px; text-align:center; padding:6px 0;">{esc(tag)}</span>
  <div><div class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(name)}</div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45; margin-top:4px;">{esc(why)}</div></div>
</div>""")
        if i < 2:
            stages.append(arrow_down("#38BDF8", 26))
    main = f"""
{heading(s, hl='bl', sub_style='font-size:23px;')}
<div style="display:flex; flex-direction:column; gap:4px;">{''.join(stages)}</div>
{strip(s.r('主規則'), '#FBBF24', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "總分就夠了嗎？ →", SERIES_SWIPE, glow("g-bl", "top:-240px; left:-240px;"), main, s.series["name"])


def h3_score(s: Slide, n, total):
    def score(key, tone):
        lbl, val = s.parts(key)
        return f'<div class="node box" style="padding:16px;"><div class="t" style="font-size:22px; color:#CBD5E1;">{esc(lbl)}</div><div class="t mono" style="font-size:40px; font-weight:700; color:#F8FAFC; margin-top:4px; white-space:nowrap;">{esc(val)}</div></div>'
    def change(key, tone):
        q, mv = s.parts(key)
        c = COLORS[tone]
        return f'<div class="card {c[0]} box" style="padding:14px 20px; display:flex; justify-content:space-between; align-items:center;"><span class="t mono" style="font-size:24px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(q)}</span><span class="t" style="font-size:24px; font-weight:700; color:{c[1]}; white-space:nowrap;">{esc(mv)}</span></div>'
    grid = f"""
<div style="display:grid; grid-template-columns: 1fr 1fr 1.4fr; gap:14px; align-items:stretch;">
  {score('前標題', 'sl')}{score('後標題', 'sl')}
  <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">{change('變失敗', 'co')}{change('變通過', 'em')}</div>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:22px;')}
{grid}
<div class="card c-co box" style="padding:16px 22px;"><span class="t" style="font-size:21px; color:#FECDD3; line-height:1.5;">{esc(s.r('實例'))}</span></div>
{strip(s.r('所以呢'), '#34D399', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "30 秒複習 →", SERIES_SWIPE, glow("g-co", "bottom:-240px; right:-240px;"), main, s.series["name"])


def h3_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], "vi")


BUILDERS = {
    "conway-law-agent-org-chart": [h3_cover, h3_recap, h3_conway, h3_question, h3_reorg, h3_migrate, h3_score, h3_takeaway],
    "judgment-skill-hard-rules-tool-code": [h2_cover, h2_recap, h2_refund, h2_perm, h2_intent, h2_moves, h2_carriers, h2_takeaway],
    "subagent-boundary-lossy-handoff": [h1_cover, h1_orgchart, h1_memo, h1_five, h1_disclosure, h1_loop, h1_filters, h1_takeaway],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

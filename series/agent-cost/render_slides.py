"""系列「AI Coding Agent 帳單拆解」（agent-cost）的版型：Dark Ledger Editorial × Bento，1080×1350。

共用核心 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯），腳本只寫結構文字（翻頁提示、軸刻度）。
語意色見 philosophy.md：珊瑚＝燒錢的地方；綠＝省下來、可行的防禦；琥珀＝前提與代價；藍＝中性對照。
用法：uv run python series/agent-cost/render_slides.py out/agent-cost/<觀念>/_build/spec.json
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, TRACK_W, Slide, esc, frame, glow, heading, marked, note, recap, run,  # noqa: E402
                   strip, takeaway)

CSS = """
.chip-w { display:inline-block; font-size: 22px; font-weight: 700; padding: 6px 14px; border-radius: 10px; white-space: nowrap; }
.numdot { display:inline-flex; align-items:center; justify-content:center; width: 40px; height: 40px; border-radius: 50%;
  font-family: 'SF Mono','Menlo',monospace; font-size: 21px; font-weight: 700; flex-shrink: 0; }
.cell { display:inline-block; width: 22px; height: 22px; border-radius: 4px; margin: 0 4px 4px 0; }
.col { border-radius: 8px 8px 3px 3px; }
"""

SW = "#8391A7"


def sframe(s: Slide, n, total, eb, swipe, glows, main, swipe_color=SW):
    return frame(n, total, s.d["label"], eb, swipe, swipe_color, glows, main, s.series["name"])


def chip(text: str, tone: str, size: int = 22) -> str:
    _, main_c, _, dark_c = COLORS[tone]
    return f'<span class="chip-w t" style="color:{dark_c}; background:{main_c}; font-size:{size}px;">{esc(text)}</span>'


def num(s: str) -> float:
    return float(re.search(r"[\d.]+", s.replace(",", "")).group())


def bar_rows(items, axis_max, ticks, fmt=lambda v: f"{v:g}", name_size=24, label_size=27, ref=None):
    """單一橫條：items = [(名稱, 數字標籤, 數值, 色)]；軸從 0 起，長度與數值成正比（程式 B 依 data-value 驗）。
    ref = (數值, 標籤) 會畫一條直的基準虛線。"""
    rows = []
    for name, label, val, color in items:
        w = val / axis_max * TRACK_W
        rows.append(f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <div class="t" style="font-size:{name_size}px; font-weight:700; color:#E2E8F0; line-height:1.4;">{esc(name)}</div>
  <div class="bar-track" style="position:relative; width:{TRACK_W}px; height:42px;">
    <div class="bar" data-value="{val}" data-max="{axis_max}" style="position:absolute; left:0; top:6px; height:30px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t" style="position:absolute; left:{w + 14:.1f}px; top:0px; font-size:{label_size}px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span>
  </div>
</div>""")
    tk = "".join(f'<div style="position:absolute; left:{v / axis_max * TRACK_W:.1f}px; top:0; transform:translateX(-50%);"><span class="t" style="font-size:20px; color:#94A3B8; white-space:nowrap;">{fmt(v)}</span></div>' for v in ticks)
    axis = f'<div style="position:relative; width:{TRACK_W}px; height:30px; border-top:1px solid rgba(148,163,184,0.3); padding-top:4px;">{tk}</div>'
    body = "".join(rows) + axis
    if ref:
        x = ref[0] / axis_max * TRACK_W
        body = f'<div style="position:relative;">{body}<div style="position:absolute; left:{x:.1f}px; top:0; bottom:30px; border-left:3px dashed #FBBF24;"></div></div>'
    return body


def filters_slide(s: Slide, n, total, swipe):
    cards = []
    for k, key in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        lead, body = s.parts(key)
        cards.append(f"""
<div class="card c-am box" style="padding:26px 28px; display:flex; gap:20px; align-items:flex-start;">
  <span class="t mono" style="font-size:30px; font-weight:700; color:#FBBF24; flex-shrink:0; line-height:1.3;">{k:02d}</span>
  <div><div class="t" style="font-size:30px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:24px; color:#CBD5E1; line-height:1.55; margin-top:10px;">{esc(body)}</div></div>
</div>""")
    main = f"""
{heading(s, hl='am')}
<div style="display:flex; flex-direction:column; gap:18px;">{''.join(cards)}</div>"""
    return sframe(s, n, total, "eb-am", swipe, glow("g-am", "top:-220px; right:-240px;"), main)


# ================================================================ 第 1 則：agent-cost-cache-read-dominates


def cr_cover(s: Slide, n, total):
    def ledger(color, widths):
        return '<div style="display:flex; flex-direction:column; gap:7px;">' + "".join(
            f'<div style="height:14px; width:{w}%; background:{color}; border-radius:4px;"></div>' for w in widths) + '</div>'

    def card(tone, title_key, item_key, desc_key, icon, extra="", bars=""):
        cls, main_c, light_c, dark_c = COLORS[tone]
        return f"""
<div class="card {cls} box" style="padding:26px 26px; display:flex; flex-direction:column; gap:18px; {extra}">
  <span class="pill t" style="color:{dark_c}; background:{main_c}; align-self:flex-start;">{esc(s.r(title_key))}</span>
  <div style="display:flex; align-items:center; gap:14px;">{icon}<span class="t" style="font-size:29px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(s.r(item_key))}</span></div>
  {bars}
  <div class="t" style="font-size:24px; font-weight:700; color:{light_c}; line-height:1.45;">{esc(s.r(desc_key))}</div>
</div>"""
    pen = '<svg width="54" height="54" viewBox="0 0 54 54" style="flex-shrink:0;"><rect x="3" y="3" width="48" height="48" rx="10" fill="none" stroke="#38BDF8" stroke-width="3"/><path d="M15 20 L23 27 L15 34" stroke="#38BDF8" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M27 35 H39" stroke="#38BDF8" stroke-width="3.5" stroke-linecap="round"/></svg>'
    loop = '<svg width="54" height="54" viewBox="0 0 54 54" style="flex-shrink:0;"><path d="M42 18 A17 17 0 1 0 44 32" stroke="#FB7185" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M34 15 L43 17 L41 8" stroke="#FB7185" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    left = card("bl", "左卡標題", "左卡項目", "左卡說明", pen, "justify-content:space-between;",
                ledger("rgba(56,189,248,0.75)", [22]))
    right = card("co", "右卡標題", "右卡項目", "右卡說明", loop, "box-shadow:0 0 50px rgba(244,63,94,0.16);",
                 ledger("rgba(251,113,133,0.8)", [30, 44, 58, 72, 86, 100]))
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    glows = glow("g-co", "top:-200px; right:-240px;") + glow("g-bl", "bottom:-240px; left:-220px;")
    return frame(n, total, s.d["label"], "eb-co", "右滑看錢花去哪 →", "#FDA4AF", glows, main, s.series["name"])


def cr_magnitude(s: Slide, n, total):
    tiles = []
    for key, tone in (("倍數一", "co"), ("倍數二", "co")):
        mult, desc = s.parts(key)
        cls, main_c, light_c, _ = COLORS[tone]
        tiles.append(f"""
<div class="card box" style="padding:20px 24px; display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:48px; font-weight:700; color:{main_c}; white-space:nowrap;">{esc(mult)}</span>
  <span class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45;">{esc(desc)}</span>
</div>""")
    cells = '<span class="cell" style="background:#34D399;"></span>' + '<span class="cell" style="background:rgba(251,113,133,0.78);"></span>' * 154
    grid = f"""
<div class="card c-co box" style="padding:20px 26px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:14px;">
    <span class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(s.r('比例標題'))}</span>
    <span class="t mono" style="font-size:40px; font-weight:700; color:#FB7185; white-space:nowrap;">{esc(s.r('比例'))}</span>
  </div>
  <div style="line-height:0; width:910px;">{cells}</div>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{''.join(tiles)}</div>
{grid}
{strip(s.r('所以呢'), '#FB7185', 24)}
{note(s)}"""
    return sframe(s, n, total, "eb-co", "為什麼是 input？ →", glow("g-co", "top:-240px; left:-260px;"), main)


def cr_why(s: Slide, n, total):
    n1, v1 = s.parts("橫條一")
    n2, v2 = s.parts("橫條二")
    bars = bar_rows([(n1, v1, num(v1), "#FB7185"), (n2, v2, num(v2), "#38BDF8")], 16, [0, 5, 10, 15],
                    lambda v: f"{v:g} 萬" if v else "0")
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div class="box" style="border:1px solid rgba(148,163,184,0.28); border-radius:14px; padding:12px 20px;"><span class="t" style="font-size:22px; color:#E2E8F0;">{esc(s.r('定義'))}</span></div>
<div class="card box" style="padding:20px 30px 14px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:22px; color:#BAE6FD; font-weight:700;">{esc(s.r('例子'))}</span>
  {bars}
</div>
{strip(s.r('所以呢'), '#FB7185', 24)}"""
    return sframe(s, n, total, "", "逐回合看呢？ →", glow("g-co", "top:-220px; right:-240px;"), main)


def cr_spikes(s: Slide, n, total):
    # 示意：24 回合，基線線性變大，4 根尖峰（位置固定，純示意，不是實測）
    spikes = {5: "尖峰一", 11: "尖峰二", 17: "尖峰三", 23: "尖峰四"}
    cols, labels = [], []
    W, gap, H = 30, 7, 330
    for i in range(24):
        base = 26 + i * 7.5
        x = i * (W + gap)
        if i in spikes:
            top = base + 120 + (i % 4) * 8
            cols.append(f'<div class="col" style="position:absolute; left:{x}px; bottom:0; width:{W}px; height:{top:.0f}px; background:#FB7185;"></div>')
            cols.append(f'<div class="col" style="position:absolute; left:{x}px; bottom:0; width:{W}px; height:{base:.0f}px; background:#D9A21F;"></div>')
            cols.append(f'<span class="t mono" style="position:absolute; left:{x + W / 2 - 15:.0f}px; bottom:{top + 6:.0f}px; width:30px; text-align:center; font-size:22px; font-weight:700; color:#FB7185;">{list(spikes).index(i) + 1}</span>')
        else:
            cols.append(f'<div class="col" style="position:absolute; left:{x}px; bottom:0; width:{W}px; height:{base:.0f}px; background:#D9A21F;"></div>')
    for k, key in enumerate(spikes.values(), 1):
        labels.append(f'<div style="display:flex; align-items:center; gap:10px;"><span class="numdot t" style="background:#FB7185; color:#4C0519; width:34px; height:34px; font-size:20px;">{k}</span><span class="t" style="font-size:22px; color:#E2E8F0;">{esc(s.r(key))}</span></div>')
    chart_w = 24 * (W + gap) - gap
    loads = []
    for key in ("吃重一", "吃重二"):
        a, b = s.parts(key)
        loads.append(f'<div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45;"><b style="color:#F8FAFC;">{esc(a)}</b>：{esc(b)}</div>')
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div class="card box" style="padding:20px 26px 16px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; gap:24px; align-items:center; flex-wrap:wrap;">
    <span class="t" style="font-size:21px; color:#FDE68A;"><span style="display:inline-block;width:14px;height:14px;background:#FBBF24;border-radius:3px;margin-right:8px;"></span>{esc(s.r('基線'))}</span>
    <span class="t" style="font-size:21px; color:#FECDD3;"><span style="display:inline-block;width:14px;height:14px;background:#FB7185;border-radius:3px;margin-right:8px;"></span>{esc(s.r('尖峰說明'))}</span>
  </div>
  <div style="position:relative; width:{chart_w}px; height:{H}px; border-bottom:1px solid rgba(148,163,184,0.35);">{''.join(cols)}</div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px 20px;">{''.join(labels)}</div>
  <div style="display:flex; flex-direction:column; gap:4px; border-top:1px solid rgba(148,163,184,0.15); padding-top:10px;">{''.join(loads)}</div>
</div>
{strip(s.r('所以呢'), '#34D399', 24)}
{note(s)}"""
    return sframe(s, n, total, "", "那怎麼防？ →", glow("g-em", "top:-220px; left:-240px;"), main)


def cr_gc(s: Slide, n, total):
    items = []
    for key, color in (("橫條一", "#FB7185"), ("橫條二", "#34D399")):
        stage, parts, size = s.parts(key)
        items.append((stage, parts, size, num(size), color))
    rows = []
    for stage, parts, size, val, color in items:
        w = val / 160 * TRACK_W
        rows.append(f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <div class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(stage)}</div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45;">{esc(parts)}</div>
  <div class="bar-track" style="position:relative; width:{TRACK_W}px; height:42px;">
    <div class="bar" data-value="{val}" data-max="160" style="position:absolute; left:0; top:6px; height:30px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t" style="position:absolute; left:{w + 14:.1f}px; top:0px; font-size:27px; font-weight:700; color:{color}; white-space:nowrap;">{esc(size)}</span>
  </div>
</div>""")
    arrow = '<div style="display:flex; justify-content:flex-start; padding-left:20px;"><svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 2 V22" stroke="#34D399" stroke-width="4" stroke-linecap="round"/><path d="M6 15 L15 26 L24 15" stroke="#34D399" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div class="card c-em box" style="padding:20px 28px; display:flex; flex-direction:column; gap:8px;">
  {rows[0]}{arrow}{rows[1]}
</div>
{strip(s.r('省下'), '#34D399', 24)}
<div class="box" style="border:1px solid rgba(251,191,36,0.45); border-radius:14px; padding:12px 20px;"><span class="t" style="font-size:22px; color:#FDE68A; line-height:1.5;">{esc(s.r('代價'))}</span></div>
{note(s)}"""
    return sframe(s, n, total, "", "數字能直接搬嗎？ →", glow("g-em", "top:-220px; right:-240px;"), main)


def cr_filters(s: Slide, n, total):
    return filters_slide(s, n, total, "30 秒複習 →")


def cr_end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], hl="co")


# ================================================================ 第 2 則：agent-cost-high-spend-failure-signal（＋upfront-quote）


def hs_cover(s: Slide, n, total):
    items = []
    for key, color in (("橫條一", "#38BDF8"), ("橫條二", "#FBBF24"), ("橫條三", "#FB7185")):
        name, v = s.parts(key)
        items.append((name, v, num(v), color))
    bars = bar_rows(items, 32, [0, 10, 20, 30], lambda v: f"×{v:g}" if v else "0", name_size=26, label_size=36)
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card c-co box" style="padding:22px 30px 16px; display:flex; flex-direction:column; gap:8px; box-shadow:0 0 50px rgba(244,63,94,0.14);">
  <span class="pill t" style="color:#4C0519; background:#FB7185; align-self:flex-start;">{esc(s.r('圖標題'))}</span>
  {bars}
  <div class="t" style="font-size:22px; color:#FECDD3; font-weight:700;">{esc(s.r('結論'))}</div>
</div>"""
    glows = glow("g-co", "top:-200px; right:-240px;") + glow("g-am", "bottom:-240px; left:-220px;")
    return frame(n, total, s.d["label"], "eb-co", "右滑看多花值不值 →", "#FDA4AF", glows, main, s.series["name"])


def hs_recap(s: Slide, n, total):
    return recap(s, n, total, "多花值得嗎？ →")


def hs_groups(s: Slide, n, total):
    """示意：橫軸是花費由低到高的四組；線是成功率走勢（只畫卡上文字描述的形狀：中等成本那組到高點，之後停滯、往下）。"""
    groups = [s.parts(k) for k in ("組一", "組二", "組三", "組四")]
    W, H = 880, 300
    xs = [110 + i * 220 for i in range(4)]
    ys = [235, 70, 85, 150]   # 純示意高度，不是實測
    pts = " ".join(f"{x},{y}" for x, y in zip(xs, ys))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>' for x, y, c in zip(xs, ys, ("#94A3B8", "#34D399", "#FB7185", "#FB7185")))
    svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block;">'
           f'<line x1="20" y1="{H - 10}" x2="{W - 10}" y2="{H - 10}" stroke="rgba(148,163,184,0.35)" stroke-width="2"/>'
           f'<polyline points="{pts}" fill="none" stroke="#E2E8F0" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>{dots}</svg>')
    peak = f'<div class="box" style="position:absolute; left:{xs[1] - 150}px; top:0px; width:360px; background:rgba(16,185,129,0.16); border:1.5px solid rgba(52,211,153,0.55); border-radius:12px; padding:8px 10px; text-align:center;"><span class="t" style="font-size:21px; font-weight:700; color:#A7F3D0;">{esc(s.r('高點'))}</span></div>'
    stall = f'<div class="box" style="position:absolute; left:{xs[2] + 20}px; top:190px; width:330px; background:rgba(244,63,94,0.14); border:1.5px solid rgba(251,113,133,0.55); border-radius:12px; padding:8px 10px; text-align:center;"><span class="t" style="font-size:21px; font-weight:700; color:#FECDD3;">{esc(s.r('停滯'))}</span></div>'
    labels = "".join(f'<div style="position:absolute; left:{x - 100}px; width:200px; text-align:center;"><div class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(a)}</div><div class="t mono" style="font-size:20px; color:#94A3B8;">{esc(b)}</div></div>' for x, (a, b) in zip(xs, groups))
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div class="card box" style="padding:22px 30px 18px; display:flex; flex-direction:column; gap:8px;">
  <div style="display:flex; justify-content:space-between; gap:12px;"><span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('縱軸'))}</span><span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('橫軸'))}</span></div>
  <div style="position:relative; width:{W}px; height:{H + 40}px;"><div style="position:absolute; top:40px;">{svg}</div>{peak}{stall}</div>
  <div style="position:relative; width:{W}px; height:64px;">{labels}</div>
</div>
{strip(s.r('所以呢'), '#FBBF24', 24)}
{note(s)}"""
    return sframe(s, n, total, "", "最貴那幾次在幹嘛？ →", glow("g-em", "top:-220px; left:-240px;"), main)


def hs_loop(s: Slide, n, total):
    lines = []
    for rep in range(2):
        for key in ("紀錄一", "紀錄二", "紀錄三"):
            cmd, desc = s.parts(key)
            c = "#FB7185" if key == "紀錄三" else "#FDE68A"
            lines.append(f'<div style="display:flex; gap:16px;"><span class="t mono" style="color:{c}; width:110px; flex-shrink:0;">{esc(cmd)}</span><span class="t" style="color:#CBD5E1; font-family:NotoTC, sans-serif;">{esc(desc)}</span></div>')
    term = f"""
<div class="term box" style="display:flex; flex-direction:column; gap:6px; font-size:21px;">
  <span class="t" style="color:#FB7185; font-weight:700;">[!] {esc(s.r('紀錄標題'))}</span>
  {''.join(lines)}
  <span class="t mono" style="color:#94A3B8;">…</span>
</div>"""
    types = []
    for key, tone in (("精準型", "em"), ("冗餘型", "co")):
        kind, models, desc = s.parts(key)
        cls, main_c, light_c, dark_c = COLORS[tone]
        types.append(f"""
<div class="card {cls} box" style="padding:18px 22px; display:flex; flex-direction:column; gap:8px;">
  <span class="pill t" style="color:{dark_c}; background:{main_c}; align-self:flex-start;">{esc(kind)}</span>
  <span class="t" style="font-size:22px; font-weight:700; color:#F8FAFC; line-height:1.4;">{"、".join(f'<span style="white-space:nowrap">{esc(m)}</span>' for m in models.split("、"))}</span>
  <span class="t" style="font-size:21px; color:{light_c}; line-height:1.45;">{esc(desc)}</span>
</div>""")
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
{term}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{''.join(types)}</div>
{strip(s.r('所以呢'), '#FB7185', 24)}"""
    return sframe(s, n, total, "eb-co", "那先估價呢？ →", glow("g-co", "top:-220px; right:-240px;"), main)


def hs_human(s: Slide, n, total):
    v, desc = s.parts("相關")
    gauge_w = 840
    gauge = f"""
<div class="card c-bl box" style="padding:22px 28px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; align-items:baseline; gap:18px;">
    <span class="t mono" style="font-size:58px; font-weight:700; color:#38BDF8;">{esc(v)}</span>
    <span class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45;">{esc(desc)}</span>
  </div>
  <div style="position:relative; width:{gauge_w}px; height:16px; background:rgba(148,163,184,0.18); border-radius:8px;">
    <div style="position:absolute; left:{0.25 * gauge_w:.0f}px; width:{0.13 * gauge_w:.0f}px; top:0; height:16px; background:rgba(56,189,248,0.45); border-radius:8px;"></div>
    <div style="position:absolute; left:{0.32 * gauge_w - 3:.0f}px; top:-6px; width:6px; height:28px; background:#38BDF8; border-radius:3px;"></div>
  </div>
  <div style="display:flex; justify-content:space-between; width:{gauge_w}px;"><span class="t mono" style="font-size:20px; color:#94A3B8;">0</span><span class="t mono" style="font-size:20px; color:#94A3B8;">1</span></div>
</div>"""
    ex = []
    for key in ("例外一", "例外二"):
        pct, d = s.parts(key)
        ex.append(f"""
<div class="card c-co box" style="padding:18px 22px; display:flex; flex-direction:column; gap:8px;">
  <span class="t mono" style="font-size:44px; font-weight:700; color:#FB7185;">{esc(pct)}</span>
  <span class="t" style="font-size:21px; color:#E2E8F0; line-height:1.45;">{esc(d)}</span>
</div>""")
    main = f"""
{heading(s, hl='bl', sub_style='font-size:24px;')}
{gauge}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{''.join(ex)}</div>
{strip(s.r('所以呢'), '#38BDF8', 23)}"""
    return sframe(s, n, total, "eb-bl", "讓 AI 自己估呢？ →", glow("g-bl", "top:-220px; left:-240px;"), main)


def hs_selfest(s: Slide, n, total):
    head = s.parts("表頭")
    rows = [f"""
<div style="display:grid; grid-template-columns:90px 1fr 1.35fr; gap:16px; padding:0 4px 8px; border-bottom:1px solid rgba(148,163,184,0.2);">
  <span class="t" style="font-size:20px; color:#94A3B8; font-weight:700;">{esc(head[0])}</span>
  <span class="t" style="font-size:20px; color:#7DD3FC; font-weight:700;">{esc(head[1])}</span>
  <span class="t" style="font-size:20px; color:#FDA4AF; font-weight:700;">{esc(head[2])}</span>
</div>"""]
    for key in ("列一", "列二", "列三", "列四"):
        a, b, c = s.parts(key)
        rows.append(f"""
<div style="display:grid; grid-template-columns:90px 1fr 1.35fr; gap:16px; align-items:center; padding:2px 4px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#F8FAFC;">{esc(a)}</span>
  <span class="t" style="font-size:21px; color:#BAE6FD; line-height:1.4;">✓ {esc(b)}</span>
  <span class="t" style="font-size:21px; color:#FECDD3; line-height:1.4;">✗ {esc(c)}</span>
</div>""")
    main = f"""
{heading(s, hl='co', sub_style='font-size:23px;')}
<div class="card box" style="padding:20px 24px; display:flex; flex-direction:column; gap:10px;">{''.join(rows)}</div>
{strip(s.r('所以呢'), '#FB7185', 24)}
<div class="box" style="border:1px solid rgba(148,163,184,0.3); border-radius:14px; padding:12px 20px;"><span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('不是prompt'))}</span></div>
{note(s)}"""
    return sframe(s, n, total, "eb-co", "估價要花多少？ →", glow("g-co", "top:-220px; right:-240px;"), main)


def hs_estcost(s: Slide, n, total):
    items = []
    for key, color in (("橫條一", "#34D399"), ("橫條二", "#FBBF24"), ("橫條三", "#FB7185"), ("橫條四", "#FB7185")):
        name, v = s.parts(key)
        items.append((name, v, num(v), color))
    bars = bar_rows(items, 250, [0, 50, 100, 150, 200, 250], lambda v: f"{v:g}%", ref=(100, ""))
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div class="card box" style="padding:22px 30px 16px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:22px; color:#FDE68A;"><span style="display:inline-block; width:22px; border-top:3px dashed #FBBF24; vertical-align:middle; margin-right:10px;"></span>{esc(s.r('基準線'))}</span>
  {bars}
</div>
{strip(s.r('所以呢'), '#FB7185', 24)}"""
    return sframe(s, n, total, "", "那預算怎麼管？ →", glow("g-co", "top:-220px; left:-240px;"), main)


def hs_defense(s: Slide, n, total):
    trig = "".join(f'<div style="display:flex; gap:12px; align-items:flex-start;"><span class="numdot t" style="background:#34D399; color:#064E3B; width:34px; height:34px; font-size:20px;">{k}</span><span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.45;">{esc(s.r(key))}</span></div>'
                   for k, key in enumerate(("熔斷一", "熔斷二", "熔斷三"), 1))
    steps = "".join(f'<div style="display:flex; gap:12px; align-items:flex-start;"><span class="t mono" style="font-size:20px; font-weight:700; color:#082F49; background:#38BDF8; padding:4px 10px; border-radius:8px; flex-shrink:0; white-space:nowrap;">{lab}</span><span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.45;">{esc(s.r(key)).replace("低／中／高風險", '<span style="white-space:nowrap">低／中／高風險</span>')}</span></div>'
                    for lab, key in (("STEP 1", "階段一"), ("STEP 2", "階段二")))
    main = f"""
{heading(s, hl='em', sub_style='font-size:23px;')}
<div class="card c-em box" style="padding:20px 24px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(s.r('左標題'))}</span>
  {trig}
  <div class="t" style="font-size:21px; color:#A7F3D0; line-height:1.45; border-top:1px solid rgba(52,211,153,0.3); padding-top:8px;">→ {esc(s.r('熔斷後'))}</div>
</div>
<div class="card c-bl box" style="padding:20px 24px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(s.r('右標題'))}</span>
  {steps}
  <div class="t" style="font-size:21px; color:#BAE6FD; line-height:1.45; border-top:1px solid rgba(56,189,248,0.3); padding-top:8px;">→ {esc(s.r('為什麼'))}</div>
</div>"""
    return sframe(s, n, total, "", "數字能全信嗎？ →", glow("g-em", "top:-220px; right:-240px;"), main)


def hs_filters(s: Slide, n, total):
    return filters_slide(s, n, total, "30 秒複習 →")


def hs_end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"], hl="em")


BUILDERS = {
    "agent-cost-cache-read-dominates": [cr_cover, cr_magnitude, cr_why, cr_spikes, cr_gc, cr_filters, cr_end],
    "agent-cost-high-spend-failure-signal": [hs_cover, hs_recap, hs_groups, hs_loop, hs_human, hs_selfest, hs_estcost,
                                             hs_defense, hs_filters, hs_end],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

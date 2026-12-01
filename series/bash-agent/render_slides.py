"""系列「給 Agent 一個 Bash 就夠了？」（bash-agent）的版型：Dark Terminal Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。
第 1 則沿用 2026-11-30 標竿貼文（舊 standalone/bash-vs-typed-tools-results）的版面語言，改成 spec 驅動重寫。
用法：uv run python series/bash-agent/render_slides.py out/bash-agent/<觀念>/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (Slide, badge_card, esc, frame, glow, heading, marked, note, paired_bars, recap,  # noqa: E402
                   run, strip, takeaway)

DOTS = '<span style="display:inline-flex; gap:7px;"><i style="width:12px;height:12px;border-radius:50%;background:#FB7185;display:inline-block;"></i><i style="width:12px;height:12px;border-radius:50%;background:#FBBF24;display:inline-block;"></i><i style="width:12px;height:12px;border-radius:50%;background:#34D399;display:inline-block;"></i></span>'


def sframe(s, n, total, no, eb, swipe, glows, main, swipe_color="#8391A7"):
    return frame(n, total, f"{no} · {s.d['label']}", eb, swipe, swipe_color, glows, main, s.series["name"])


def hbars(s: Slide, keys, axis_max, colors, legend, ticks, unit=""):
    groups = []
    for i, k in enumerate(keys):
        name, val = s.parts(k)
        v = float(val.replace("%", "").replace(",", "").replace("k", "").replace("pp", "").strip())
        groups.append((name, [(val, v, colors[i])]))
    return paired_bars(groups, [(legend, colors[0])], axis_max, list(ticks), unit)


# ================================================================ 第 1 則：bash-vs-typed-tools-results


def bv_slide1(s: Slide, n, total):
    def card(side, cls, col, tagstyle, inner):
        score, cost, tok = s.parts(side + "分數")
        return f"""
<div class="card {cls} box" style="padding:24px 24px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
    <span class="t mono" style="font-size:24px; font-weight:700; color:{col};">{esc(s.r(side + '標題'))}</span>
    <span class="pill t" style="{tagstyle}">{esc(s.r(side + '標籤'))}</span>
  </div>
  {inner}
  <div class="t" style="font-size:22px; color:#CBD5E1;">{esc(s.r(side + '說明'))}</div>
  <div style="border-top:1px solid rgba(148,163,184,0.2); padding-top:12px; display:flex; flex-direction:column; gap:4px;">
    <div style="display:flex; align-items:baseline; justify-content:space-between; gap:10px;">
      <span class="t mono" style="font-size:56px; font-weight:700; color:{col}; line-height:1;">{esc(score)}</span>
      <span class="t mono" style="font-size:24px; font-weight:700; color:#E2E8F0;">{esc(cost)}</span>
    </div>
    <span class="t mono" style="font-size:20px; color:#94A3B8;">{esc(tok)}</span>
  </div>
</div>"""
    tool, more = s.parts("左卡工具")
    left_inner = f"""<div style="display:flex; flex-direction:column; gap:8px;"><span class="code-chip t">{esc(tool)}</span><span class="code-chip t" style="color:#94A3B8;">{esc(more)}</span></div>"""
    right_inner = f"""<div class="term"><div style="margin-bottom:8px;">{DOTS}</div><span class="t" style="color:#6EE7B7;">{esc(s.r('右卡指令'))}</span></div>"""
    main = f"""
<div><div class="h1 t" style="font-size:68px;">{marked(s.d['title'])}</div><div class="sub t">{esc(s.d['body'])}</div></div>
<div>
  <div class="t mono" style="font-size:21px; color:#94A3B8; margin-bottom:12px;">{esc(s.r('比較標題'))}</div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px;">
    {card('左卡', 'c-co', '#FB7185', 'color:#FDA4AF; background:rgba(244,63,94,0.16);', left_inner)}
    {card('右卡', 'c-em', '#34D399', 'color:#064E3B; background:#34D399;', right_inner)}
  </div>
</div>"""
    glows = glow("g-em", "top:-180px; right:-160px;") + glow("g-co", "bottom:-220px; left:-200px;")
    return frame(n, total, s.series["name"], "", "右滑看實測拆解 →", "#34D399", glows, main)


def bv_slide2(s: Slide, n, total):
    name, sub, delta = s.parts("考場一")
    lg_a, lg_b = s.parts("圖例")
    rows = ""
    for k in ["考場一列一", "考場一列二", "考場一列三"]:
        lab, a, b = s.parts(k)
        rows += f"""
<div style="display:grid; grid-template-columns: 290px 1fr 1fr; gap:14px; align-items:center;">
  <span class="t" style="font-size:21px; color:#CBD5E1;">{esc(lab)}</span>
  <span class="t mono" style="font-size:28px; font-weight:700; color:#FB7185;">{esc(a)}</span>
  <span class="t mono" style="font-size:28px; font-weight:700; color:#34D399;">{esc(b)}</span>
</div>"""
    n2, sub2, d2 = s.parts("考場二")
    main = f"""
{heading(s)}
<div class="card c-em box" style="padding:24px 30px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; align-items:baseline; justify-content:space-between; gap:14px;">
    <div><span class="t" style="font-size:30px; font-weight:700;">{esc(name)}</span> <span class="t" style="font-size:21px; color:#94A3B8; margin-left:8px;">{esc(sub)}</span></div>
    <span class="t mono" style="font-size:40px; font-weight:700; color:#34D399;">{esc(delta)}</span>
  </div>
  <div style="display:grid; grid-template-columns: 290px 1fr 1fr; gap:14px;">
    <span></span><span class="t" style="font-size:21px; font-weight:700; color:#FDA4AF;">{esc(lg_a)}</span><span class="t" style="font-size:21px; font-weight:700; color:#6EE7B7;">{esc(lg_b)}</span>
  </div>
  {rows}
</div>
<div class="card box" style="padding:24px 30px; display:flex; flex-direction:column; gap:10px;">
  <div style="display:flex; align-items:baseline; justify-content:space-between; gap:14px;">
    <div><span class="t" style="font-size:30px; font-weight:700;">{esc(n2)}</span> <span class="t" style="font-size:21px; color:#94A3B8; margin-left:8px;">{esc(sub2)}</span></div>
    <span class="t mono" style="font-size:40px; font-weight:700; color:#34D399;">{esc(d2)}</span>
  </div>
  <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.55;">{esc(s.r('考場二說明'))}</div>
</div>
{strip(s.r('所以呢'), '#34D399', 23)}
{note(s)}"""
    return sframe(s, n, total, "01", "", "為什麼 Bash 這麼強？ →", glow("g-em", "top:-200px; right:-220px;"), main)


def bv_slide3(s: Slide, n, total):
    steps = s.parts("左流程")
    flow = '<span class="t" style="color:#94A3B8; font-size:24px;">→</span>'.join(
        f'<span class="code-chip t" style="{"border-color:#FB7185; color:#FDA4AF;" if i == len(steps) - 1 else ""}">{esc(x)}</span>' for i, x in enumerate(steps))
    la, lb = s.parts("左數字")
    ra, rb = s.parts("右數字")
    big, bigsub = s.parts("右大字")
    main = f"""
{heading(s)}
<div class="card c-co box" style="padding:22px 26px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
    <span class="t" style="font-size:27px; font-weight:700; color:#FDA4AF;">{esc(s.r('左標題'))}</span>
    <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16);">{esc(s.r('左標籤'))}</span>
  </div>
  <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">{flow}</div>
  <div style="display:flex; flex-direction:column; gap:2px;"><span class="t mono" style="font-size:21px; color:#CBD5E1;">{esc(la)}</span><span class="t mono" style="font-size:21px; color:#CBD5E1;">{esc(lb)}</span></div>
</div>
<div class="card c-em box" style="padding:22px 26px; display:flex; flex-direction:column; gap:14px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
    <span class="t" style="font-size:27px; font-weight:700; color:#6EE7B7;">{esc(s.r('右標題'))}</span>
    <span class="pill t" style="color:#064E3B; background:#34D399;">{esc(s.r('右標籤'))}</span>
  </div>
  <div style="display:flex; align-items:baseline; gap:18px;"><span class="t mono" style="font-size:64px; font-weight:700; color:#34D399; line-height:1;">{esc(big)}</span><span class="t" style="font-size:25px; font-weight:700; color:#A7F3D0;">{esc(bigsub)}</span></div>
  <div style="display:flex; flex-direction:column; gap:2px;"><span class="t mono" style="font-size:21px; color:#CBD5E1;">{esc(ra)}</span><span class="t mono" style="font-size:21px; color:#CBD5E1;">{esc(rb)}</span></div>
</div>
{strip(s.r('所以呢'), '#34D399', 23)}
{note(s)}"""
    return sframe(s, n, total, "02", "", "但有個插曲 →", glow("g-em", "bottom:-200px; right:-220px;"), main)


def bv_slide4(s: Slide, n, total):
    items = "".join(f"""
<div style="display:flex; gap:18px; align-items:flex-start;">
  <span class="num-badge t" style="color:#4C0519; background:#FB7185;">{i:02d}</span>
  <div><div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r(f'捷徑{c}標題'))}</div>
  <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.55; margin-top:6px;">{esc(s.r(f'捷徑{c}內文'))}</div></div>
</div>""" for i, c in enumerate("一二", 1))
    main = f"""
{heading(s, hl='co')}
<div class="card c-co box" style="padding:0; overflow:hidden;">
  <div style="background:rgba(244,63,94,0.18); padding:14px 26px;"><span class="t mono" style="font-size:22px; font-weight:700; color:#FDA4AF;">{esc(s.r('警報標題'))}</span></div>
  <div style="padding:24px 28px; display:flex; flex-direction:column; gap:22px;">{items}</div>
</div>
<div class="card c-em box" style="padding:24px 28px;">
  <div class="t" style="font-size:26px; font-weight:700; color:#6EE7B7;">{esc(s.r('修補標題'))}</div>
  <div class="t" style="font-size:24px; color:#E2E8F0; line-height:1.6; margin-top:8px;">{esc(s.r('修補內文'))}</div>
</div>"""
    return sframe(s, n, total, "03", "eb-co", "這份數據能信幾分？ →", glow("g-co", "top:-200px; left:-220px;"), main)


def bv_slide5(s: Slide, n, total):
    cards = "".join(badge_card(f"{i:02d}", s.r(f"濾鏡{c}標題"), s.r(f"濾鏡{c}內文"), "am", 28, 23) for i, c in enumerate("一二三", 1))
    main = f"""
{heading(s, hl='am')}
<div style="display:flex; flex-direction:column; gap:20px;">{cards}</div>"""
    return sframe(s, n, total, "04", "eb-am", "實戰選型指南 →", glow("g-am", "top:80px; right:-240px;"), main, "#FBBF24")


def bv_slide6(s: Slide, n, total):
    def opt(side, tone, col, dark):
        return f"""
<div class="card {tone} box" style="padding:24px 24px; display:flex; flex-direction:column; gap:10px;">
  <span class="pill t" style="color:{dark}; background:{col}; align-self:flex-start;">{esc(s.r(side + '標籤'))}</span>
  <span class="t mono" style="font-size:40px; font-weight:700; color:{col};">{esc(s.r(side + '標題'))}</span>
  <span class="t" style="font-size:21px; color:#94A3B8;">{esc(s.r(side + '副標'))}</span>
  <span class="t" style="font-size:24px; color:#E2E8F0; line-height:1.55;">{esc(s.r(side + '內文'))}</span>
</div>"""
    main = f"""
{heading(s, hl='bl')}
<div class="card box" style="padding:22px 26px; text-align:center;"><span class="t" style="font-size:28px; font-weight:700;">{esc(s.r('問題'))}</span></div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px;">{opt('左', 'c-bl', '#38BDF8', '#082F49')}{opt('右', 'c-em', '#34D399', '#064E3B')}</div>
{strip(s.r('提醒'), '#FBBF24', 23)}"""
    return sframe(s, n, total, "05", "eb-bl", "最後：3 句帶走 →", glow("g-bl", "top:-200px; left:-200px;"), main)


def bv_slide7(s: Slide, n, total):
    return takeaway(s, n, total, "你家 agent 用哪一種？", s.series["name"])


BV = [bv_slide1, bv_slide2, bv_slide3, bv_slide4, bv_slide5, bv_slide6, bv_slide7]


# ================================================================ 第 2 則：intermediate-results-out-of-context（＋ ptc-batching-vs-reach）


def ir_slide1(s: Slide, n, total):
    def lane(side, cls, col, rows_n, big):
        blocks = "".join(f'<span style="display:block; height:10px; border-radius:3px; background:{col}; opacity:{0.85 if i % 3 else 0.55};"></span>' for i in range(rows_n))
        return f"""
<div class="card {cls} box" style="padding:22px 24px; display:flex; flex-direction:column; gap:12px;">
  <span class="t mono" style="font-size:26px; font-weight:700; color:{col};">{esc(s.r(side + '標題'))}</span>
  <span class="t" style="font-size:23px; color:#E2E8F0;">{esc(s.r(side + '內文'))}</span>
  <div class="term" style="height:190px; display:flex; flex-direction:column; justify-content:flex-end; gap:5px; padding:14px;">
    <div style="display:flex; flex-direction:column; gap:5px;">{blocks}</div>
  </div>
  <span class="t mono" style="font-size:{big}px; font-weight:700; color:{col};">{esc(s.r(side + '數字'))}</span>
</div>"""
    main = f"""
<div><div class="h1 t" style="font-size:68px;">{marked(s.d['title'], 'co')}</div><div class="sub t">{esc(s.d['body'])}</div></div>
<div>
  <div class="t" style="font-size:23px; font-weight:700; color:#CBD5E1; margin-bottom:12px;">{esc(s.r('例子'))}</div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px;">{lane('左', 'c-co', '#FB7185', 12, 25)}{lane('右', 'c-em', '#34D399', 1, 25)}</div>
  <div class="note t" style="margin-top:12px;">{esc(s.r('註'))}</div>
</div>"""
    glows = glow("g-co", "top:-180px; right:-160px;") + glow("g-em", "bottom:-220px; left:-200px;")
    return frame(n, total, s.series["name"], "eb-co", "為什麼會這樣？ →", "#FB7185", glows, main)


def ir_slide2(s: Slide, n, total):
    return recap(s, n, total, "每一輪都重讀 →")


def ir_slide3(s: Slide, n, total):
    rounds = []
    for i in range(5):
        new = "".join('<span style="width:44px; height:34px; border-radius:6px; background:#334155; display:inline-block;"></span>' for _ in range(max(i - 1, 0)))
        res = '<span style="width:120px; height:34px; border-radius:6px; background:#FB7185; display:inline-block;"></span>' if i >= 1 else ""
        rounds.append(f'<div style="display:flex; align-items:center; gap:8px;"><span class="t mono" style="font-size:21px; color:#94A3B8; width:84px;">R{i + 1}</span><span style="width:150px; height:34px; border-radius:6px; background:#64748B; display:inline-block;"></span>{res}{new}</div>')
    legend = "".join(f'<span class="t" style="font-size:21px; color:#CBD5E1;"><span style="display:inline-block; width:16px; height:16px; border-radius:4px; background:{c}; margin-right:8px;"></span>{esc(s.r(k))}</span>' for k, c in [("圖例一", "#64748B"), ("圖例二", "#FB7185"), ("圖例三", "#334155")])
    main = f"""
{heading(s)}
<div class="card box" style="padding:22px 28px; display:flex; flex-direction:column; gap:12px;">
  <div class="t" style="font-size:24px; font-weight:700; color:#E2E8F0;">{esc(s.r('圖標題'))}</div>
  <div style="display:flex; gap:22px; flex-wrap:wrap;">{legend}</div>
  {''.join(rounds)}
</div>
<div class="card c-co box" style="padding:22px; text-align:center;"><span class="t" style="font-size:36px; font-weight:700; color:#FDA4AF;">{esc(s.r('公式'))}</span></div>
{strip(s.r('所以呢'), '#FBBF24', 23)}
{note(s)}"""
    return sframe(s, n, total, "01", "eb-co", "試算一次 →", glow("g-co", "top:-200px; right:-200px;"), main)


def ir_slide4(s: Slide, n, total):
    bars = hbars(s, ["橫條一", "橫條二"], 1000000, ["#FB7185", "#34D399"], s.r("圖例"), [0, 250000, 500000, 750000, 1000000])
    main = f"""
{heading(s, hl='co')}
{bars}
{strip(s.r('所以呢'), '#FBBF24', 23)}
{note(s)}"""
    return sframe(s, n, total, "02", "eb-co", "論文怎麼說？ →", glow("g-co", "bottom:-200px; left:-220px;"), main)


def ir_slide5(s: Slide, n, total):
    heads = [s.r(k) for k in ["欄一", "欄二", "欄三"]]
    def row(k):
        name, *vals = s.parts(k)
        cells = "".join(f'<span class="t mono" style="font-size:34px; font-weight:700; color:{"#34D399" if v.startswith("−") and j < 2 else "#CBD5E1"}; text-align:center;">{esc(v)}</span>' for j, v in enumerate(vals))
        return f'<div style="display:grid; grid-template-columns: 250px 1fr 1fr 1fr; gap:10px; align-items:center; padding:16px 0; border-top:1px solid rgba(148,163,184,0.15);"><span class="t" style="font-size:24px; font-weight:700;">{esc(name)}</span>{cells}</div>'
    hd = "".join(f'<span class="t" style="font-size:22px; font-weight:700; color:#94A3B8; text-align:center;">{esc(h)}</span>' for h in heads)
    main = f"""
{heading(s)}
<div class="card c-em box" style="padding:24px 28px;">
  <div class="t" style="font-size:22px; color:#CBD5E1; margin-bottom:12px;">{esc(s.r('表標題'))}</div>
  <div style="display:grid; grid-template-columns: 250px 1fr 1fr 1fr; gap:10px;"><span></span>{hd}</div>
  {row('列一')}{row('列二')}
</div>
{strip(s.r('所以呢'), '#34D399', 23)}"""
    return sframe(s, n, total, "03", "", "那 PTC 和 Bash 差在哪？ →", glow("g-em", "top:-200px; left:-200px;"), main)


def ir_slide6(s: Slide, n, total):
    def side(p, tone, col):
        return f"""
<div class="card {tone} box" style="padding:22px 24px; display:flex; flex-direction:column; gap:10px;">
  <span class="t mono" style="font-size:36px; font-weight:700; color:{col};">{esc(s.r(p + '標題'))}</span>
  <span class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(s.r(p + '碰得到'))}</span>
  <span class="t" style="font-size:22px; color:#CBD5E1; line-height:1.5;">{esc(s.r(p + '安全'))}</span>
</div>"""
    scores = "".join(f"""
<div style="display:flex; flex-direction:column; gap:4px;"><span class="t mono" style="font-size:24px; font-weight:700; color:#6EE7B7;">{esc(a)}</span><span class="t" style="font-size:22px; color:#E2E8F0;">{esc(b)}</span></div>""" for a, b in [s.parts("分數一"), s.parts("分數二")])
    main = f"""
{heading(s, hl='bl', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{side('左', 'c-bl', '#38BDF8')}{side('右', 'c-em', '#34D399')}</div>
<div class="card box" style="padding:20px 26px; display:flex; flex-direction:column; gap:14px;">{scores}</div>
{strip(s.r('所以呢'), '#FBBF24', 22)}
{note(s)}"""
    return sframe(s, n, total, "04", "eb-bl", "存一張判斷規則 →", glow("g-bl", "top:-200px; right:-200px;"), main)


def ir_slide7(s: Slide, n, total):
    def opt(k, i):
        a, b = s.parts(k)
        return f"""
<div style="display:flex; gap:16px; align-items:flex-start;"><span class="num-badge t" style="color:#064E3B; background:#34D399;">{i}</span>
<div><div class="t" style="font-size:25px; font-weight:700;">{esc(a)}</div><div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.5; margin-top:2px;">{esc(b)}</div></div></div>"""
    b1a, b1b = s.parts("分支一")
    b2a, b2b = s.parts("分支二")
    main = f"""
{heading(s, body=False)}
<div class="card box" style="padding:20px 26px; text-align:center;"><span class="t" style="font-size:27px; font-weight:700;">{esc(s.r('問題'))}</span></div>
<div class="card c-co box" style="padding:22px 26px; display:flex; flex-direction:column; gap:14px;">
  <div><span class="t" style="font-size:25px; font-weight:700; color:#FDA4AF;">{esc(b1a)}</span><div class="t" style="font-size:23px; color:#E2E8F0; margin-top:4px;">{esc(b1b)}</div></div>
  {opt('做法一', 'A')}{opt('做法二', 'B')}{opt('做法三', 'C')}
</div>
<div class="card c-em box" style="padding:20px 26px;"><span class="t" style="font-size:25px; font-weight:700; color:#6EE7B7;">{esc(b2a)}</span><div class="t" style="font-size:23px; color:#E2E8F0; margin-top:4px;">{esc(b2b)}</div></div>
{strip(s.r('選介面'), '#38BDF8', 22)}"""
    return sframe(s, n, total, "05", "", "最後：3 句帶走 →", glow("g-em", "top:-200px; left:-200px;"), main)


def ir_slide8(s: Slide, n, total):
    return takeaway(s, n, total, "工具結果你怎麼處理？", s.series["name"])


IR = [ir_slide1, ir_slide2, ir_slide3, ir_slide4, ir_slide5, ir_slide6, ir_slide7, ir_slide8]


# ================================================================ 第 3 則：bash-add-ons-no-detectable-gain（＋ baseline-who-built-it）


def ci_chart(s: Slide, keys, lo_ax=-4.0, hi_ax=3.0, W=600, name_size=23):
    """信賴區間圖：rows 值＝「名稱｜平均｜下界｜上界」；0 線畫虛線。位置由數值線性換算（純幾何，不是長度比較）。"""
    def x(v):
        return (v - lo_ax) / (hi_ax - lo_ax) * W
    rows = []
    for k in keys:
        name, m, lo, hi = s.parts(k)
        fm, fl, fh = (float(v.replace("−", "-").replace("+", "")) for v in (m, lo, hi))
        rows.append(f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <span class="t" style="font-size:{name_size}px; font-weight:700; color:#E2E8F0;">{esc(name)}</span>
  <div style="position:relative; width:{W}px; height:40px;">
    <div style="position:absolute; left:{x(0):.1f}px; top:0; height:40px; border-left:2px dashed rgba(52,211,153,0.7);"></div>
    <div style="position:absolute; left:{x(fl):.1f}px; width:{x(fh) - x(fl):.1f}px; top:17px; height:6px; background:#FBBF24; border-radius:3px;"></div>
    <div style="position:absolute; left:{x(fm) - 9:.1f}px; top:11px; width:18px; height:18px; border-radius:50%; background:#090D16; border:4px solid #FBBF24;"></div>
    <span class="t mono" style="position:absolute; left:{W + 20}px; top:5px; font-size:22px; color:#FDE68A; white-space:nowrap;">{esc(m)} [{esc(lo)}, {esc(hi)}]</span>
  </div>
</div>""")
    ticks = "".join(f'<div style="position:absolute; left:{x(v):.1f}px; transform:translateX(-50%);"><span class="t mono" style="font-size:20px; color:#94A3B8;">{"+" if v > 0 else ""}{v:g}</span></div>' for v in range(int(lo_ax), int(hi_ax) + 1))
    zero = ''
    return f"""
<div style="position:relative; display:flex; flex-direction:column; gap:10px;">
  {zero}
  {''.join(rows)}
  <div style="position:relative; width:{W}px; height:28px; border-top:1px solid rgba(148,163,184,0.3); padding-top:4px;">{ticks}</div>
</div>"""


def ad_slide1(s: Slide, n, total):
    a, va, b, vb = s.parts("token")
    fa, fb = float(va.rstrip("k")), float(vb.rstrip("k"))
    tok = "".join(f"""
<div style="display:flex; flex-direction:column; gap:4px;"><span class="t" style="font-size:22px; font-weight:700; color:#E2E8F0;">{esc(nm)}</span>
<div style="position:relative; width:680px; height:40px;"><div class="bar" data-value="{fv}" data-max="600" style="position:absolute; left:0; top:4px; height:30px; width:{fv / 600 * 680:.1f}px; background:{c}; border-radius:7px;"></div>
<span class="t mono" style="position:absolute; left:{fv / 600 * 680 + 14:.1f}px; top:2px; font-size:26px; font-weight:700; color:{c};">{esc(v)}</span></div></div>""" for nm, v, fv, c in [(a, va, fa, "#34D399"), (b, vb, fb, "#FB7185")])
    scores = ""
    for k in ("分數一", "分數二"):
        nm, v = s.parts(k)
        scores += f"""<div class="card box" style="flex:1; padding:16px 20px; display:flex; flex-direction:column; align-items:center; gap:2px;">
<span class="t" style="font-size:21px; font-weight:700; color:#CBD5E1;">{esc(nm)}</span>
<span class="t mono" style="font-size:64px; font-weight:800; color:#FBBF24; line-height:1.1;">{esc(v)}</span></div>"""
    main = f"""
<div><div class="h1 t" style="font-size:68px;">{marked(s.d['title'], 'am')}</div><div class="sub t">{esc(s.d['body'])}</div></div>
<div class="card c-am box" style="padding:22px 28px; display:flex; flex-direction:column; gap:12px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#FDE68A;">{esc(s.r('分數標題'))}</span>
  <div style="display:flex; gap:16px;">{scores}</div>
  <span class="t" style="font-size:20px; color:#94A3B8;">{esc(s.r('分數註'))}</span>
</div>
<div class="card box" style="padding:20px 28px; display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#CBD5E1;">{esc(s.r('token 標題'))}</span>
  {tok}
</div>"""
    glows = glow("g-am", "top:-180px; right:-160px;") + glow("g-co", "bottom:-220px; left:-200px;")
    return frame(n, total, s.series["name"], "eb-am", "四組結果長怎樣？ →", "#FBBF24", glows, main)


def ad_slide2(s: Slide, n, total):
    return recap(s, n, total, "看成績單 →")


def ad_slide3(s: Slide, n, total):
    main = f"""
{heading(s, hl='am')}
<div class="card box" style="padding:24px 28px; display:flex; flex-direction:column; gap:12px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#6EE7B7;">{esc(s.r('軸'))}</span>
  {ci_chart(s, ['範圍一', '範圍二', '範圍三', '範圍四'])}
</div>
{strip(s.r('所以呢'), '#94A3B8', 22)}"""
    return sframe(s, n, total, "01", "eb-am", "所以沒用嗎？ →", glow("g-am", "top:-200px; right:-200px;"), main)


def ad_slide4(s: Slide, n, total):
    scale = '<svg width="170" height="150" viewBox="0 0 170 150"><rect x="10" y="40" width="150" height="100" rx="18" fill="#1E293B" stroke="#FBBF24" stroke-width="4"/><rect x="40" y="58" width="90" height="36" rx="8" fill="#05080F" stroke="#475569" stroke-width="2"/><path d="M85 76 L110 66" stroke="#FBBF24" stroke-width="4" stroke-linecap="round"/><circle cx="85" cy="76" r="5" fill="#FBBF24"/></svg>'
    lines = "".join(f'<div style="display:flex; gap:14px; align-items:center;"><span class="t mono" style="font-size:24px; color:#FBBF24;">{i}</span><span class="t" style="font-size:26px; color:#F8FAFC; font-weight:700;">{esc(s.r(k))}</span></div>' for i, k in enumerate(["類比一", "類比二", "類比三"], 1))
    main = f"""
{heading(s, hl='am')}
<div class="card c-am box" style="padding:26px 30px; display:grid; grid-template-columns: 180px 1fr; gap:24px; align-items:center;">
  <div class="deco">{scale}</div>
  <div style="display:flex; flex-direction:column; gap:16px;"><span class="t" style="font-size:28px; font-weight:700; color:#FDE68A;">{esc(s.r('類比標題'))}</span>{lines}</div>
</div>
{strip(s.r('所以呢'), '#FBBF24', 23)}"""
    return sframe(s, n, total, "02", "eb-am", "加了東西的代價 →", glow("g-am", "bottom:-200px; right:-220px;"), main)


def ad_slide5(s: Slide, n, total):
    cards = "".join(badge_card(f"{i:02d}", s.r(f"卡{c}標題"), s.r(f"卡{c}內文"), "co", 28, 23) for i, c in enumerate("一二三", 1))
    main = f"""
{heading(s, body=False, hl='co')}
<div style="display:flex; flex-direction:column; gap:22px;">{cards}</div>"""
    return sframe(s, n, total, "03", "eb-co", "還有一個坑 →", glow("g-co", "top:-200px; left:-200px;"), main)


def ad_slide6(s: Slide, n, total):
    a1, a2 = s.parts("路一")
    b1, b2 = s.parts("路二")
    node = lambda t, c: f'<div class="card box" style="padding:18px 22px; text-align:center; border-color:{c};"><span class="t mono" style="font-size:28px; font-weight:700; color:{c};">{esc(t)}</span></div>'
    path = lambda t, sub, cls, c: f'<div class="card {cls} box" style="padding:18px 22px;"><div class="t mono" style="font-size:25px; font-weight:700; color:{c};">{esc(t)}</div><div class="t" style="font-size:22px; color:#E2E8F0; margin-top:6px;">{esc(sub)}</div></div>'
    arrow = '<svg width="60" height="30" viewBox="0 0 60 30"><path d="M4 15 H48" stroke="#94A3B8" stroke-width="4" stroke-linecap="round"/><path d="M38 6 L52 15 L38 24" stroke="#94A3B8" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns: 170px 60px 1fr 60px 190px; gap:10px; align-items:center;">
  <div style="grid-row: span 2;">{node(s.r('起點'), '#E2E8F0')}</div>
  <div>{arrow}</div>{path(a1, a2, 'c-em', '#34D399')}<div>{arrow}</div>
  <div style="grid-row: span 2;">{node(s.r('終點'), '#FBBF24')}</div>
  <div>{arrow}</div>{path(b1, b2, 'c-co', '#FB7185')}<div>{arrow}</div>
</div>
{strip(s.r('所以呢'), '#FB7185', 23)}
<div class="note t">{esc(s.r('沒測到'))}</div>"""
    return sframe(s, n, total, "04", "eb-co", "存一份檢查法 →", glow("g-co", "top:-200px; right:-200px;"), main)


def ad_slide7(s: Slide, n, total):
    eq = '<span class="t" style="font-size:34px; color:#94A3B8;">＋</span>'.join(
        f'<span class="pill t" style="font-size:25px; padding:10px 18px; color:{c}; background:{bg};">{esc(s.r(k))}</span>'
        for k, c, bg in [("式一", "#064E3B", "#34D399"), ("式二", "#4C0519", "#FB7185"), ("式三", "#E2E8F0", "#334155")])
    groups = []
    for k, c in [("對照一", "#FB7185"), ("對照二", "#34D399")]:
        nm, v = s.parts(k)
        groups.append((nm, [(v, float(v.replace("+", "").replace("pp", "").strip()), c)]))
    bars = paired_bars(groups, [(s.r("對照標題"), "#94A3B8")], 30, [0, 10, 20, 30], "", 22)
    main = f"""
{heading(s, hl='co')}
<div class="card box" style="padding:20px 24px; display:flex; align-items:center; justify-content:center; gap:12px; flex-wrap:wrap;">{eq}</div>
{bars}
{strip(s.r('所以呢'), '#FBBF24', 22)}
{note(s)}"""
    return sframe(s, n, total, "05", "eb-co", "存一份檢查法 →", glow("g-co", "bottom:-200px; left:-220px;"), main)


def ad_slide8(s: Slide, n, total):
    steps = []
    for i, k in enumerate(["問一", "問二", "問三"], 1):
        q, a = s.parts(k)
        steps.append(f"""
<div class="card c-em box" style="padding:24px 28px; display:flex; gap:22px; align-items:flex-start;">
  <span class="t mono" style="font-size:36px; font-weight:700; color:#064E3B; background:#34D399; width:58px; height:58px; border-radius:15px; display:flex; align-items:center; justify-content:center; flex-shrink:0;">{i}</span>
  <div><div class="t" style="font-size:28px; font-weight:700; line-height:1.4;">{esc(q)}</div><div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.5; margin-top:6px;">{esc(a)}</div></div>
</div>""")
    main = f"""
{heading(s, body=False)}
<div style="display:flex; flex-direction:column; gap:18px;">{''.join(steps)}</div>
{strip(s.r('所以呢'), '#34D399', 23)}"""
    return sframe(s, n, total, "05", "", "最後：3 句帶走 →", glow("g-em", "top:-200px; left:-200px;"), main)


def ad_slide9(s: Slide, n, total):
    return takeaway(s, n, total, "你的 typed tools 還是權限邊界嗎？", s.series["name"])


AD = [ad_slide1, ad_slide2, ad_slide3, ad_slide4, ad_slide5, ad_slide6, ad_slide8, ad_slide9]

BUILDERS = {
    "bash-vs-typed-tools-results": BV,
    "intermediate-results-out-of-context": IR,
    "bash-add-ons-no-detectable-gain": AD,
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__))

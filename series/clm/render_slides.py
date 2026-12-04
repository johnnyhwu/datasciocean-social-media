"""系列「讓模型自己改 Context」（clm）的版型：Dark Editor Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯），腳本只寫結構文字（欄標、翻頁提示）。
語意色（philosophy.md）：綠＝CLM／模型自己改／保留的原文；珊瑚＝固定規則／只有摘要／被改寫的原文；
藍＝harness 與檔案系統；琥珀＝冷靜濾鏡、但書；紫＝模型自己發明的做法。
用法：uv run python series/clm/render_slides.py out/clm/<觀念>/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, TRACK_W, Slide, badge_card, esc, frame, glow, heading, marked, note,  # noqa: E402
                   paired_bars, recap, run, strip, takeaway)

CSS = """
.editor { background: #05080F; border: 1px solid rgba(148,163,184,0.22); border-radius: 14px; overflow: hidden; }
.ed-bar { display:flex; align-items:center; gap:8px; padding: 9px 14px; background: rgba(30,41,59,0.85); border-bottom: 1px solid rgba(148,163,184,0.16); }
.ed-dot { width: 11px; height: 11px; border-radius: 50%; display:inline-block; }
.ed-body { padding: 12px 14px; display:flex; flex-direction:column; gap:8px; position: relative; }
.ln { display:flex; align-items:center; gap:12px; height: 30px; }
.ln-no { width: 44px; text-align: right; font-family: 'SF Mono','Menlo',monospace; font-size: 20px; color: #64748B; flex-shrink:0; }
.ln-bar { height: 12px; border-radius: 6px; background: rgba(148,163,184,0.38); }
.memo { background: #FECDD3; color: #4C0519; border-radius: 6px; padding: 14px 18px; box-shadow: 0 10px 28px rgba(0,0,0,0.55); transform: rotate(-3deg); }
.step { display:grid; grid-template-columns: 56px 1fr; gap: 18px; align-items: center; }
.tile { background: rgba(19,26,38,0.92); border: 1px solid rgba(148,163,184,0.16); border-radius: 20px; padding: 18px 22px; }
.chip-w { display:inline-block; font-size: 22px; font-weight: 700; padding: 6px 14px; border-radius: 10px; white-space: nowrap; }
"""

SW = "#8391A7"


def sub2(text: str, lead_size=26, sub_size=21, lead_col="#F8FAFC", sub_col="#CBD5E1") -> str:
    parts = [p.strip() for p in text.split("｜")]
    sub = f'<div class="t" style="font-size:{sub_size}px; color:{sub_col}; line-height:1.45; margin-top:4px;">{esc(parts[1])}</div>' if len(parts) > 1 else ""
    return f'<div><div class="t" style="font-size:{lead_size}px; font-weight:700; color:{lead_col}; line-height:1.35;">{esc(parts[0])}</div>{sub}</div>'


def chip(text: str, tone: str) -> str:
    _, main_c, light_c, dark_c = COLORS[tone]
    return f'<span class="chip-w t" style="color:{dark_c}; background:{main_c};">{esc(text)}</span>'


def editor(title: str, body: str, accent="#64748B") -> str:
    dots = "".join(f'<span class="ed-dot" style="background:{c};"></span>' for c in ("#FB7185", "#FBBF24", "#34D399"))
    return f"""
<div class="editor">
  <div class="ed-bar">{dots}<span class="mono" style="margin-left:10px; font-size:20px; color:{accent};">{esc(title)}</span></div>
  <div class="ed-body">{body}</div>
</div>"""


def bar_line(w: int, col="rgba(148,163,184,0.38)") -> str:
    return f'<div class="ln"><span class="ln-no"></span><div class="ln-bar" style="width:{w}px; background:{col};"></div></div>'


def arrow_down(color="#64748B", h=30) -> str:
    return f'<svg width="30" height="{h}" viewBox="0 0 30 {h}" style="display:block; margin:0 auto;"><path d="M15 2 V{h - 10}" stroke="{color}" stroke-width="4" stroke-linecap="round"/><path d="M6 {h - 16} L15 {h - 5} L24 {h - 16}" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def file_icon(color="#38BDF8") -> str:
    return (f'<svg width="38" height="46" viewBox="0 0 38 46"><path d="M3 3 H25 L35 13 V43 H3 Z" fill="rgba(8,47,73,0.6)" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M25 3 V13 H35" fill="none" stroke="{color}" stroke-width="2.5"/><path d="M9 22 H29 M9 29 H29 M9 36 H22" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/></svg>')


# ================================================================ 第 1 則：clm-context-as-editable-file ＋ context-chunk-keep-offload-compress-delete


def p1_cover(s: Slide, n, total):
    widths = [270, 220, 290, 190, 260, 230, 280]
    left_lines = "".join(bar_line(w, "rgba(251,113,133,0.35)") for w in widths)
    left_ed = editor("context", f'{left_lines}<div style="position:absolute; inset:0; display:flex; align-items:center; justify-content:center;"><div class="memo box"><span class="t" style="font-size:27px; font-weight:700;">{esc(s.r("左卡便條"))}</span></div></div>', "#FDA4AF")
    nums = s.parts("右卡刪除")
    seq = [None, nums[0], nums[1], None, None, nums[2], None]
    right_lines = ""
    for k, num in enumerate(seq):
        if num is None:
            right_lines += bar_line(widths[k], "rgba(52,211,153,0.55)")
        else:
            right_lines += (f'<div class="ln"><span class="ln-no t" style="color:#FB7185; font-weight:700;">{esc(num)}</span>'
                            f'<div style="position:relative; width:{widths[k]}px; height:12px;"><div class="ln-bar" style="width:100%; background:rgba(251,113,133,0.22);"></div>'
                            f'<div style="position:absolute; left:-6px; right:-6px; top:4px; height:4px; background:#FB7185; border-radius:2px;"></div></div></div>')
    right_ed = editor("context.txt", right_lines, "#6EE7B7")
    left = f"""
<div class="card c-co box" style="padding:22px 22px; display:flex; flex-direction:column; gap:14px;">
  <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  {left_ed}
  <div class="t" style="font-size:25px; font-weight:700; color:#FECDD3; line-height:1.45;"><span class="ng">✗ </span>{esc(s.r('左卡結果'))}</div>
</div>"""
    right = f"""
<div class="card c-em box" style="padding:22px 22px; display:flex; flex-direction:column; gap:14px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="pill t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  {right_ed}
  <div class="t" style="font-size:23px; color:#A7F3D0; line-height:1.45;"><span class="ok">✓ </span>{esc(s.r('右卡動作'))}</div>
  <div class="t" style="font-size:25px; font-weight:700; color:#A7F3D0; line-height:1.45;"><span class="ok">✓ </span>{esc(s.r('右卡結果'))}</div>
</div>"""
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:start;">{left}{right}</div>"""
    glows = glow("g-co", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-bl", "右滑看 CLM 怎麼做 →", "#7DD3FC", glows, main)


def p1_ladder(s: Slide, n, total):
    rows = []
    tones = {"固定規則": "co", "人設計的選單": "co", "模型": "em", "模型自己寫程式": "em"}
    for k, (key, card_cls) in enumerate((("第一類", "c-co"), ("第二類", ""), ("第三類", "c-em"))):
        name, when, how, ex = s.parts(key)
        rows.append(f"""
<div class="card {card_cls} box" style="padding:18px 24px;">
  <div style="display:grid; grid-template-columns: 250px 1fr 1fr; gap:14px; align-items:center;">
    <span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>
    <div>{chip(when, tones[when])}</div>
    <div>{chip(how, tones[how])}</div>
  </div>
  <div class="t" style="font-size:21px; color:#CBD5E1; line-height:1.45; margin-top:10px;">{esc(ex)}</div>
</div>""")
    head = """
<div style="display:grid; grid-template-columns: 250px 1fr 1fr; gap:14px; padding:0 24px;">
  <span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">做法</span>
  <span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">誰決定何時改</span>
  <span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">誰決定怎麼改</span>
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div class="t" style="font-size:22px; color:#BAE6FD; padding:12px 18px; border-radius:12px; border:1px solid rgba(56,189,248,0.35);">{esc(s.r('定義'))}</div>
<div style="display:flex; flex-direction:column; gap:12px;">{head}{''.join(rows)}</div>"""
    return frame(n, total, s.d["label"], "eb-co", "CLM 怎麼改？ →", SW, glow("g-co", "top:-240px; right:-260px;"), main, s.series["name"])


def p1_flow(s: Slide, n, total):
    steps = []
    tones = ["bl", "em", "bl", "em"]
    for k, key in enumerate(("步驟一", "步驟二", "步驟三", "步驟四")):
        tone = tones[k]
        _, main_c, light_c, dark_c = COLORS[tone]
        steps.append(f"""
<div class="step">
  <span class="chip t" style="background:{main_c}; color:{dark_c}; border:none; width:52px; height:52px;">{k + 1}</span>
  <div class="tile box" style="border-color:{main_c}55;">{sub2(s.r(key), 26, 21, '#F8FAFC', light_c)}</div>
</div>""")
        if k < 3:
            steps.append(f'<div style="padding-left:11px;">{arrow_down("#475569", 24)}</div>')
    idle = f'<div class="box" style="border:2px dashed rgba(148,163,184,0.4); border-radius:16px; padding:14px 22px;"><span class="t" style="font-size:22px; color:#CBD5E1;">{esc(s.r("沒動"))}</span></div>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div class="card box" style="padding:22px 26px; display:flex; flex-direction:column; gap:6px;">{''.join(steps)}</div>
{idle}
{strip(s.r('所以呢'), '#FBBF24', 24)}"""
    return frame(n, total, s.d["label"], "", "放手之後呢？ →", SW, glow("g-em", "top:-220px; left:-240px;") + glow("g-bl", "bottom:-260px; right:-260px;"), main, s.series["name"])


def p1_inventions(s: Slide, n, total):
    tiles = []
    for key in ("發明一", "發明二", "發明三", "發明四"):
        name, body = s.parts(key)
        tiles.append(f"""
<div class="card c-vi box" style="padding:22px 24px; display:flex; flex-direction:column; gap:10px;">
  <span class="code-chip t" style="align-self:flex-start; color:#DDD6FE; border-color:rgba(167,139,250,0.5); font-size:23px; font-weight:700;">{esc(name)}</span>
  <div class="t" style="font-size:23px; color:#E2E8F0; line-height:1.5;">{esc(body)}</div>
</div>""")
    icons = "".join(file_icon() for _ in range(3))
    multi = f"""
<div class="card c-bl box" style="padding:22px 26px; display:flex; gap:22px; align-items:center;">
  <div style="display:flex; gap:8px; flex-shrink:0;">{icons}</div>
  <div class="t" style="font-size:23px; color:#E0F2FE; line-height:1.5;">{esc(s.r('多agent'))}</div>
</div>"""
    main = f"""
{heading(s, hl='vi', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">{''.join(tiles)}</div>
{multi}"""
    return frame(n, total, s.d["label"], "eb-vi", "真的比較好用嗎？ →", SW, glow("g-vi", "top:-220px; right:-240px;"), main, s.series["name"])


def p1_decision(s: Slide, n, total):
    tones = ["em", "bl", "am", "co", "vi"]
    rows = []
    for k, key in enumerate(("動作一", "動作二", "動作三", "動作四", "動作五")):
        cond, act, why = s.parts(key)
        tone = tones[k]
        _, main_c, light_c, dark_c = COLORS[tone]
        act_main, _, act_rest = act.partition("，")
        rest = f'<div class="t" style="font-size:20px; color:{light_c}; line-height:1.4; margin-top:6px;">{esc(act_rest)}</div>' if act_rest else ""
        ex = ""
        if key == "動作四":
            ex = f'<div class="t" style="font-size:20px; color:#FDA4AF; margin-top:6px;">↳ {esc(s.r("例子"))}</div>'
        rows.append(f"""
<div class="card box" style="padding:16px 22px; display:grid; grid-template-columns: 330px 1fr; gap:20px; align-items:center; border-left:5px solid {main_c};">
  <div class="t" style="font-size:23px; color:#E2E8F0; line-height:1.45; font-weight:700;">{esc(cond)}</div>
  <div>
    <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">{chip(act_main, tone)}<span class="t" style="font-size:20px; color:#94A3B8;">{esc(why)}</span></div>
    {rest}{ex}
  </div>
</div>""")
    head = """
<div style="display:grid; grid-template-columns: 330px 1fr; gap:20px; padding:0 22px 0 27px;">
  <span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">這一塊…</span>
  <span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">動作與理由</span>
</div>"""
    main = f"""
{heading(s, hl='vi', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:10px;">{head}{''.join(rows)}</div>
{strip(s.r('所以呢'), '#34D399', 24)}"""
    return frame(n, total, s.d["label"], "eb-vi", "先冷靜一下 →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])


def p1_bench(s: Slide, n, total):
    tones = {"選擇性保留": "em", "原地小改": "vi", "存檔與撈回": "bl"}
    tiles = []
    for key in ("任務一", "任務二", "任務三", "任務四"):
        name, op, desc = s.parts(key)
        tiles.append(f"""
<div class="card box" style="padding:14px 18px; display:flex; flex-direction:column; gap:8px;">
  <div style="display:flex; align-items:center; gap:12px; flex-wrap:wrap;"><span class="t mono" style="font-size:22px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>{chip(op, tones[op])}</div>
  <div class="t" style="font-size:20px; color:#CBD5E1; line-height:1.45;">{esc(desc)}</div>
</div>""")
    win = f'<div class="card c-em box" style="padding:16px 24px; display:flex; align-items:center; gap:14px;"><span class="ok t" style="font-size:30px; font-weight:700;">✓</span><span class="t" style="font-size:26px; font-weight:700; color:#A7F3D0; line-height:1.4;">{esc(s.r("結果"))}</span></div>'
    reasons = []
    for key in ("原因一", "原因二", "原因三"):
        head, detail = s.parts(key)
        reasons.append(f"""
<div class="card c-co box" style="padding:16px 18px; display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:24px; font-weight:700; color:#FECDD3; line-height:1.35;"><span class="ng">✗ </span>{esc(head)}</span>
  <span class="t" style="font-size:20px; color:#FDA4AF; line-height:1.45;">{esc(detail)}</span>
</div>""")
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">{''.join(tiles)}</div>
{win}
<span class="t" style="font-size:22px; font-weight:700; color:#FDA4AF;">{esc(s.r("失手標題"))}</span>
<div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:12px; margin-top:-8px;">{''.join(reasons)}</div>
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "那每一塊該怎麼處理？ →", SW, glow("g-bl", "top:-220px; left:-260px;"), main, s.series["name"])


def p1_filters(s: Slide, n, total):
    cards = []
    for k, pre in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        cards.append(f"""
<div class="card c-am box" style="padding:20px 26px; display:flex; gap:20px; align-items:flex-start;">
  <span class="t mono" style="font-size:34px; font-weight:700; color:#FBBF24; flex-shrink:0; line-height:1.2;">{k:02d}</span>
  <div style="flex:1;">
    <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">
      <span class="pill t" style="color:#451A03; background:#FBBF24;">{esc(s.r(pre + '標籤'))}</span>
      <span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(s.r(pre + '標題'))}</span>
    </div>
    <div class="t" style="font-size:21px; color:#E2E8F0; line-height:1.55; margin-top:10px;">{esc(s.r(pre + '內文'))}</div>
  </div>
</div>""")
    main = f"""
{heading(s, hl='am', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:14px;">{''.join(cards)}</div>
{strip(s.r('評價'), '#94A3B8', 23)}"""
    return frame(n, total, s.d["label"], "eb-am", "3 題帶走 →", SW, glow("g-am", "top:-220px; right:-260px;"), main, s.series["name"])


def p1_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"])



# ================================================================ 第 2 則：context-edit-cost-by-position ＋ success-gated-efficiency-advantage

def p2_cover(s: Slide, n, total):
    rows = []
    cols = ["#34D399", "#FBBF24", "#FB7185"]
    vals = []
    for key in ("條一", "條二", "條三"):
        vals.append(s.parts(key))
    mx = 12.0
    for (name, reuse, v), c in zip(vals, cols):
        w = float(v) / mx * TRACK_W
        rows.append(f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <div style="display:flex; gap:14px; align-items:baseline;"><span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC;">{esc(name)}</span><span class="t" style="font-size:20px; color:#94A3B8;">{esc(reuse)}</span></div>
  <div style="position:relative; width:{TRACK_W}px; height:50px;">
    <div class="bar" data-value="{v}" data-max="{mx}" style="position:absolute; left:0; top:6px; height:38px; width:{w:.1f}px; background:{c}; border-radius:8px;"></div>
    <span class="t mono" style="position:absolute; left:{w + 14:.1f}px; top:6px; font-size:30px; font-weight:700; color:{c}; white-space:nowrap;">{esc(v)}</span>
  </div>
</div>""")
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card box" style="padding:26px 30px; display:flex; flex-direction:column; gap:14px;">
  <span class="t" style="font-size:22px; color:#94A3B8; font-weight:700;">{esc(s.r('圖標題'))}</span>
  {''.join(rows)}
  <div style="display:flex; justify-content:space-between; align-items:center; gap:16px; margin-top:6px;">
    <span class="t" style="font-size:20px; color:#94A3B8; line-height:1.45;">{esc(s.r('註'))}</span>
    <span class="t" style="font-size:26px; font-weight:700; color:#4C0519; background:#FB7185; padding:10px 20px; border-radius:12px; white-space:nowrap;">{esc(s.r('結論'))}</span>
  </div>
</div>"""
    glows = glow("g-co", "top:-200px; right:-240px;") + glow("g-em", "bottom:-220px; left:-200px;")
    return frame(n, total, s.series["name"], "eb-co", "右滑看為什麼 →", "#FDA4AF", glows, main)


def p2_recap(s: Slide, n, total):
    return recap(s, n, total)


def blk(text: str, kind: str, flex: float = 1) -> str:
    sty = {"keep": ("rgba(56,189,248,0.22)", "#38BDF8", "#BAE6FD"),
           "new": ("rgba(52,211,153,0.22)", "#34D399", "#A7F3D0"),
           "redo": ("rgba(251,113,133,0.22)", "#FB7185", "#FECDD3"),
           "orig": ("rgba(148,163,184,0.16)", "#64748B", "#E2E8F0")}[kind]
    return f'<div class="box" style="flex:{flex}; background:{sty[0]}; border:2px solid {sty[1]}; border-radius:10px; height:58px; display:flex; align-items:center; justify-content:center;"><span class="t mono" style="font-size:26px; font-weight:700; color:{sty[2]};">{esc(text)}</span></div>'


def p2_cache(s: Slide, n, total):
    lab0, a, b, c = s.parts("列原本")
    lab1, d1 = s.parts("列追加")
    lab2, d2 = s.parts("列改中間")
    lane = lambda label, desc, blocks, col: f"""
<div class="card box" style="padding:18px 24px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; gap:14px; align-items:baseline; flex-wrap:wrap;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(label)}</span><span class="t" style="font-size:21px; color:{col};">{esc(desc)}</span></div>
  <div style="display:flex; gap:8px;">{blocks}</div>
</div>"""
    legend = "".join(f'<span class="t" style="font-size:20px; color:#CBD5E1;"><span style="display:inline-block;width:14px;height:14px;background:{cc};border-radius:3px;margin-right:8px;"></span>{esc(tx)}</span>'
                     for tx, cc in zip(s.parts("圖例"), ("#38BDF8", "#34D399", "#FB7185")))
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div style="display:flex; gap:24px; flex-wrap:wrap;">{legend}</div>
{lane(lab0, '', blk(a, 'orig') + blk(b, 'orig') + blk(c, 'orig'), '#94A3B8')}
{lane(lab1, d1, blk(a, 'keep') + blk(b, 'keep') + blk(c, 'keep') + blk('＋新', 'new', 0.8), '#A7F3D0')}
{lane(lab2, d2, blk(a, 'keep') + blk(b + "'", 'redo') + blk(c, 'redo'), '#FECDD3')}
{strip(s.r('原理'), '#38BDF8', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "那成本差多少？ →", SW, glow("g-bl", "top:-220px; left:-260px;"), main, s.series["name"])


def p2_position(s: Slide, n, total):
    total_tok = 20000
    W = 860
    lanes = []
    for key in ("情境一", "情境二"):
        label, redo, pos = s.parts(key)
        x = int(pos) / total_tok * W
        lanes.append(f"""
<div class="card box" style="padding:18px 24px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; justify-content:space-between; gap:14px; flex-wrap:wrap;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(label)}</span><span class="t" style="font-size:24px; font-weight:700; color:#FB7185;">{esc(redo)}</span></div>
  <div style="position:relative; width:{W}px; height:44px; border-radius:8px; background:rgba(56,189,248,0.22); border:2px solid #38BDF8; overflow:hidden;">
    <div style="position:absolute; left:{x:.1f}px; top:0; bottom:0; right:0; background:rgba(251,113,133,0.55);"></div>
    <div style="position:absolute; left:{x - 2:.1f}px; top:-2px; bottom:-2px; width:5px; background:#F8FAFC;"></div>
  </div>
</div>""")
    leg = "".join(f'<span class="t" style="font-size:20px; color:#CBD5E1;"><span style="display:inline-block;width:14px;height:14px;background:{cc};border-radius:3px;margin-right:8px;"></span>{esc(tx)}</span>'
                  for tx, cc in zip(s.parts("圖例"), ("#38BDF8", "#FB7185", "#F8FAFC")))
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div class="card c-bl box" style="padding:18px 24px;"><span class="t mono" style="font-size:24px; font-weight:700; color:#BAE6FD; line-height:1.5;">{esc(s.r('公式'))}</span></div>
<div style="display:flex; gap:24px; flex-wrap:wrap;">{leg}</div>
{''.join(lanes)}
<div style="display:flex; align-items:center; gap:16px;"><span class="t" style="font-size:30px; font-weight:700; color:#4C0519; background:#FB7185; padding:8px 20px; border-radius:12px;">{esc(s.r('倍數'))}</span><span class="t" style="font-size:20px; color:#94A3B8; line-height:1.45;">{esc(s.d.get('note', ''))}</span></div>
{strip(s.r('為什麼'), '#FBBF24', 22)}"""
    s._note_used = True
    return frame(n, total, s.d["label"], "eb-co", "所以怎麼排？ →", SW, glow("g-co", "top:-240px; right:-260px;"), main, s.series["name"])


def p2_layout(s: Slide, n, total):
    tones = [("rgba(56,189,248,0.18)", "#38BDF8", "#BAE6FD", "#082F49"), ("rgba(251,191,36,0.16)", "#FBBF24", "#FDE68A", "#451A03"), ("rgba(251,113,133,0.18)", "#FB7185", "#FECDD3", "#4C0519")]
    layers = []
    for key, (bg, main_c, light, dark) in zip(("層一", "層二", "層三"), tones):
        what, freq = s.parts(key)
        layers.append(f'<div class="box" style="background:{bg}; border:2px solid {main_c}; border-radius:12px; padding:16px 20px; display:flex; justify-content:space-between; align-items:center; gap:14px;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC;">{esc(what)}</span><span class="chip-w t" style="color:{dark}; background:{main_c};">{esc(freq)}</span></div>')
    side = f'<div style="display:flex; flex-direction:column; align-items:center; gap:8px; width:150px;">{arrow_down("#34D399", 200)}<span class="t" style="font-size:21px; color:#A7F3D0; text-align:center; line-height:1.4;">{esc(s.r("箭頭"))}</span></div>'
    file_ed = editor("context.txt", "".join(layers), "#7DD3FC")
    tips = "".join(f'<div class="card c-em box" style="padding:18px 22px;">{sub2(s.r(k), 25, 21, "#F8FAFC", "#A7F3D0")}</div>' for k in ("招一", "招二"))
    main = f"""
{heading(s, hl='em', sub_style='font-size:24px;')}
<div style="display:flex; gap:20px; align-items:center;"><div style="flex:1;">{file_ed}</div>{side}</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">{tips}</div>"""
    return frame(n, total, s.d["label"], "eb-em", "那怎麼教模型省錢？ →", SW, glow("g-em", "top:-220px; left:-240px;"), main, s.series["name"])


def traj(cost: str, ok: bool, val: str, val_col: str, dim: bool = False) -> str:
    mark = '<span class="ok">✓ 對</span>' if ok else '<span class="ng">✗ 錯</span>'
    op = "0.55" if dim else "1"
    return f'<div style="display:grid; grid-template-columns: 1fr auto; gap:10px; align-items:center; padding:8px 0; border-bottom:1px solid rgba(148,163,184,0.14); opacity:{op};"><span class="t" style="font-size:23px; color:#E2E8F0;">成本 <span class="mono">{esc(cost)}</span>　{mark}</span><span class="t" style="font-size:23px; font-weight:700; color:{val_col}; white-space:nowrap;">{esc(val)}</span></div>'


def p2_gate(s: Slide, n, total):
    lt, lavg = s.parts("左標")
    rt, ravg = s.parts("右標")
    def card(title, avg, keys, cls, col):
        items = ""
        for k in keys:
            cost, okw, val = s.parts(k)
            ok = okw == "對"
            vc = "#FB7185" if val.startswith("+") and not ok else ("#34D399" if val.startswith("+") else ("#FB7185" if val.startswith("−") else "#94A3B8"))
            items += traj(cost, ok, val, vc, dim=(val == "—"))
        hl, hr = s.parts("欄名")
        return f"""
<div class="card {cls} box" style="padding:20px 22px; display:flex; flex-direction:column; gap:6px;">
  <span class="t" style="font-size:25px; font-weight:700; color:{col}; line-height:1.35;">{esc(title)}</span>
  <span class="t" style="font-size:20px; color:#94A3B8;">{esc(avg)}</span>
  <div style="display:flex; justify-content:space-between; margin-top:6px;"><span class="t" style="font-size:20px; color:#94A3B8;">{esc(hl)}</span><span class="t" style="font-size:20px; color:#94A3B8;">{esc(hr)}</span></div>
  {items}
</div>"""
    left = card(lt, lavg, s.keys("左軌跡"), "c-co", "#FECDD3")
    right = card(rt, ravg, s.keys("右軌跡"), "c-em", "#A7F3D0")
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; align-items:start;">{left}{right}</div>
<div class="card c-co box" style="padding:14px 22px;"><span class="t" style="font-size:22px; color:#FECDD3; line-height:1.5;">{esc(s.r('左結果'))}</span></div>
{strip(s.r('所以呢'), '#34D399', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "訓練完真的比較省？ →", SW, glow("g-vi", "top:-220px; right:-240px;"), main, s.series["name"])


def p2_results(s: Slide, n, total):
    c_clm, c_sum = "#34D399", "#FB7185"
    def groups(prefix):
        out = []
        for k in s.keys(prefix):
            name, a, b = s.parts(k)
            out.append((name, [(f"CLM {a}", float(a), c_clm), (f"Summary {b}", float(b), c_sum)]))
        return out
    acc = paired_bars(groups("準確率"), [], 50, [0, 10, 20, 30, 40, 50], "%", name_size=22)
    cost = paired_bars(groups("成本"), [], 5, [0, 1, 2, 3, 4, 5], "", name_size=22)
    main = f"""
{heading(s, hl='em', sub_style='font-size:22px;')}
<div style="display:flex; gap:22px; align-items:center;"><span style="display:inline-block;width:14px;height:14px;background:{c_clm};border-radius:3px;"></span><span style="display:inline-block;width:14px;height:14px;background:{c_sum};border-radius:3px; margin-left:-14px;"></span><span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('圖例'))}</span></div>
<div style="display:grid; grid-template-columns:1fr; gap:10px;">
  <span class="t" style="font-size:22px; font-weight:700; color:#94A3B8;">{esc(s.r('圖一'))}</span>{acc}
  <span class="t" style="font-size:22px; font-weight:700; color:#94A3B8;">{esc(s.r('圖二'))}</span>{cost}
</div>
{strip(s.r('所以呢'), '#FBBF24', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-em", "先冷靜一下 →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])


def filters(s: Slide, n, total, swipe: str):
    cards = []
    for k, pre in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        cards.append(f"""
<div class="card c-am box" style="padding:18px 24px; display:flex; gap:18px; align-items:flex-start;">
  <span class="t mono" style="font-size:32px; font-weight:700; color:#FBBF24; flex-shrink:0; line-height:1.2;">{k:02d}</span>
  <div style="flex:1;">
    <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">
      <span class="pill t" style="color:#451A03; background:#FBBF24;">{esc(s.r(pre + '標籤'))}</span>
      <span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; line-height:1.35;">{esc(s.r(pre + '標題'))}</span>
    </div>
    <div class="t" style="font-size:21px; color:#E2E8F0; line-height:1.55; margin-top:8px;">{esc(s.r(pre + '內文'))}</div>
  </div>
</div>""")
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{''.join(cards)}</div>
{strip(s.r('評價'), '#94A3B8', 22)}"""
    return frame(n, total, s.d["label"], "eb-am", swipe, SW, glow("g-am", "top:-220px; right:-260px;"), main, s.series["name"])


def p2_filters(s: Slide, n, total):
    return filters(s, n, total, "3 題帶走 →")


def p2_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"])


# ================================================================ 第 3 則：clm-results-tight-budget-not-across-the-board ＋ clm-text-steering-and-skill-evolution

C_CLM, C_SUM, C_DEV, C_OFF = "#34D399", "#FB7185", "#FBBF24", "#94A3B8"


def chips_row(s: Slide, prefix: str, tone: str = "bl") -> str:
    _, main_c, light_c, dark_c = COLORS[tone]
    return '<div style="display:flex; gap:12px; flex-wrap:wrap;">' + "".join(
        f'<span class="t" style="font-size:21px; font-weight:700; color:{light_c}; border:1.5px solid {main_c}; border-radius:10px; padding:6px 14px;">{esc(s.r(k))}</span>' for k in s.keys(prefix)) + "</div>"


def p3_cover(s: Slide, n, total):
    rows = []
    for k in s.keys("翻譯"):
        said, real, ctx = s.parts(k)
        rows.append(f"""
<div class="card box" style="padding:16px 22px; display:grid; grid-template-columns: 300px 40px 1fr; gap:12px; align-items:center;">
  <span class="t" style="font-size:25px; font-weight:700; color:#FECDD3; line-height:1.35;">{esc(said)}</span>
  <span class="t" style="font-size:28px; color:#94A3B8; text-align:center;">→</span>
  <div><div class="t" style="font-size:25px; font-weight:700; color:#A7F3D0; line-height:1.35;">{esc(real)}</div><div class="t" style="font-size:20px; color:#94A3B8; line-height:1.4; margin-top:2px;">{esc(ctx)}</div></div>
</div>""")
    head = f'<div style="display:grid; grid-template-columns: 300px 40px 1fr; gap:12px; padding:0 22px;"><span class="t" style="font-size:21px; font-weight:700; color:#FDA4AF;">{esc(s.parts("欄名")[0])}</span><span></span><span class="t" style="font-size:21px; font-weight:700; color:#6EE7B7;">{esc(s.parts("欄名")[1])}</span></div>'
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'em')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:10px;">{head}{''.join(rows)}</div>
{note(s)}"""
    glows = glow("g-co", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;")
    return frame(n, total, s.series["name"], "eb-em", "右滑看怎麼讀 →", "#6EE7B7", glows, main)


def p3_recap(s: Slide, n, total):
    return recap(s, n, total)


def bars_from(s: Slide, prefix: str, la: str, lb: str, ca: str, cb: str, mx: float, ticks, unit=""):
    groups = []
    for k in s.keys(prefix):
        name, a, b = s.parts(k)
        av = float(a.replace("約", "").strip())
        bv = float(b.replace("約", "").strip())
        groups.append((name, [(f"{la} {a}", av, ca), (f"{lb} {b}", bv, cb)]))
    return paired_bars(groups, [], mx, ticks, unit, name_size=23)


def p3_main(s: Slide, n, total):
    bars = bars_from(s, "組", "CLM", "Summary", C_CLM, C_SUM, 80, [0, 20, 40, 60, 80], "%")
    tb_name, tb_txt = s.parts("打平")
    tb = f'<div class="card c-am box" style="padding:16px 22px; display:flex; gap:16px; align-items:center;"><span class="t mono" style="font-size:24px; font-weight:700; color:#FBBF24; white-space:nowrap;">{esc(tb_name)}</span><span class="t" style="font-size:23px; color:#FDE68A; line-height:1.45;">{esc(tb_txt)}</span></div>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:22px;')}
<span class="t" style="font-size:22px; font-weight:700; color:#94A3B8;">{esc(s.r('圖標題'))}</span>
{bars}
{tb}
{chips_row(s, '成本')}
{strip(s.r('所以呢'), '#34D399', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-em", "預算放寬會怎樣？ →", SW, glow("g-em", "top:-220px; left:-260px;"), main, s.series["name"])


def p3_budget(s: Slide, n, total):
    bars = bars_from(s, "組", "CLM", "Summary", C_CLM, C_SUM, 60, [0, 15, 30, 45, 60])
    main = f"""
{heading(s, hl='co', sub_style='font-size:22px;')}
<span class="t" style="font-size:22px; font-weight:700; color:#94A3B8;">{esc(s.r('圖標題'))}</span>
{bars}
{chips_row(s, '算力')}
{strip(s.r('所以呢'), '#FBBF24', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "換個方向：改策略 →", SW, glow("g-co", "top:-240px; right:-260px;"), main, s.series["name"])


def p3_steer(s: Slide, n, total):
    cards = []
    for pre in ("卡一", "卡二", "卡三"):
        what, instr, setting = s.parts(pre)
        body = ""
        if s.has(pre + "門檻"):
            body = '<div style="display:flex; gap:10px; flex-wrap:wrap;">' + "".join(
                f'<span class="t mono" style="font-size:22px; font-weight:700; color:#BAE6FD; background:rgba(56,189,248,0.16); border:1.5px solid #38BDF8; border-radius:10px; padding:6px 12px;">{esc(x)}</span>' for x in s.parts(pre + "門檻")) + "</div>"
        else:
            label, a, b = s.parts(pre + "比例")
            rows = ""
            for tag, v, c in ((s.parts("圖例")[0], a, C_OFF), (s.parts("圖例")[1], b, "#38BDF8")):
                w = float(v) * TRACK_W
                rows += f'<div style="display:flex; align-items:center; gap:12px;"><span class="t" style="font-size:20px; color:#CBD5E1; width:80px;">{esc(tag)}</span><div style="position:relative; width:{TRACK_W}px; height:30px;"><div class="bar" data-value="{v}" data-max="1" style="position:absolute; left:0; top:4px; height:22px; width:{w:.1f}px; background:{c}; border-radius:6px; min-width:{0 if float(v) else 4}px;"></div><span class="t mono" style="position:absolute; left:{w + 12:.1f}px; top:0; font-size:22px; font-weight:700; color:{c};">{esc(v)}</span></div></div>'
            body = f'<span class="t" style="font-size:20px; color:#94A3B8;">{esc(label)}</span>{rows}'
        cards.append(f"""
<div class="card box" style="padding:14px 22px; display:flex; flex-direction:column; gap:8px;">
  <div style="display:flex; gap:12px; align-items:baseline; flex-wrap:wrap;"><span class="chip-w t" style="color:#082F49; background:#38BDF8;">{esc(what)}</span><span class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(instr)}</span></div>
  {body}
  <span class="t" style="font-size:20px; color:#94A3B8; line-height:1.4;">{esc(setting)}</span>
</div>""")
    main = f"""
{heading(s, hl='bl', sub_style='font-size:22px;')}
<div style="display:flex; flex-direction:column; gap:10px;">{''.join(cards)}</div>
{strip(s.r('所以呢'), '#FBBF24', 21)}"""
    return frame(n, total, s.d["label"], "eb-bl", "那讓模型自己改指令？ →", SW, glow("g-bl", "top:-220px; left:-260px;"), main, s.series["name"])


def p3_evolve(s: Slide, n, total):
    bars = bars_from(s, "組", "dev", "test", C_DEV, C_CLM, 100, [0, 25, 50, 75, 100], "%")
    main = f"""
{heading(s, hl='am', sub_style='font-size:22px;')}
<div class="t" style="font-size:21px; color:#BAE6FD; padding:12px 18px; border-radius:12px; border:1px solid rgba(56,189,248,0.35); line-height:1.5;">{esc(s.r('定義'))}</div>
{bars}
{strip(s.r('所以呢'), '#FBBF24', 22)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", "先冷靜一下 →", SW, glow("g-am", "top:-220px; right:-260px;"), main, s.series["name"])


def p3_filters(s: Slide, n, total):
    return filters(s, n, total, "什麼時候該放手？ →")


def p3_when(s: Slide, n, total):
    tones = {"直接": "em", "間接": "am", "沒有": "co"}
    rows = []
    for k in s.keys("條件"):
        cond, level, ev = s.parts(k)
        tone = next(v for key, v in tones.items() if level.startswith(key))
        _, main_c, light_c, dark_c = COLORS[tone]
        rows.append(f"""
<div class="card box" style="padding:18px 24px; border-left:6px solid {main_c}; display:grid; grid-template-columns: 200px 1fr; gap:16px; align-items:center;">
  <div style="display:flex; flex-direction:column; gap:8px;"><span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(cond)}</span><span class="chip-w t" style="color:{dark_c}; background:{main_c}; align-self:flex-start;">{esc(level)}</span></div>
  <span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.5;">{esc(ev)}</span>
</div>""")
    head = f'<div style="display:grid; grid-template-columns: 200px 1fr; gap:16px; padding:0 30px;"><span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">{esc(s.parts("欄名")[0])}</span><span class="t" style="font-size:21px; color:#94A3B8; font-weight:700;">{esc(s.parts("欄名")[1])}</span></div>'
    main = f"""
{heading(s, hl='em', sub_style='font-size:23px;')}
<div style="display:flex; flex-direction:column; gap:12px;">{head}{''.join(rows)}</div>
{strip(s.r('所以呢'), '#FBBF24', 22)}"""
    return frame(n, total, s.d["label"], "eb-em", "3 題帶走 →", SW, glow("g-em", "bottom:-260px; left:-260px;"), main, s.series["name"])


def p3_takeaway(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", s.series["name"])

BUILDERS = {
    "clm-context-as-editable-file": [p1_cover, p1_ladder, p1_flow, p1_inventions, p1_bench, p1_decision, p1_filters, p1_takeaway],
    "context-edit-cost-by-position": [p2_cover, p2_recap, p2_cache, p2_position, p2_layout, p2_gate, p2_results, p2_filters, p2_takeaway],
    "clm-results-tight-budget-not-across-the-board": [p3_cover, p3_recap, p3_main, p3_budget, p3_steer, p3_evolve, p3_filters, p3_when, p3_takeaway],
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

"""獨立貼文「Agent 呼叫工具，該用 JSON 還是寫程式？」的版型：Dark Editorial × Bento，1080×1350。

共用核心 `scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
用法：uv run python standalone/ptc-vs-json-tool-calling-audit/render_slides.py out/standalone/ptc-vs-json-tool-calling-audit/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (TRACK_W, Slide, esc, frame, glow, heading, note, run, strip)  # noqa: E402

EM, CO, AM, BL, SL = "#34D399", "#FB7185", "#FBBF24", "#38BDF8", "#94A3B8"
SW = "#8391A7"
CSS = """
.pill { display:inline-block; padding:8px 18px; border-radius:999px; font-weight:700; }
.kv-row { display:flex; align-items:flex-start; justify-content:space-between; gap:18px; }
"""


def pill(text: str, fg: str, bg: str, size: int = 22) -> str:
    return f'<span class="pill t" style="color:{fg}; background:{bg}; font-size:{size}px; align-self:flex-start;">{esc(text)}</span>'


def bar(name: str, label: str, val: float, axis_max: float, color: str) -> str:
    w = max(0.0, val / axis_max * TRACK_W)
    return f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <div class="t" style="font-size:24px; font-weight:700; color:#E2E8F0;">{esc(name)}</div>
  <div class="bar-track" style="position:relative; width:{TRACK_W}px; height:42px;">
    <div class="bar" data-value="{val}" data-max="{axis_max}" style="position:absolute; left:0; top:6px; height:30px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t mono" style="position:absolute; left:{w + (14 if val else 0):.1f}px; top:3px; font-size:25px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span>
  </div>
</div>"""


def cover(s: Slide, n, total):
    left = f"""
<div class="card c-co box" style="padding:26px 24px; display:flex; flex-direction:column; gap:18px; justify-content:space-between;">
  {pill(s.r('左標題'), '#FDA4AF', 'rgba(244,63,94,0.16)', 22)}
  <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; line-height:1.5;">{esc(s.r('左說明'))}</div>
  <div class="t" style="font-size:24px; font-weight:700; color:#FECDD3; line-height:1.45;">{esc(s.r('左風險'))}</div>
</div>"""
    right = f"""
<div class="card c-bl box" style="padding:26px 24px; display:flex; flex-direction:column; gap:18px; justify-content:space-between;">
  {pill(s.r('右標題'), '#7DD3FC', 'rgba(56,189,248,0.16)', 22)}
  <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; line-height:1.5;">{esc(s.r('右說明'))}</div>
  <div class="t" style="font-size:24px; font-weight:700; color:#BAE6FD; line-height:1.45;">{esc(s.r('右亮點'))}</div>
</div>"""
    body = f"""
{heading(s, size='h1', hl='bl')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:24px; margin-top:8px;">
  {left}{right}
</div>"""
    return frame(n, total, s.d["label"], "eb-bl", "往右滑拆數據 →", SW, glow("g-bl", "left:-120px;top:-140px;") + glow("g-co", "left:520px;top:740px;"), body)


def context_slide(s: Slide, n, total):
    c1 = f"""
<div class="card c-am box" style="display:flex; flex-direction:column; gap:14px;">
  {pill(s.r('上標題'), '#FCD34D', 'rgba(245,158,11,0.16)', 23)}
  <div class="t" style="font-size:26px; color:#F8FAFC; line-height:1.55;">{esc(s.r('上流程'))}</div>
  <div class="t" style="font-size:23px; color:#FDE68A; font-weight:700;">{esc(s.r('上代價'))}</div>
</div>"""
    c2 = f"""
<div class="card c-bl box" style="display:flex; flex-direction:column; gap:14px;">
  {pill(s.r('下標題'), '#7DD3FC', 'rgba(56,189,248,0.16)', 23)}
  <div class="t" style="font-size:26px; color:#F8FAFC; line-height:1.55;">{esc(s.r('下流程'))}</div>
  <div class="t" style="font-size:23px; color:#BAE6FD; font-weight:700;">{esc(s.r('下特點'))}</div>
</div>"""
    body = f"{heading(s, hl='bl')}<div style='display:flex; flex-direction:column; gap:20px;'>{c1}{c2}</div>{strip(s.r('所以呢'), BL)}"
    return frame(n, total, s.d["label"], "eb-bl", "看實測陷阱 →", SW, glow("g-bl", "left:560px;top:-100px;"), body)


def bug_slide(s: Slide, n, total):
    chart = f"""
<div class="card c-co box" style="display:flex; flex-direction:column; gap:18px;">
  {pill(s.r('崩盤標'), '#FDA4AF', 'rgba(244,63,94,0.18)', 22)}
  {bar(s.r('模型一'), s.r('數一'), 26.9, 30.0, CO)}
  {bar(s.r('模型二'), s.r('數二'), 24.3, 30.0, CO)}
  {bar(s.r('模型三'), s.r('數三'), 19.8, 30.0, CO)}
</div>
<div class="card c-em box" style="display:flex; flex-direction:column; gap:10px;">
  {pill(s.r('排除標'), '#6EE7B7', 'rgba(16,185,129,0.16)', 22)}
  <div class="t" style="font-size:25px; color:#F8FAFC; line-height:1.55;">{esc(s.r('排除後'))}</div>
</div>"""
    body = f"{heading(s, hl='co')}{chart}{note(s)}"
    return frame(n, total, s.d["label"], "eb-co", "看高扇出斷崖 →", SW, glow("g-co", "left:-140px;top:260px;"), body)


def cliff_slide(s: Slide, n, total):
    chart = f"""
<div class="card c-am box" style="display:flex; flex-direction:column; gap:16px;">
  {pill(s.r('斷崖標'), '#FCD34D', 'rgba(245,158,11,0.16)', 22)}
  {bar(s.r('點一'), s.r('值一'), 100.0, 100.0, EM)}
  {bar(s.r('點二'), s.r('值二'), 75.0, 100.0, AM)}
  {bar(s.r('點三'), s.r('值三'), 0.0, 100.0, CO)}
  {bar(s.r('點四'), s.r('值四'), 100.0, 100.0, BL)}
</div>
<div class="card c-bl box" style="display:flex; flex-direction:column; gap:10px;">
  <div class="t" style="font-size:24px; color:#7DD3FC; font-weight:700;">{esc(s.r('交叉標'))}</div>
  <div class="t" style="font-size:24px; color:#F8FAFC; line-height:1.5;">{esc(s.r('交叉文'))}</div>
</div>"""
    body = f"{heading(s, hl='am')}{chart}{note(s)}"
    return frame(n, total, s.d["label"], "eb-am", "看評測陷阱 →", SW, glow("g-am", "left:540px;top:180px;"), body)


def traps_slide(s: Slide, n, total):
    cards = []
    for k, cls, fg in [("陷阱一", "c-co", "#FDA4AF"), ("陷阱二", "c-am", "#FCD34D"), ("陷阱三", "c-bl", "#7DD3FC"), ("陷阱四", "c-vi", "#C4B5FD")]:
        t_head, t_desc = s.r(k).split("｜", 1)
        cards.append(f"""
<div class="card {cls} box" style="padding:22px 24px; display:flex; flex-direction:column; gap:10px;">
  <div class="t" style="font-size:26px; font-weight:700; color:{fg};">{esc(t_head)}</div>
  <div class="t" style="font-size:23px; color:#E2E8F0; line-height:1.5;">{esc(t_desc)}</div>
</div>""")
    grid = f'<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{"".join(cards)}</div>'
    body = f"{heading(s, hl='vi')}{grid}{strip(s.r('所以呢'), AM)}"
    return frame(n, total, s.d["label"], "eb-vi", "看選型表 →", SW, glow("g-vi", "left:-100px;top:420px;"), body)


def decision_slide(s: Slide, n, total):
    rows_html = []
    for k, cls, fg in [("情境一", "c-em", "#6EE7B7"), ("情境二", "c-am", "#FCD34D"), ("情境三", "c-bl", "#7DD3FC")]:
        a, b, c = s.r(k).split("｜", 2)
        rows_html.append(f"""
<div class="card {cls} box" style="padding:22px 26px; display:flex; flex-direction:column; gap:10px;">
  <div class="kv-row">
    <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(a)}</div>
    <div class="t" style="font-size:24px; font-weight:700; color:{fg}; white-space:nowrap;">{esc(b)}</div>
  </div>
  <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.5;">{esc(c)}</div>
</div>""")
    share_box = f"""
<div class="card box" style="padding:20px 26px; border:1.5px solid rgba(52,211,153,0.45); background:rgba(16,185,129,0.10);">
  <div class="t" style="font-size:26px; font-weight:700; color:#6EE7B7;">{esc(s.r('轉傳'))}</div>
</div>"""
    body = f"{heading(s, hl='em')}<div style='display:flex; flex-direction:column; gap:16px;'>{''.join(rows_html)}</div>{share_box}"
    return frame(n, total, s.d["label"], "eb-em", "3 句帶走 →", SW, glow("g-em", "left:520px;top:620px;"), body)


def takeaway_slide(s: Slide, n, total):
    items = []
    for num, k, color in [("01", "帶走一", BL), ("02", "帶走二", AM), ("03", "帶走三", EM)]:
        head, tail = s.r(k).split("｜", 1)
        items.append(f"""
<div class="card box" style="padding:22px 26px; display:flex; align-items:flex-start; gap:20px;">
  <span class="chip t" style="color:{color}; border-color:{color}; flex-shrink:0;">{num}</span>
  <div style="display:flex; flex-direction:column; gap:6px;">
    <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(head)}</div>
    <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.5;">{esc(tail)}</div>
  </div>
</div>""")
    meta = f"""
<div class="card box" style="padding:18px 24px; display:flex; flex-direction:column; gap:8px;">
  <div class="t" style="font-size:22px; color:#94A3B8;">{esc(s.r('來源'))}</div>
  <div class="t mono" style="font-size:22px; color:#7DD3FC; font-weight:700;">{esc(s.r('連結'))}</div>
</div>"""
    body = f"{heading(s, hl='em')}<div style='display:flex; flex-direction:column; gap:16px;'>{''.join(items)}</div>{meta}"
    return frame(n, total, s.d["label"], "eb-em", "先收藏備查", SW, glow("g-em", "left:-120px;top:640px;"), body)


BUILDERS = {
    "ptc-vs-json-tool-calling-audit": [
        cover,
        context_slide,
        bug_slide,
        cliff_slide,
        traps_slide,
        decision_slide,
        takeaway_slide,
    ]
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__))

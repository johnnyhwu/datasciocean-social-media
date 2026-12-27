"""獨立貼文「RAG 一直答錯，換個強一點的 LLM 就好？」的版型：Dark Branch Editorial × Bento，1080×1350。

共用核心 `scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）；這裡只寫每一張怎麼排，圖上每段字都從 spec 讀
（rows 沒用到會報錯），腳本只寫結構文字（翻頁提示、軸刻度）。語意色見 philosophy.md。
用法：uv run python standalone/decisionrag-tree-navigation-decision-model/render_slides.py out/standalone/decisionrag-tree-navigation-decision-model/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (TRACK_W, Slide, esc, frame, glow, heading, note, run, strip, takeaway)  # noqa: E402

EM, CO, AM, BL, SL = "#34D399", "#FB7185", "#FBBF24", "#38BDF8", "#94A3B8"
SW = "#8391A7"

CSS = """
.node { position:absolute; border-radius: 12px; }
.n-on { background: rgba(52,211,153,0.24); border: 2.5px solid #34D399; box-shadow: 0 0 22px rgba(52,211,153,0.28); }
.n-off { background: transparent; border: 2.5px dashed rgba(251,113,133,0.75); }
"""


def pill(text: str, fg: str, bg: str, size: int = 22) -> str:
    return f'<span class="pill t" style="color:{fg}; background:{bg}; font-size:{size}px; align-self:flex-start;">{esc(text)}</span>'


def tree(levels: list[list[tuple[float, str]]], edges: list[tuple[int, int, int]], w: int, ys: list[int], nw: int, nh: int) -> str:
    """樹：levels[層] = [(中心 x, 狀態 on／off), …]；edges = (層, 上層序號, 下層序號)。線的顏色跟著下層節點。純示意、不含文字。"""
    h = ys[-1] + nh
    lines = []
    for lv, a, b in edges:
        x1, _ = levels[lv][a]
        x2, st = levels[lv + 1][b]
        y1, y2 = ys[lv] + nh, ys[lv + 1]
        style = {"on": f'stroke="{EM}" stroke-width="4"', "off": f'stroke="{CO}" stroke-width="2.5" stroke-dasharray="7 7" opacity="0.75"'}[st]
        lines.append(f'<path d="M{x1} {y1} C{x1} {(y1 + y2) / 2} {x2} {(y1 + y2) / 2} {x2} {y2}" fill="none" {style}/>')
    nodes = "".join(f'<div class="node n-{st}" style="left:{x - nw / 2}px; top:{ys[i]}px; width:{nw}px; height:{nh}px;"></div>'
                    for i, lv in enumerate(levels) for x, st in lv)
    return f'<div style="position:relative; width:{w}px; height:{h}px;"><svg width="{w}" height="{h}" style="position:absolute; left:0; top:0;">{"".join(lines)}</svg>{nodes}</div>'


def bar(name: str, label: str, val: float, axis_max: float, color: str) -> str:
    w = val / axis_max * TRACK_W
    return f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <div class="t" style="font-size:25px; font-weight:700; color:#E2E8F0;">{esc(name)}</div>
  <div class="bar-track" style="position:relative; width:{TRACK_W}px; height:46px;">
    <div class="bar" data-value="{val}" data-max="{axis_max}" style="position:absolute; left:0; top:7px; height:32px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t mono" style="position:absolute; left:{w + (14 if val else 0):.1f}px; top:3px; font-size:27px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span>
  </div>
</div>"""


def axis(ticks: list[float], axis_max: float, unit: str = "%") -> str:
    tk = "".join(f'<div style="position:absolute; left:{v / axis_max * TRACK_W:.1f}px; top:4px; {"" if v == 0 else "transform:translateX(-50%);"}"><span class="t mono" style="font-size:20px; color:#94A3B8; white-space:nowrap;">{v:g}{unit}</span></div>' for v in ticks)
    return f'<div style="position:relative; width:{TRACK_W}px; height:30px; border-top:1px solid rgba(148,163,184,0.3);">{tk}</div>'


# ================================================================ 投影片


def cover(s: Slide, n, total):
    doc = lambda x, y: (f'<div style="position:absolute; left:{x}px; top:{y}px; width:44px; height:56px; border-radius:8px; '
                        'background:rgba(148,163,184,0.55);"></div>')
    left = f"""
<div class="card c-co box" style="padding:26px 24px; display:flex; flex-direction:column; gap:18px; justify-content:space-between;">
  {pill(s.r('左標題'), '#FDA4AF', 'rgba(244,63,94,0.16)', 23)}
  <div style="position:relative; width:400px; height:330px;">
    {doc(20, 0)}{doc(84, 0)}{doc(148, 0)}{doc(212, 0)}{doc(276, 0)}
    <svg width="400" height="330" style="position:absolute; left:0; top:0;">
      <path d="M14 78 L112 168 L112 212 M326 78 L228 168 L228 212" fill="none" stroke="{SL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
    {doc(121, 226)}{doc(175, 226)}
    <div style="position:absolute; left:276px; top:150px; width:74px; height:92px; border-radius:12px; border:4px dashed {CO}; background:rgba(251,113,133,0.26); box-shadow:0 0 34px rgba(251,113,133,0.45);"></div>
    <span class="t" style="position:absolute; left:246px; top:254px; font-size:27px; font-weight:700; color:#FDA4AF; white-space:nowrap;">{esc(s.r('左漏'))}</span>
  </div>
  <div class="t" style="font-size:25px; font-weight:700; color:#FECDD3; line-height:1.45;"><span class="ng">✗ </span>{esc(s.r('左結果'))}</div>
</div>"""
    ys = [0, 132, 264]
    lv = [[(120, "off"), (270, "on")], [(80, "off"), (160, "off"), (240, "on"), (320, "off")], [(195, "off"), (285, "on")]]
    ed = [(0, 0, 0), (0, 0, 1), (0, 1, 2), (0, 1, 3), (1, 2, 0), (1, 2, 1)]
    labels = "".join(f'<span class="t" style="position:absolute; left:0; top:{y + 10}px; font-size:22px; font-weight:700; color:#A7F3D0;">{esc(t)}</span>' for t, y in zip(s.parts('右層'), ys))
    right = f"""
<div class="card c-em box" style="padding:26px 24px; display:flex; flex-direction:column; gap:18px; justify-content:space-between; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  {pill(s.r('右標題'), '#064E3B', EM, 23)}
  <div style="position:relative; width:400px; height:330px;">{labels}<div style="position:absolute; left:10px; top:0;">{tree(lv, ed, 390, ys, 46, 50)}</div></div>
  <div class="t" style="font-size:25px; font-weight:700; color:#A7F3D0; line-height:1.45;"><span class="ok">✓ </span>{esc(s.r('右結果'))}</div>
</div>"""
    main = f"""
{heading(s, 'h1', 'co')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    glows = glow("g-co", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;")
    return frame(n, total, s.d["label"], "eb-co", "右滑看它漏在哪 →", "#FDA4AF", glows, main)


def missing_word(s: Slide, n, total):
    def rank(key, tone):
        name, why = s.parts(key)
        hot = tone == "co"
        return f"""
<div class="box" style="display:flex; align-items:center; gap:20px; padding:16px 22px; border-radius:16px; {'border:2.5px dashed ' + CO + '; background:rgba(251,113,133,0.10);' if hot else 'border:1.5px solid rgba(148,163,184,0.35); background:rgba(148,163,184,0.10);'}">
  <span class="t mono" style="font-size:27px; font-weight:700; color:{'#FDA4AF' if hot else '#E2E8F0'}; white-space:nowrap;">{esc(name)}</span>
  <span class="t" style="font-size:23px; color:#CBD5E1; line-height:1.4;">{esc(why)}</span>
</div>"""
    main = f"""
{heading(s, hl='co')}
<div class="box" style="background:rgba(30,41,59,0.9); border-radius:22px 22px 22px 5px; padding:20px 28px; align-self:flex-start;"><span class="t" style="font-size:29px; color:#F8FAFC; font-weight:700;">{esc(s.r('問題'))}</span></div>
<div class="card box" style="display:flex; flex-direction:column; gap:14px;">
  <span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(s.r('字面標題'))}</span>
  {rank('字面前', 'sl')}{rank('字面後', 'co')}
</div>
<div class="card box" style="display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(s.r('向量標題'))}</span>
  <span class="t" style="font-size:24px; color:#CBD5E1; line-height:1.55;">{esc(s.r('向量說明'))}</span>
</div>
{strip(s.r('所以呢'), CO, 26)}"""
    return frame(n, total, s.d["label"], "eb-co", "那換誰來挑？ →", SW, glow("g-co", "top:-220px; right:-240px;"), main)


def tree_slide(s: Slide, n, total):
    ys = [14, 152, 290, 428]
    lv = [[(90, "on"), (300, "on"), (510, "off")],
          [(50, "off"), (130, "on"), (260, "on"), (340, "off"), (470, "off"), (550, "off")],
          [(90, "off"), (160, "on"), (230, "on"), (300, "off")],
          [(195, "on")]]
    ed = [(0, 0, 0), (0, 0, 1), (0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 2, 5), (1, 1, 0), (1, 1, 1), (1, 2, 2), (1, 2, 3), (2, 1, 0), (2, 2, 0)]
    labs = []
    for key, y in zip(("層一", "層二", "層三", "層四"), ys):
        name, q = s.parts(key)
        kind, _, ask = q.partition("：")
        c = AM if key == "層四" else BL
        labs.append(f"""
<div style="position:absolute; left:0; top:{y - 10}px; width:290px;">
  <div style="display:flex; align-items:center; gap:12px;"><span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(name)}</span>
  <span class="pill t" style="color:{c}; border:1.5px solid {c};">{esc(kind)}</span></div>
  <div class="t" style="font-size:22px; color:#CBD5E1; margin-top:6px; white-space:nowrap;">{esc(ask)}</div>
</div>""")
    key = lambda cls, k: f'<span style="display:inline-flex; align-items:center; gap:10px;"><span class="node {cls}" style="position:static; width:28px; height:28px; border-radius:8px;"></span><span class="t" style="font-size:22px; color:#CBD5E1;">{esc(s.r(k))}</span></span>'
    main = f"""
{heading(s)}
<div class="card box" style="padding:28px 30px 24px; display:flex; flex-direction:column; gap:20px;">
  <div style="position:relative; height:490px;">{''.join(labs)}<div style="position:absolute; left:296px; top:0;">{tree(lv, ed, 584, ys, 58, 52)}</div></div>
  <div style="display:flex; gap:34px; border-top:1px solid rgba(148,163,184,0.2); padding-top:18px;">{key('n-on', '圖例留')}{key('n-off', '圖例剪')}</div>
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "題目怎麼出？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def two_questions(s: Slide, n, total):
    def cand(key, color):
        name, v = s.parts(key)
        return f"""
<div style="display:flex; flex-direction:column; gap:8px;">
  <div style="display:flex; justify-content:space-between;"><span class="t" style="font-size:24px; color:#E2E8F0;">{esc(name)}</span><span class="t mono" style="font-size:26px; font-weight:700; color:{color};">{esc(v)}</span></div>
  <div style="height:22px; border-radius:7px; background:rgba(148,163,184,0.16);"><div style="height:22px; border-radius:7px; width:{float(v) * 100:.0f}%; background:{color};"></div></div>
</div>"""
    parts = [s.parts(k) for k in ("右一", "右二")]
    shared = "".join(f'<div style="height:64px; width:{float(v) * 100:.0f}%; background:{c}; {r}"></div>' for (_, v), c, r in zip(parts, (AM, "#64748B"), ("border-radius:10px 0 0 10px;", "border-radius:0 10px 10px 0; border-left:3px solid #090D16;")))
    lab = "".join(f'<div style="display:flex; justify-content:space-between;"><span class="t" style="font-size:24px; color:#E2E8F0;"><span style="display:inline-block; width:18px; height:18px; border-radius:5px; background:{c}; margin-right:10px;"></span>{esc(nm)}</span><span class="t mono" style="font-size:26px; font-weight:700; color:{tc};">{esc(v)}</span></div>' for (nm, v), c, tc in zip(parts, (AM, "#64748B"), (AM, "#CBD5E1")))
    col = lambda tone, color, title, body, total_, use: f"""
<div class="card {tone} box" style="padding:26px 26px; display:flex; flex-direction:column; gap:20px; justify-content:space-between;">
  <div class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(title)}</div>
  <div style="display:flex; flex-direction:column; gap:20px; min-height:230px; justify-content:center;">{body}</div>
  <div class="t" style="font-size:25px; font-weight:700; color:{color};">{esc(total_)}</div>
  <div class="t" style="font-size:23px; color:#CBD5E1; line-height:1.5; border-top:1px solid rgba(148,163,184,0.2); padding-top:16px;">{esc(use)}</div>
</div>"""
    left = "".join(cand(k, BL) for k in ("左一", "左二", "左三"))
    right = f'<div style="display:flex;">{shared}</div>{lab}'
    main = f"""
{heading(s, hl='bl')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">
  {col('c-bl', BL, s.r('左標題'), left, s.r('左結'), s.r('左用途'))}
  {col('c-am', AM, s.r('右標題'), right, s.r('右結'), s.r('右用途'))}
</div>
{strip(s.r('所以呢'), BL, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "判斷錯了怎麼辦？ →", SW, glow("g-bl", "top:-220px; left:-240px;"), main)


def pruned(s: Slide, n, total):
    bars = ""
    for key, c in (("橫條一", CO), ("橫條二", EM), ("橫條三", SL)):
        name, v = s.parts(key)
        bars += bar(name, f"{v}%", float(v), 15, c)
    main = f"""
{heading(s, hl='co')}
<div class="card box" style="padding:28px 34px 22px; display:flex; flex-direction:column; gap:20px;">
  <div><div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r('圖標題'))}</div>
  <div class="t" style="font-size:22px; color:#94A3B8; margin-top:6px;">{esc(s.r('圖範圍'))}</div></div>
  {bars}{axis([0, 5, 10, 15], 15)}
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "那對上 GPT-5 呢？ →", SW, glow("g-co", "top:-240px; left:-260px;"), main)


def hybrid(s: Slide, n, total):
    """以 GPT-5 重排為 0 的左右橫條：往右＝比它高，往左＝比它低。全幅 12（−5～+7）＝TRACK_W，長度與數值成正比（程式 B 驗）。"""
    span, zero = 12, 5
    px = TRACK_W / span
    x0 = zero * px

    def row(v: str, color: str, top: int) -> str:
        val = float(v.replace("−", "-").rstrip("%"))
        w = abs(val) * px
        left = x0 if val >= 0 else x0 - w
        pos = f"left:{x0 + w + 12:.1f}px" if val >= 0 else f"right:{TRACK_W - x0 + w + 12:.1f}px"
        return (f'<div class="bar" data-value="{abs(val)}" data-max="{span}" style="position:absolute; left:{left:.1f}px; top:{top + 5}px; height:24px; width:{w:.1f}px; background:{color}; border-radius:5px;"></div>'
                f'<span class="t mono" style="position:absolute; {pos}; top:{top}px; font-size:24px; line-height:34px; font-weight:700; color:{color}; white-space:nowrap;">{esc(v)}</span>')

    groups = ""
    for key in ("組一", "組二", "組三", "組四"):
        name, metric, a, b = s.parts(key)
        groups += f"""
<div>
  <div style="display:flex; align-items:baseline; gap:14px;"><span class="t" style="font-size:25px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(name)}</span><span class="t" style="font-size:21px; color:#94A3B8; white-space:nowrap;">{esc(metric)}</span></div>
  <div style="position:relative; width:{TRACK_W}px; height:76px; margin-top:4px;"><div style="position:absolute; left:{x0 - 1:.1f}px; top:0; width:2px; height:76px; background:rgba(226,232,240,0.6);"></div>{row(a, CO, 2)}{row(b, EM, 38)}</div>
</div>"""
    lg = "".join(f'<span class="t" style="font-size:23px; color:{c}; font-weight:700;"><span style="display:inline-block; width:18px; height:18px; border-radius:5px; background:{c}; margin-right:10px;"></span>{esc(s.r(k))}</span>' for k, c in (("圖例一", CO), ("圖例二", EM)))
    main = f"""
{heading(s)}
<div class="card box" style="padding:24px 34px 20px; display:flex; flex-direction:column; gap:14px;">
  <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(s.r('圖標題'))}</div>
  <div style="display:flex; gap:34px;">{lg}</div>
  {groups}
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "還有什麼會害它漏？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def description(s: Slide, n, total):
    def col(side, tone, color, mark):
        on = mark == "✓"
        return f"""
<div class="card {tone} box" style="padding:26px 26px; display:flex; flex-direction:column; gap:20px;">
  {pill(s.r(side + '標題'), '#064E3B' if on else '#FDA4AF', EM if on else 'rgba(244,63,94,0.16)', 23)}
  <div class="box" style="border-radius:16px; padding:22px 22px; min-height:150px; {'border:2.5px solid ' + EM if on else 'border:2.5px dashed ' + CO};"><span class="t" style="font-size:27px; color:#F8FAFC; line-height:1.55; font-weight:700;">{esc(s.r(side + '描述'))}</span></div>
  <div class="t" style="font-size:25px; font-weight:700; color:{color}; line-height:1.45;">{mark} {esc(s.r(side + '結果'))}</div>
</div>"""
    main = f"""
{heading(s, hl='am')}
<div class="box" style="background:rgba(30,41,59,0.9); border-radius:22px 22px 22px 5px; padding:20px 28px; align-self:flex-start;"><span class="t" style="font-size:29px; color:#F8FAFC; font-weight:700;">{esc(s.r('問題'))}</span></div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{col('左', 'c-co', '#FDA4AF', '✗')}{col('右', 'c-em', '#6EE7B7', '✓')}</div>
{strip(s.r('所以呢'), AM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", "能直接照做嗎？ →", SW, glow("g-am", "top:-220px; right:-240px;"), main)


def filters(s: Slide, n, total):
    cards = []
    for k, key in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        lead, body = s.parts(key)
        cards.append(f"""
<div class="card c-am box" style="padding:26px 30px; display:flex; gap:22px; align-items:flex-start;">
  <span class="t mono" style="font-size:32px; font-weight:700; color:{AM}; flex-shrink:0; line-height:1.3;">{k:02d}</span>
  <div><div class="t" style="font-size:30px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:24px; color:#CBD5E1; line-height:1.6; margin-top:10px;">{esc(body)}</div></div>
</div>""")
    main = f"""
{heading(s, hl='am')}
<div style="display:flex; flex-direction:column; gap:20px;">{''.join(cards)}</div>"""
    return frame(n, total, s.d["label"], "eb-am", "30 秒複習 →", SW, glow("g-am", "top:-220px; left:-240px;"), main)


def end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", None)


BUILDERS = {"decisionrag-tree-navigation-decision-model": [cover, missing_word, tree_slide, two_questions, pruned, hybrid, description, filters, end]}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

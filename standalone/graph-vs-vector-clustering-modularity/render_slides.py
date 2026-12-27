"""獨立貼文「問 AI『他是誰』，該給同類，還是相關的事？」的版型：Dark Constellation Editorial × Bento，1080×1350。

共用核心 `scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）；這裡只寫每一張怎麼排，圖上每段字都從 spec 讀
（rows 沒用到會報錯），腳本只寫結構文字（翻頁提示、軸刻度）。語意色見 philosophy.md：藍＝看語意、綠／紫＝圖上的兩群。
用法：uv run python standalone/graph-vs-vector-clustering-modularity/render_slides.py out/standalone/graph-vs-vector-clustering-modularity/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (TRACK_W, Slide, esc, frame, glow, heading, note, run, strip, takeaway)  # noqa: E402

EM, CO, AM, BL, VI, SL = "#34D399", "#FB7185", "#FBBF24", "#38BDF8", "#A78BFA", "#94A3B8"
SW = "#8391A7"
NODES = ("點一", "點二", "點三", "點四", "點五", "點六", "點七", "點八", "點九")
# 座標沿用原圖（論文 Figure 4）的相對位置；8 條線
POS = {"點一": (292, 352), "點二": (330, 508), "點三": (112, 470), "點四": (520, 420), "點五": (96, 270),
       "點六": (262, 128), "點七": (440, 46), "點八": (610, 128), "點九": (760, 250)}
EDGES = [("點一", "點二"), ("點一", "點三"), ("點一", "點四"), ("點一", "點五"), ("點一", "點六"),
         ("點六", "點七"), ("點七", "點八"), ("點八", "點九")]
WORKS = {"點二", "點三", "點四", "點五"}   # 第 2 張標亮：主標說的作品、過世日期、年齡
G1 = {"點一", "點二", "點三", "點四", "點五"}


def pill(text: str, fg: str, bg: str, size: int = 25) -> str:
    return f'<span class="pill t" style="color:{fg}; background:{bg}; font-size:{size}px; align-self:flex-start;">{esc(text)}</span>'


def dot(x: float, y: float, r: float, c: str) -> str:
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r + 7}" fill="none" stroke="{c}" stroke-opacity="0.35" stroke-width="3"/>'


def graph(s: Slide, grouped: bool) -> str:
    """九點八線。grouped=False：全灰藍；True：兩群各一色、群內粗光暈、橋是珊瑚虛線。"""
    w, h = 864, 576
    col = (lambda k: EM if k in G1 else VI) if grouped else (lambda k: EM if k in WORKS else SL)
    halo, lines = {EM: "", VI: ""}, ""
    for a, b in EDGES:
        (x1, y1), (x2, y2) = POS[a], POS[b]
        bridge = (a in G1) != (b in G1)
        if grouped and bridge:
            lines += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{CO}" stroke-width="5" stroke-dasharray="9 11"/>'
            continue
        lines += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col(a) if grouped else SL}" stroke-width="5" stroke-opacity="0.75"/>'
        if grouped:
            halo[col(a)] += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col(a)}" stroke-width="96" stroke-linecap="round"/>'
    halos = "".join(f'<g opacity="0.15">{v}</g>' for v in halo.values() if v)
    dots, labels = "", ""
    for k in NODES:
        x, y = POS[k]
        main = k == "點一"
        dots += dot(x, y, 20 if main else 14, col(k))
        name, *sub = s.parts(k)
        light = {EM: "#A7F3D0", VI: "#DDD6FE", SL: "#CBD5E1"}[col(k)]
        sb = f'<div class="t" style="font-size:21px; color:{light}; line-height:1.3;">{esc(sub[0])}</div>' if sub else ""
        lx, ly = x + 32, y - (17 if not sub else 14)
        if k in ("點三", "點五", "點九"):
            lx, ly = x - 70, y + 24
        if main:
            ly = y - 56   # 讓開連到過世日期的那條線
        labels += (f'<div style="position:absolute; left:{lx}px; top:{ly}px; white-space:nowrap;"><div class="t" style="font-size:{29 if main else 25}px; '
                   f'font-weight:700; color:#F8FAFC; line-height:1.3;">{esc(name)}</div>{sb}</div>')
    if grouped:
        labels += f'<span class="t" style="position:absolute; left:304px; top:226px; font-size:23px; font-weight:700; color:#FDA4AF; white-space:nowrap;">{esc(s.r("橋"))}</span>'
    return (f'<div class="card box" style="padding:26px 38px;"><div style="position:relative; width:{w}px; height:{h}px;">'
            f'<svg width="{w}" height="{h}" fill="none" style="position:absolute; left:0; top:0; overflow:visible;">{halos}{lines}{dots}</svg>{labels}</div></div>')


# ================================================================ 投影片


def cover(s: Slide, n, total):
    def person(key):
        name, *sub = s.parts(key)
        sb = f'<div class="t" style="font-size:22px; color:#BAE6FD; margin-top:2px;">{esc(sub[0])}</div>' if sub else ""
        return (f'<div style="display:flex; align-items:center; gap:18px;"><svg width="46" height="46" style="flex-shrink:0;">{dot(23, 23, 13, BL)}</svg>'
                f'<div><div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(name)}</div>{sb}</div></div>')
    left = f"""
<div class="card c-bl box" style="padding:28px 26px; display:flex; flex-direction:column; justify-content:space-between; gap:22px;">
  {pill(s.r('左標題'), '#082F49', BL)}
  <div style="border:3px dashed rgba(56,189,248,0.5); border-radius:24px; padding:44px 20px; display:flex; flex-direction:column; gap:52px;">{person('左一')}{person('左二')}</div>
  <div class="t" style="font-size:26px; font-weight:700; color:#BAE6FD; line-height:1.45;">{esc(s.r('左結果'))}</div>
</div>"""
    c = (200, 160)
    sat = {"右一": (66, 48), "右二": (334, 48), "右三": (66, 272), "右四": (320, 272)}
    lines = "".join(f'<path d="M{c[0]} {c[1]} L{x} {y}" stroke="{EM}" stroke-width="5" stroke-opacity="0.75"/>' for x, y in sat.values())
    dots = dot(*c, 19, EM) + "".join(dot(x, y, 13, EM) for x, y in sat.values())
    lab = "".join(f'<div style="position:absolute; left:{x - 100}px; top:{y + 24}px; width:200px; text-align:center;"><span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(s.r(k))}</span></div>' for k, (x, y) in sat.items())
    right = f"""
<div class="card c-em box" style="padding:28px 26px; display:flex; flex-direction:column; justify-content:space-between; gap:22px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  {pill(s.r('右標題'), '#064E3B', EM)}
  <div style="position:relative; width:400px; height:336px;"><svg width="400" height="336" fill="none" style="position:absolute; left:0; top:0;">{lines}{dots}</svg>{lab}
    <div style="position:absolute; left:0; top:190px; width:400px; text-align:center;"><span class="t" style="font-size:28px; font-weight:700; color:#A7F3D0; white-space:nowrap; background:#0D1C23; padding:2px 12px; border-radius:10px;">{esc(s.r('右中心'))}</span></div></div>
  <div class="t" style="font-size:26px; font-weight:700; color:#A7F3D0; line-height:1.45;">{esc(s.r('右結果'))}</div>
</div>"""
    main = f"""
{heading(s, 'h1')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    return frame(n, total, s.d["label"], "", "右滑看差在哪 →", "#6EE7B7",
                 glow("g-bl", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;"), main)


def plain_graph(s: Slide, n, total):
    main = f"{heading(s)}{graph(s, False)}{strip(s.r('所以呢'), EM, 26)}{note(s)}"
    return frame(n, total, s.d["label"], "", "先照語意分分看 →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def by_meaning(s: Slide, n, total):
    cards = ""
    for key in ("群一", "群二", "群三", "群四"):
        why, *names = s.parts(key)
        items = "".join(f'<div style="display:flex; align-items:center; gap:16px;"><svg width="40" height="40" style="flex-shrink:0;">{dot(20, 20, 11, BL)}</svg><span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(x)}</span></div>' for x in names)
        cards += f'<div class="card c-bl box" style="padding:28px 28px; display:flex; flex-direction:column; gap:22px;">{pill(why, "#082F49", BL)}{items}</div>'
    main = f"""
{heading(s, hl='bl')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px;">{cards}</div>
{strip(s.r('所以呢'), BL, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "換成照關係分 →", SW, glow("g-bl", "top:-220px; left:-240px;"), main)


def by_relation(s: Slide, n, total):
    main = f"{heading(s)}{graph(s, True)}{strip(s.r('所以呢'), EM, 26)}{note(s)}"
    return frame(n, total, s.d["label"], "", "為什麼切在這裡？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def beyond_random(s: Slide, n, total):
    mx = 0.6
    px = lambda v: v / mx * TRACK_W
    guide = f'<div style="position:absolute; left:{px(0.316) - 1.5:.1f}px; top:250px; bottom:54px; border-left:3px dashed rgba(251,113,133,0.7);"></div>'
    rows, spec = "", (("條一", EM, 0.0), ("條二", CO, 0.0), ("條三", EM, 0.316))
    for key, c, start in spec:
        name, v, *sub = s.parts(key)
        sb = f'<span class="t" style="font-size:22px; color:#94A3B8; white-space:nowrap;">{esc(sub[0])}</span>' if sub else ""
        rows += f"""
<div style="display:flex; flex-direction:column; gap:12px;"><div style="display:flex; align-items:baseline; gap:18px;"><span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(name)}</span>{sb}</div>
  <div style="display:flex; align-items:center; gap:16px; padding-left:{px(start):.1f}px;"><div class="bar" data-value="{v}" data-max="{mx}" style="flex-shrink:0; height:54px; width:{px(float(v)):.1f}px; background:{c}; border-radius:9px;"></div><span class="t mono" style="font-size:36px; font-weight:700; color:{c}; white-space:nowrap;">{esc(v)}</span></div></div>"""
    main = f"""
{heading(s, hl='co')}
<div class="card box" style="padding:36px 38px;"><div style="position:relative; display:flex; flex-direction:column; gap:40px;">{guide}{rows}</div></div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "切開真的比較好嗎？ →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


def cut(s: Slide, n, total):
    def blob(cx, c, pts):
        ln = "".join(f'<path d="M{cx} 80 L{cx + dx} {80 + dy}" stroke="{c}" stroke-width="5" stroke-opacity="0.75"/>' for dx, dy in pts)
        ha = "".join(f'<path d="M{cx} 80 L{cx + dx} {80 + dy}" stroke="{c}" stroke-width="60" stroke-linecap="round"/>' for dx, dy in pts)
        return f'<g opacity="0.15">{ha}</g>{ln}{dot(cx, 80, 17, c)}' + "".join(dot(cx + dx, 80 + dy, 10, c) for dx, dy in pts)
    svg = (f'<path d="M250 80 L614 80" stroke="{CO}" stroke-width="5" stroke-dasharray="9 11"/>'
           + blob(250, EM, ((-90, -46), (-90, 46), (-20, -62), (-20, 62)))
           # 右群是一條鏈：Alistair → Bell Labs → Murray Hill → New Jersey
           + f'<g opacity="0.15"><path d="M614 80 L676 34 L744 60 L798 112" stroke="{VI}" stroke-width="60" stroke-linecap="round" stroke-linejoin="round"/></g>'
           + f'<path d="M614 80 L676 34 L744 60 L798 112" stroke="{VI}" stroke-width="5" stroke-opacity="0.75"/>'
           + dot(614, 80, 17, VI) + dot(676, 34, 10, VI) + dot(744, 60, 10, VI) + dot(798, 112, 10, VI))
    top = f"""
<div class="card box" style="padding:26px 38px 24px;"><div style="position:relative; width:864px; height:212px;">
  <svg width="864" height="164" fill="none" style="position:absolute; left:0; top:0; overflow:visible;">{svg}</svg>
  <span class="t" style="position:absolute; left:406px; top:30px; font-size:26px; font-weight:700; color:#FDA4AF; white-space:nowrap;">{esc(s.r('橋'))}</span>
  <span class="t" style="position:absolute; left:120px; top:174px; font-size:26px; font-weight:700; color:#A7F3D0; white-space:nowrap;">{esc(s.r('左群'))}</span>
  <span class="t" style="position:absolute; left:606px; top:174px; font-size:26px; font-weight:700; color:#DDD6FE; white-space:nowrap;">{esc(s.r('右群'))}</span>
</div></div>"""
    rows = ""
    for key, c in (("條一", EM), ("條二", SL)):
        name, v = s.parts(key)
        w = float(v) * TRACK_W
        b = f'<div class="bar" data-value="{v}" data-max="1" style="flex-shrink:0; height:40px; width:{w:.1f}px; background:{c}; border-radius:8px;"></div>' if float(v) else f'<div style="width:4px; height:40px; background:{c};"></div>'
        rows += f"""
<div><div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; margin-bottom:8px;">{esc(name)}</div>
<div style="display:flex; align-items:center; gap:14px;">{b}<span class="t mono" style="font-size:32px; font-weight:700; color:{'#ECFDF5' if float(v) else '#CBD5E1'}; white-space:nowrap;">{esc(v)}</span></div></div>"""
    ticks = "".join(f'<span class="t mono" style="position:absolute; left:{v * TRACK_W - 20:.0f}px; top:8px; width:40px; text-align:center; font-size:20px; color:#94A3B8;">{v:g}</span>' for v in (0.3, 0.7, 1)) + '<span class="t mono" style="position:absolute; left:0; top:8px; font-size:20px; color:#94A3B8;">0</span>'
    chart = f"""
<div class="card box" style="padding:26px 38px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:16px; margin-bottom:18px;"><span class="t" style="font-size:25px; font-weight:700; color:#CBD5E1;">{esc(s.r('圖標題'))}</span></div>
  <div style="position:relative; width:{TRACK_W}px;">
    <div style="position:absolute; left:{0.3 * TRACK_W:.0f}px; width:{0.4 * TRACK_W:.0f}px; top:0; bottom:36px; background:rgba(52,211,153,0.10); border-left:2px dashed rgba(52,211,153,0.5); border-right:2px dashed rgba(52,211,153,0.5);"></div>
    <div style="position:relative; padding-bottom:12px;">
      <div style="padding-left:{0.3 * TRACK_W + 14:.0f}px; padding-top:8px; height:44px;"></div>
      <div style="display:flex; flex-direction:column; gap:16px;">{rows}</div></div>
    <div style="position:relative; height:36px; border-top:2px solid rgba(148,163,184,0.4);">{ticks}</div>
    <span class="t" style="position:absolute; left:{0.3 * TRACK_W + 14:.0f}px; top:8px; font-size:21px; font-weight:700; color:#A7F3D0; white-space:nowrap;">{esc(s.r('帶'))}</span>
  </div>
</div>"""
    main = f"{heading(s, hl='co')}{top}{chart}{strip(s.r('所以呢'), EM, 26)}{note(s)}"
    return frame(n, total, s.d["label"], "eb-co", "那我該用哪一種？ →", SW, glow("g-co", "top:-220px; right:-240px;"), main)


def choose(s: Slide, n, total):
    def col(side, cls, c, dark, light):
        return f"""
<div class="card {cls} box" style="padding:32px 28px; display:flex; flex-direction:column; gap:24px;">
  <div class="t" style="font-size:33px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(s.r(side + '標題'))}</div>
  {pill(s.r(side + '做法'), dark, c, 27)}
  <div class="t" style="font-size:26px; color:#CBD5E1; line-height:1.6; flex:1;">{esc(s.r(side + '例'))}</div>
  <div class="t" style="font-size:29px; font-weight:700; color:{light};">{esc(s.r(side + '得到'))}</div>
</div>"""
    main = f"""
{heading(s)}
<div>
  <div class="card box" style="padding:24px 30px; text-align:center;"><span class="t" style="font-size:31px; font-weight:700; color:#F8FAFC;">{esc(s.r('問題'))}</span></div>
  <svg width="944" height="52" fill="none" style="display:block;"><path d="M472 0 V20 M230 52 V20 H714 V52" stroke="{SL}" stroke-width="4"/></svg>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{col('左', 'c-bl', BL, '#082F49', '#BAE6FD')}{col('右', 'c-em', EM, '#064E3B', '#A7F3D0')}</div>
</div>
{strip(s.r('所以呢'), EM, 27)}"""
    return frame(n, total, s.d["label"], "", "加圖之前先看這個 →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


def filters(s: Slide, n, total):
    cards = []
    for k, key in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        lead, body = s.parts(key)
        cards.append(f"""
<div class="card c-am box" style="padding:28px 30px; display:flex; gap:22px; align-items:flex-start;">
  <span class="t mono" style="font-size:32px; font-weight:700; color:{AM}; flex-shrink:0; line-height:1.3;">{k:02d}</span>
  <div><div class="t" style="font-size:30px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:25px; color:#CBD5E1; line-height:1.6; margin-top:10px;">{esc(body)}</div></div>
</div>""")
    main = f"""
{heading(s, hl='am')}
<div style="display:flex; flex-direction:column; gap:20px;">{''.join(cards)}</div>"""
    return frame(n, total, s.d["label"], "eb-am", "30 秒複習 →", SW, glow("g-am", "top:-220px; left:-240px;"), main)


def end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", None)


BUILDERS = {"graph-vs-vector-clustering-modularity": [cover, plain_graph, by_meaning, by_relation, beyond_random, cut, choose, filters, end]}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__))

"""獨立貼文「答案散在好幾份文件，Agent 不一定要一步步查」的版型：Dark Thread & Net Editorial × Bento，1080×1350。

共用核心 `scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）；這裡只寫每一張怎麼排，圖上每段字都從 spec 讀
（rows 沒用到會報錯），腳本只寫結構文字（翻頁提示、軸刻度）。語意色見 philosophy.md：紫＝線（鏈式）、藍＝網（並列）。
用法：uv run python standalone/multi-document-vs-multi-hop/render_slides.py out/standalone/multi-document-vs-multi-hop/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (Slide, esc, frame, glow, heading, note, paired_bars, run, strip, takeaway)  # noqa: E402

EM, CO, BL, VI, SL = "#34D399", "#FB7185", "#38BDF8", "#A78BFA", "#94A3B8"
SW = "#8391A7"
DARK = {VI: "#2E1065", BL: "#082F49", EM: "#064E3B"}
LIGHT = {VI: "#DDD6FE", BL: "#BAE6FD", EM: "#A7F3D0", CO: "#FDA4AF"}


def pill(text: str, c: str, size: int = 25) -> str:
    return f'<span class="pill t" style="color:{DARK[c]}; background:{c}; font-size:{size}px; align-self:flex-start;">{esc(text)}</span>'


def txt(text: str, size: int, color: str = "#F8FAFC", bold: bool = False, extra: str = "") -> str:
    return f'<div class="t" style="font-size:{size}px; color:{color}; line-height:1.5; {"font-weight:700;" if bold else ""}{extra}">{esc(text)}</div>'


def doc(c: str, w: int = 44, dashed: bool = False) -> str:
    """一份文件：折角的紙，兩條字線。"""
    h = round(w * 1.25)
    d = 'stroke-dasharray="6 6"' if dashed else ""
    lines = "" if dashed else f'<path d="M{w * .25:.0f} {h * .5:.0f} H{w * .75:.0f} M{w * .25:.0f} {h * .7:.0f} H{w * .6:.0f}" stroke="{c}" stroke-width="3" stroke-opacity="0.8"/>'
    return (f'<svg width="{w}" height="{h}" fill="none" style="flex-shrink:0; display:block;"><path d="M3 3 H{w * .66:.0f} L{w - 3} {h * .27:.0f} V{h - 3} H3 Z" '
            f'fill="{c}" fill-opacity="{0 if dashed else 0.16}" stroke="{c}" stroke-width="3" stroke-linejoin="round" {d}/>{lines}</svg>')


def vline(c: str, h: int, arrow: bool = True) -> str:
    a = f'<path d="M5 {h - 13} L14 {h - 3} L23 {h - 13}" stroke="{c}" stroke-width="4"/>' if arrow else ""
    return f'<svg width="28" height="{h}" fill="none" style="display:block; flex-shrink:0;"><path d="M14 0 V{h - 4}" stroke="{c}" stroke-width="4"/>{a}</svg>'


# ================================================================ 投影片


def cover(s: Slide, n, total):
    steps = ""
    for k, key in enumerate(("左一", "左二", "左三")):
        mark = doc(VI) if k != 1 else f'<svg width="44" height="44" style="flex-shrink:0; display:block;"><circle cx="22" cy="22" r="13" fill="{VI}"/></svg>'
        steps += (f'<div style="padding-left:8px;">{vline(VI, 34)}</div>' if k else "") + f'<div style="display:flex; align-items:center; gap:18px;">{mark}{txt(s.r(key), 27, bold=True, extra="white-space:nowrap;")}</div>'
    left = f"""
<div class="card c-vi box" style="padding:30px 26px; display:flex; flex-direction:column; gap:26px;">
  {pill(s.r('左標題'), VI, 28)}
  {txt(s.r('左題'), 27, '#DDD6FE', True, 'min-height:82px;')}
  <div>{steps}</div>
</div>"""
    docs = "".join(doc(BL, 54) for _ in range(8))
    right = f"""
<div class="card c-bl box" style="padding:30px 26px; display:flex; flex-direction:column; gap:26px; justify-content:space-between;">
  {pill(s.r('右標題'), BL, 28)}
  {txt(s.r('右題'), 27, '#BAE6FD', True, 'min-height:82px;')}
  <div style="border:3px dashed rgba(56,189,248,0.6); border-radius:24px; padding:26px 20px; display:grid; grid-template-columns:repeat(4, 54px); justify-content:space-around; gap:22px 0;">{docs}</div>
  {txt(s.r('右結果'), 25, '#F8FAFC', True)}
</div>"""
    main = f"""
{heading(s, 'h1')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    return frame(n, total, s.d["label"], "", "右滑看怎麼分 →", "#6EE7B7",
                 glow("g-vi", "top:-200px; left:-240px;") + glow("g-bl", "bottom:-220px; right:-200px;"), main)


def thread(s: Slide, n, total):
    def clue(key):
        return f'<div style="display:flex; align-items:center; gap:18px; padding-left:44px;">{vline(VI, 66)}<div style="display:flex;">{pill(s.r(key), VI, 24)}</div></div>'

    def card(key, done=False):
        name, quote, got = s.parts(key)
        c = EM if done else VI
        return f"""
<div class="card {'c-em' if done else 'c-vi'} box" style="padding:22px 28px; display:flex; gap:24px; align-items:center;">
  {doc(c, 60)}
  <div>{txt(name, 29, bold=True)}
    <div class="t mono" style="font-size:23px; color:#E2E8F0; line-height:1.5; margin-top:4px;">{esc(quote)}</div>
    {txt(got, 25, LIGHT[c], True, 'margin-top:4px;')}</div>
</div>"""
    q = f'<div class="card box" style="padding:20px 28px;">{txt(s.r("問題"), 30, bold=True)}</div>'
    main = f"""
{heading(s, hl='vi')}
<div>{q}{clue('線索一')}{card('文件一')}{clue('線索二')}{card('文件二', True)}</div>
{strip(s.r('所以呢'), VI, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-vi", "另一種不用這樣 →", SW, glow("g-vi", "top:-220px; left:-240px;"), main)


def net(s: Slide, n, total):
    def item(key):
        return f'<div style="display:flex; align-items:center; gap:18px;">{doc(BL, 52)}{txt(s.r(key), 27, bold=True, extra="white-space:nowrap;")}</div>'
    miss, cause, why = s.parts("漏")
    main = f"""
{heading(s, hl='bl')}
<div class="card box" style="padding:34px 32px; display:flex; gap:26px; align-items:stretch;">
  <div style="flex:1; border:3px dashed rgba(56,189,248,0.65); background:rgba(56,189,248,0.07); border-radius:26px; padding:28px 30px 34px;">
    <div style="display:flex; margin-bottom:28px;">{pill(s.r('網'), BL, 25)}</div>
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:34px 20px;">{item('串一')}{item('串二')}{item('串三')}{item('串四')}{item('串五')}</div>
  </div>
  <div style="width:196px; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; gap:12px; padding-bottom:30px;">
    {doc(CO, 60, True)}{txt(miss, 27, bold=True, extra='white-space:nowrap;')}{txt(cause, 25, '#CBD5E1', extra='white-space:nowrap;')}{txt(why, 25, '#FDA4AF', True, 'white-space:nowrap;')}</div>
</div>
{strip(s.r('所以呢'), BL, 27)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-bl", "這兩種各叫什麼？ →", SW, glow("g-bl", "top:-220px; right:-240px;"), main)


def names(s: Slide, n, total):
    def inner(side, cls, c, icon):
        return f"""
<div class="card {cls} box" style="padding:28px 24px; display:flex; flex-direction:column; gap:18px;">
  <div style="height:76px; display:flex; align-items:center;">{icon}</div>
  {txt(s.r(side + '名'), 28, bold=True)}
  {txt(s.r(side + '問'), 25, '#CBD5E1', extra='flex:1;')}
  {txt(s.r(side + '例'), 25, LIGHT[c], True)}
</div>"""
    ln = f'<svg width="40" height="28" fill="none" style="display:block;"><path d="M0 14 H34 M25 5 L35 14 L25 23" stroke="{VI}" stroke-width="4"/></svg>'
    chain = f'<div style="display:flex; align-items:center; gap:10px;">{doc(VI, 50)}{ln}{doc(VI, 50)}</div>'
    group = f'<div style="display:flex; align-items:center; gap:14px;">{doc(BL, 50)}{doc(BL, 50)}{doc(BL, 50)}</div>'
    main = f"""
{heading(s)}
<div class="card box" style="padding:30px 30px 32px; border:2px solid rgba(148,163,184,0.45);">
  {txt(s.r('外名'), 34, bold=True)}
  {txt(s.r('外問'), 26, '#CBD5E1', extra='margin:4px 0 24px;')}
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:stretch;">{inner('左', 'c-vi', VI, chain)}{inner('右', 'c-bl', BL, group)}</div>
</div>
{strip(s.r('所以呢'), EM, 26)}"""
    return frame(n, total, s.d["label"], "", "一句話就能分 →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def choose(s: Slide, n, total):
    def col(side, cls, c):
        return f"""
<div class="card {cls} box" style="padding:32px 28px; display:flex; flex-direction:column; gap:20px;">
  <div style="display:flex; align-items:center; gap:16px;">{pill(s.r(side + '答'), c, 32)}{txt(s.r(side + '名'), 28, LIGHT[c], True)}</div>
  {txt(s.r(side + '做法'), 35, bold=True)}
  {txt(s.r(side + '說明'), 27, '#CBD5E1', extra='flex:1;')}
  {txt(s.r(side + '例'), 25, LIGHT[c], True, 'border-top:1px solid rgba(148,163,184,0.25); padding-top:18px;')}
</div>"""
    main = f"""
{heading(s)}
<div>
  <div class="card c-em box" style="padding:48px 34px; text-align:center;">{txt(s.r('問題'), 40, bold=True)}</div>
  <svg width="944" height="64" fill="none" style="display:block;"><path d="M472 0 V26" stroke="{SL}" stroke-width="4"/><path d="M472 26 H230 V62" stroke="{VI}" stroke-width="4"/><path d="M472 26 H714 V62" stroke="{BL}" stroke-width="4"/></svg>
  <div style="display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:22px; align-items:stretch;">{col('左', 'c-vi', VI)}{col('右', 'c-bl', BL)}</div>
</div>"""
    return frame(n, total, s.d["label"], "", "還是答錯怎麼辦？ →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


def debug(s: Slide, n, total):
    drift = (f'<svg width="864" height="150" fill="none" style="display:block;"><path d="M26 40 H838" stroke="{VI}" stroke-width="4" stroke-opacity="0.45" stroke-dasharray="4 12"/>'
             + "".join(f'<circle cx="{x}" cy="40" r="10" fill="{VI}" fill-opacity="0.45"/>' for x in (296, 566, 838))
             + f'<path d="M26 40 L296 66 L566 98 L838 136" stroke="{CO}" stroke-width="6"/><circle cx="26" cy="40" r="15" fill="{VI}"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{CO}"/>' for x, y in ((296, 66), (566, 98), (838, 134))) + "</svg>")
    xs = (26, 296, 566, 838)
    marks = "".join(f'<div style="position:absolute; left:{x - 60}px; top:0; width:120px; text-align:{"left" if k == 0 else "right" if k == 3 else "center"}; {"padding-left:44px;" if k == 0 else "padding-right:40px;" if k == 3 else ""}">{txt(p, 24, "#C4B5FD", True, "white-space:nowrap;")}</div>' for k, (x, p) in enumerate(zip(xs, s.parts("上點"))))
    checks = "".join(f'<div style="border:2px solid rgba(56,189,248,0.55); border-radius:16px; padding:14px 22px; display:flex; align-items:center; gap:16px;"><span style="width:26px; height:26px; border:3px solid {BL}; border-radius:7px; flex-shrink:0;"></span>{txt(s.r(k), 26, bold=True)}</div>' for k in ("下查一", "下查二"))
    top = f"""
<div class="card c-vi box" style="padding:28px 38px; display:flex; flex-direction:column; gap:14px;">
  {txt(s.r('上名'), 31, bold=True)}
  <div style="position:relative; padding-top:34px;">{marks}{drift}<div style="position:absolute; left:210px; top:122px;">{txt(s.r('上圖'), 24, '#FDA4AF', True, 'white-space:nowrap;')}</div></div>
  {txt(s.r('上說明'), 25, '#CBD5E1')}
</div>"""
    bottom = f"""
<div class="card c-bl box" style="padding:28px 38px; display:flex; flex-direction:column; gap:18px;">
  {txt(s.r('下名'), 31, bold=True)}
  <div style="display:flex; align-items:center; gap:44px;"><div style="display:flex; flex-direction:column; align-items:center; gap:8px;">{doc(CO, 70, True)}{txt(s.r('下圖'), 24, '#FDA4AF', True, 'white-space:nowrap;')}</div>
  <div style="flex:1; display:flex; flex-direction:column; gap:14px;">{checks}</div></div>
  {txt(s.r('下說明'), 25, '#CBD5E1')}
</div>"""
    main = f"{heading(s, hl='co')}{top}{bottom}"
    return frame(n, total, s.d["label"], "eb-co", "分數也會騙人 →", SW, glow("g-co", "top:-220px; right:-240px;"), main)


def scores(s: Slide, n, total):
    groups = []
    for key in ("系統一", "系統二"):
        name, a, b = s.parts(key)
        groups.append((name, [(f"{a} 題", float(a), VI), (f"{b} 題", float(b), BL)]))
    main = f"""
{heading(s, hl='co')}
{paired_bars(groups, [(s.r('圖例一'), VI), (s.r('圖例二'), BL)], 10, [0, 5, 10], "", 30)}
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "有沒有兩種都能用的？ →", SW, glow("g-co", "top:-220px; left:-240px;"), main)


def shared(s: Slide, n, total):
    def ent(text, c):
        return f'<div style="border:3px solid {c}; background:rgba(9,13,22,0.7); border-radius:18px; padding:18px 20px;">{txt(text, 26, bold=True, extra="white-space:nowrap;")}</div>'

    def side(text, c):
        return f'<div style="display:flex; flex-direction:column; align-items:center; gap:10px;">{doc(c, 54)}{txt(text, 23, "#E2E8F0", True, "white-space:nowrap;")}</div>'
    hl = f'<div style="flex:1; height:5px; background:{VI}; margin:0 10px;"></div>'
    top = f"""
<div class="card c-vi box" style="padding:28px 34px; display:flex; flex-direction:column; gap:24px;">
  {txt(s.r('上名'), 31, bold=True)}
  <div style="display:flex; align-items:center;">{side(s.r('上左'), VI)}{hl}{ent(s.r('上中'), VI)}{hl}{side(s.r('上右'), VI)}</div>
</div>"""
    ys = (32, 104, 176)
    fan = f'<svg width="250" height="208" fill="none" style="display:block; flex-shrink:0;">' + "".join(f'<path d="M4 104 C 120 104, 120 {y}, 246 {y}" stroke="{BL}" stroke-width="5"/>' for y in ys) + "</svg>"
    docs = "".join(f'<div style="display:flex; align-items:center; gap:16px; height:60px;">{doc(BL, 46)}</div>' for _ in ys)
    bottom = f"""
<div class="card c-bl box" style="padding:28px 34px; display:flex; flex-direction:column; gap:20px;">
  {txt(s.r('下名'), 31, bold=True)}
  <div style="display:flex; align-items:center; gap:12px; justify-content:center;">{ent(s.r('下中'), BL)}{fan}<div style="display:flex; flex-direction:column; gap:12px;">{docs}</div>{txt(s.r('下右'), 26, '#BAE6FD', True, 'white-space:nowrap; margin-left:14px;')}</div>
</div>"""
    main = f"{heading(s)}{top}{bottom}{strip(s.r('所以呢'), EM, 26)}{note(s)}"
    return frame(n, total, s.d["label"], "", "30 秒複習 →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", None)


BUILDERS = {"multi-document-vs-multi-hop": [cover, thread, net, names, choose, debug, scores, shared, end]}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__))

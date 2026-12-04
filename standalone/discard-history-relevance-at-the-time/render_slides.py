"""獨立貼文「Context 一爆，你的 Agent 先丟掉什麼？」的版型：Dark Memory Editorial × Bento，1080×1350。

跨卡綜述（主卡 discard-history-relevance-at-the-time，cite_concepts 借 6 張卡）。共用核心 `scripts/bento.py`
（spec 驅動、file:// 字型、內建程式 B）；這裡只寫每一張怎麼排，圖上每段字都從 spec 讀（rows 沒用到會報錯），
腳本只寫結構文字（翻頁提示、軸刻度）。語意色見 philosophy.md：綠＝留著／原文還在；藍＝存到檔案、外面；
琥珀＝壓成摘要、當下的判斷、冷靜濾鏡；珊瑚＝刪掉、遺失、變貴；紫＝原地改。
用法：uv run python standalone/discard-history-relevance-at-the-time/render_slides.py out/standalone/discard-history-relevance-at-the-time/_build/spec.json
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, TRACK_W, Slide, esc, frame, glow, heading, marked, note, run, strip,  # noqa: E402
                   takeaway)

CSS = """
.tile { background: rgba(19,26,38,0.92); border: 1px solid rgba(148,163,184,0.16); border-radius: 20px; padding: 18px 22px; }
.chip-w { display:inline-block; font-size: 22px; font-weight: 700; padding: 6px 14px; border-radius: 10px; white-space: nowrap; }
.blk { display:inline-block; height: 26px; border-radius: 6px; }
.stair { height: 18px; border-radius: 4px; margin-bottom: 5px; }
.numdot { display:inline-flex; align-items:center; justify-content:center; width: 40px; height: 40px; border-radius: 50%;
  font-family: 'SF Mono','Menlo',monospace; font-size: 21px; font-weight: 700; flex-shrink: 0; }
"""

SW = "#8391A7"


def chip(text: str, tone: str, size: int = 22) -> str:
    _, main_c, _, dark_c = COLORS[tone]
    return f'<span class="chip-w t" style="color:{dark_c}; background:{main_c}; font-size:{size}px;">{esc(text)}</span>'


def sup(s: str) -> str:
    return re.sub(r"10\^(\d+)", r"10<sup>\1</sup>", esc(s))


def bar_rows(items: list[tuple[str, str, float, str]], axis_max: float, ticks: list[float], fmt=lambda v: f"{v:g}") -> str:
    """單一橫條：items = [(名稱, 數字標籤, 數值, 色)]；軸從 0 起，長度與數值成正比（程式 B 依 data-value 驗）。"""
    rows = []
    for name, label, val, color in items:
        w = val / axis_max * TRACK_W
        rows.append(f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <div class="t" style="font-size:24px; font-weight:700; color:#E2E8F0;">{esc(name)}</div>
  <div class="bar-track" style="position:relative; width:{TRACK_W}px; height:44px;">
    <div class="bar" data-value="{val}" data-max="{axis_max}" style="position:absolute; left:0; top:6px; height:32px; width:{w:.1f}px; background:{color}; border-radius:7px;"></div>
    <span class="t mono" style="position:absolute; left:{w + 14:.1f}px; top:3px; font-size:27px; font-weight:700; color:{color}; white-space:nowrap;">{esc(label)}</span>
  </div>
</div>""")
    tk = "".join(f'<div style="position:absolute; left:{v / axis_max * TRACK_W:.1f}px; top:0; transform:translateX(-50%);"><span class="t mono" style="font-size:20px; color:#94A3B8; white-space:nowrap;">{fmt(v)}</span></div>' for v in ticks)
    axis = f'<div style="position:relative; width:{TRACK_W}px; height:30px; border-top:1px solid rgba(148,163,184,0.3); padding-top:4px; margin-left:0;">{tk}</div>'
    return "".join(rows) + axis


# ================================================================ 投影片


def cover(s: Slide, n, total):
    tape = "".join(f'<span class="blk" style="width:{w}px; background:rgba(148,163,184,0.42);"></span>' for w in (44, 30, 52, 36, 46, 28, 40))
    lost = "".join(f'<span class="blk" style="width:{w}px; border:2px dashed #FB7185; transform:translateY({dy}px) rotate({r}deg);"></span>' for w, dy, r in ((40, 6, -8), (30, 14, 6), (46, 4, 10)))
    left = f"""
<div class="card c-co box" style="padding:24px 24px; display:flex; flex-direction:column; gap:16px; justify-content:space-between;">
  <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左卡標題'))}</span>
  <div style="display:flex; gap:6px; flex-wrap:wrap;">{tape}</div>
  <svg width="30" height="34" viewBox="0 0 30 34" style="display:block; margin:0 auto;"><path d="M15 2 V24" stroke="#FBBF24" stroke-width="4" stroke-linecap="round"/><path d="M6 18 L15 29 L24 18" stroke="#FBBF24" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="box" style="display:flex; align-items:center; gap:14px;">
    <span class="chip-w t" style="background:#FBBF24; color:#451A03; font-size:25px;">{esc(s.r('左卡內容'))}</span>
    <div style="display:flex; gap:6px;">{lost}</div>
  </div>
  <div class="t" style="font-size:24px; font-weight:700; color:#FECDD3; line-height:1.45;"><span class="ng">✗ </span>{esc(s.r('左卡結果'))}</div>
</div>"""
    tones = ["em", "bl", "am", "co", "vi"]
    acts = s.parts("右卡動作")
    chips = "".join(f'<div style="display:flex; align-items:center; gap:12px;"><span class="blk" style="width:34px; background:{COLORS[t][1]};"></span>{chip(a, t, 23)}</div>' for a, t in zip(acts, tones))
    right = f"""
<div class="card c-em box" style="padding:24px 24px; display:flex; flex-direction:column; gap:14px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  <span class="pill t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右卡標題'))}</span>
  <div style="display:flex; flex-direction:column; gap:10px;">{chips}</div>
  <div class="t" style="font-size:24px; font-weight:700; color:#A7F3D0; line-height:1.45;"><span class="ok">✓ </span>{esc(s.r('右卡結果'))}</div>
</div>"""
    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], 'co')}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    glows = glow("g-co", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;")
    return frame(n, total, s.d["label"], "eb-am", "右滑看 5 種怎麼選 →", "#FCD34D", glows, main)


def decision(s: Slide, n, total):
    tones = ["em", "bl", "am", "co", "vi"]
    rows = []
    for k, key in enumerate(("動作一", "動作二", "動作三", "動作四", "動作五")):
        cond, act, why = s.parts(key)
        tone = tones[k]
        _, main_c, light_c, _ = COLORS[tone]
        act_main, _, act_rest = act.partition("，")
        rest = f'<div class="t" style="font-size:20px; color:{light_c}; line-height:1.4; margin-top:6px;">{esc(act_rest)}</div>' if act_rest else ""
        rows.append(f"""
<div class="card box" style="padding:15px 22px; display:grid; grid-template-columns: 330px 1fr; gap:20px; align-items:center; border-left:6px solid {main_c};">
  <div class="t" style="font-size:23px; color:#E2E8F0; line-height:1.45; font-weight:700;">{esc(cond)}</div>
  <div>
    <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">{chip(act_main, tone)}<span class="t" style="font-size:20px; color:#94A3B8;">{esc(why)}</span></div>
    {rest}
  </div>
</div>""")
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:11px;">{''.join(rows)}</div>
{strip(s.r('結論'), '#FBBF24', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "全部留著呢？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def cost(s: Slide, n, total):
    name1, v1 = s.parts("橫條一")
    name2, v2 = s.parts("橫條二")
    bars = bar_rows([(name1, v1, float(v1.replace(",", "")), "#FB7185"), (name2, v2, float(v2.replace(",", "")), "#34D399")],
                    1_000_000, [0, 500_000, 1_000_000], lambda v: f"{v:,.0f}")
    main = f"""
{heading(s, hl='co', sub_style='font-size:25px;')}
<div class="box" style="border:1px solid rgba(56,189,248,0.4); border-radius:14px; padding:14px 20px;"><span class="t" style="font-size:23px; color:#BAE6FD;">{esc(s.r('例子'))}</span></div>
<div class="card box" style="padding:22px 30px 16px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:16px;">
    <span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('圖例'))}</span>
    <span class="num-badge t" style="color:#4C0519; background:#FB7185;">{esc(s.r('倍數'))}</span>
  </div>
  {bars}
</div>
{strip(s.r('所以呢'), '#34D399', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "那全部丟掉呢？ →", SW, glow("g-co", "top:-240px; left:-260px;"), main)


def stairs(s: Slide, n, total):
    unit = 27
    left = "".join(f'<div class="stair" style="width:{unit * k}px; background:rgba(251,113,133,{0.35 + 0.06 * k:.2f});"></div>' for k in range(1, 11))
    right = "".join(f'<div class="stair" style="width:{unit}px; background:#34D399;"></div>' for _ in range(10))
    col = lambda title, body, total_, c, cls: f"""
<div class="card {cls} box" style="padding:20px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:23px; font-weight:700; color:#F8FAFC;">{esc(title)}</span>
  <div>{body}</div>
  <span class="t mono" style="font-size:27px; font-weight:700; color:{c};">{esc(total_)}</span>
</div>"""
    groups = []
    for key, color in (("實測一", "#FB7185"), ("實測二", "#34D399")):
        name, mult, theory = s.parts(key)
        val = float(re.search(r"[\d.]+", mult).group())
        groups.append((name, f"{mult}，{theory}", val, color))
    bars = bar_rows(groups, 8, [0, 2, 4, 6, 8], lambda v: f"×{v:g}")
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">
  {col(s.r('左標題'), left, s.r('左總和'), '#FB7185', 'c-co')}
  {col(s.r('右標題'), right, s.r('右總和'), '#34D399', 'c-em')}
</div>
<div class="card box" style="padding:18px 28px 12px; display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:22px; color:#CBD5E1;">{esc(s.r('實測標題'))}</span>
  {bars}
</div>
{strip(s.r('所以呢'), '#34D399', 23)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "摘要就安全嗎？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def handoff(s: Slide, n, total):
    def steps(keys, marks, cols):
        out = []
        for key, mk, c in zip(keys, marks, cols):
            out.append(f'<div style="display:flex; gap:10px; align-items:flex-start;"><span class="t" style="font-size:24px; font-weight:700; color:{c}; flex-shrink:0;">{mk}</span>'
                       f'<span class="t" style="font-size:23px; color:#E2E8F0; line-height:1.45;">{esc(s.r(key))}</span></div>')
        return "".join(out)
    left = f"""
<div class="card c-co box" style="padding:20px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="pill t" style="color:#FDA4AF; background:rgba(244,63,94,0.16); align-self:flex-start;">{esc(s.r('左標題'))}</span>
  {steps(('左一', '左二', '左三'), ('1', '✓', '✗'), ('#94A3B8', '#34D399', '#FB7185'))}
</div>"""
    right = f"""
<div class="card c-em box" style="padding:20px 22px; display:flex; flex-direction:column; gap:12px;">
  <span class="pill t" style="color:#064E3B; background:#34D399; align-self:flex-start;">{esc(s.r('右標題'))}</span>
  {steps(('右一', '右二', '右三'), ('1', '✓', '✓'), ('#94A3B8', '#34D399', '#34D399'))}
</div>"""
    main = f"""
{heading(s, hl='co', sub_style='font-size:24px;')}
<div class="t" style="font-size:22px; color:#94A3B8; margin-top:-8px;">{esc(s.r('定義'))}</div>
<div class="box" style="background:rgba(30,41,59,0.85); border-radius:18px 18px 18px 4px; padding:14px 22px; align-self:flex-start;"><span class="t" style="font-size:24px; color:#F8FAFC; font-weight:700;">{esc(s.r('問題'))}</span></div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{left}{right}</div>
{strip(s.r('所以呢'), '#FBBF24', 24)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "什麼時候能丟？ →", SW, glow("g-co", "top:-220px; left:-240px;"), main)


def gamble(s: Slide, n, total):
    fails = []
    for k, key in enumerate(("失效一", "失效二", "失效三"), 1):
        hot = key == "失效二"
        tag = f'<span class="pill t" style="color:#451A03; background:#FBBF24; margin-top:6px; display:inline-block;">{esc(s.r("失效二註"))}</span>' if hot else ""
        fails.append(f"""
<div style="display:flex; gap:14px; align-items:flex-start; {'background:rgba(245,158,11,0.10); border:1.5px solid rgba(251,191,36,0.5); border-radius:14px; padding:10px 14px;' if hot else 'padding:0 14px;'}">
  <span class="numdot t" style="background:{'#FBBF24' if hot else '#1E293B'}; color:{'#451A03' if hot else '#CBD5E1'};">{k}</span>
  <div><div class="t" style="font-size:22px; color:{'#FDE68A' if hot else '#CBD5E1'}; line-height:1.45; {'font-weight:700;' if hot else ''}">{esc(s.r(key))}</div>{tag}</div>
</div>""")
    rules = []
    for key, tone in (("右規則一", "em"), ("右規則二", "bl")):
        cond, act = s.parts(key)
        rules.append(f'<div style="display:grid; grid-template-columns: 1fr auto; gap:14px; align-items:center;"><span class="t" style="font-size:22px; color:#E2E8F0; line-height:1.4;">{esc(cond)}</span>{chip(act, tone, 21)}</div>')
    main = f"""
{heading(s, hl='am', sub_style='font-size:24px;')}
<div class="card box" style="padding:18px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(s.r('左標題'))}</span>
  {''.join(fails)}
</div>
<div class="card box" style="padding:18px 22px; display:flex; flex-direction:column; gap:10px;">
  <span class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(s.r('右標題'))}</span>
  <div class="t" style="font-size:22px; color:#FDA4AF; line-height:1.45;">✗ {esc(s.r('右例子'))}</div>
  {''.join(rules)}
</div>
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", "要改，改哪裡？ →", SW, glow("g-am", "top:-220px; right:-240px;"), main)


def position(s: Slide, n, total):
    items = []
    for key, color in (("橫條一", "#34D399"), ("橫條二", "#FBBF24"), ("橫條三", "#FB7185")):
        name, v = s.parts(key)
        items.append((name, v, float(v), color))
    bars = bar_rows(items, 12, [0, 4, 8, 12])
    main = f"""
{heading(s, hl='em', sub_style='font-size:25px;')}
<div class="card box" style="padding:20px 30px 14px; display:flex; flex-direction:column; gap:10px;">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:14px;">
    <span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('圖標題'))}</span>
  </div>
  {bars}
  <div style="display:flex; justify-content:space-between; align-items:center; gap:14px;">
    <span class="t mono" style="font-size:21px; color:#94A3B8;">{sup(s.r('單位'))}</span>
    <span class="num-badge t" style="color:#4C0519; background:#FB7185;">{esc(s.r('倍數'))}</span>
  </div>
</div>
{strip(s.r('規則'), '#34D399', 24)}
<div class="box" style="border:1px solid rgba(251,191,36,0.45); border-radius:14px; padding:12px 20px;"><span class="t" style="font-size:21px; color:#FDE68A;">{esc(s.r('但書'))}</span></div>
{note(s)}"""
    return frame(n, total, s.d["label"], "", "數字能全信嗎？ →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


def filters(s: Slide, n, total):
    cards = []
    for k, key in enumerate(("濾鏡一", "濾鏡二", "濾鏡三"), 1):
        lead, body = s.parts(key)
        cards.append(f"""
<div class="card c-am box" style="padding:20px 26px; display:flex; gap:20px; align-items:flex-start;">
  <span class="t mono" style="font-size:30px; font-weight:700; color:#FBBF24; flex-shrink:0; line-height:1.3;">{k:02d}</span>
  <div><div class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.55; margin-top:8px;">{esc(body)}</div></div>
</div>""")
    main = f"""
{heading(s, hl='am', sub_style='font-size:25px;')}
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(cards)}</div>"""
    return frame(n, total, s.d["label"], "eb-am", "30 秒複習 →", SW, glow("g-am", "top:-220px; right:-240px;"), main)


def end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", None, hl="am")


BUILDERS = {"discard-history-relevance-at-the-time": [cover, decision, cost, stairs, handoff, gamble, position, filters, end]}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

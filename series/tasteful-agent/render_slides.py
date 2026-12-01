"""系列「AI 的決策品味」（tasteful-agent）的版型：Dark Exam Editorial × Bento，1080×1350。

共用核心在 `.agents/skills/make-social-post/scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）。
這裡只寫每一則每一張怎麼排；圖上每段字都從 spec 讀（rows 沒用到會報錯）。
用法：uv run python series/tasteful-agent/render_slides.py out/tasteful-agent/<觀念>/_build/spec.json
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (COLORS, Slide, badge_card, esc, frame, glow, heading, marked, note, paired_bars, recap,  # noqa: E402
                   run, strip, takeaway)

# ================================================================ 第 1 則：pairwise-eval-swap-order-twice（沿用 PR #5 的版型）

def mark_cell(s: str) -> str:
    """'A ✓' → 晶片＋勾；'✗' → 紅叉。"""
    s = s.strip()
    m = re.fullmatch(r"([AB])\s*([✓✗])?", s)
    if m:
        letter, mk = m.group(1), m.group(2)
        mk_html = f'<span class="t {"ok" if mk == "✓" else "ng"}" style="font-size:30px; margin-left:10px;">{mk}</span>' if mk else ""
        return f'<span class="chip chip-sm"><span class="t">{letter}</span></span>{mk_html}'
    if s in ("✓", "✗"):
        return f'<span class="t {"ok" if s == "✓" else "ng"}" style="font-size:32px;">{s}</span>'
    return f'<span class="t">{esc(s)}</span>'


# ---------------------------------------------------------------- 七張投影片


def pw_slide1(s: Slide, n, total):
    def sheet_rows(prefix):
        rows = []
        for k in ("第一題", "第二題", "第三題", "第四題"):
            cells = s.parts(prefix + k)
            rows.append("".join(f'<div style="display:flex; align-items:center; justify-content:center; height:52px;">{mark_cell(c)}</div>' for c in cells))
        return "".join(rows)

    def head(prefix):
        return "".join(f'<div class="t" style="font-size:20px; color:#94A3B8; text-align:center; font-weight:700;">{esc(h)}</div>' for h in s.parts(prefix + "欄位"))

    def card(prefix, cls, col, tagstyle, score_col, glow=""):
        return f"""
<div class="card {cls} box" style="padding:24px 22px 22px; display:flex; flex-direction:column; gap:12px; {glow}">
  <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
    <span class="t" style="font-size:29px; font-weight:700; color:{col};">{esc(s.r(prefix + '標題'))}</span>
  </div>
  <div><span class="pill t" style="{tagstyle}">{esc(s.r(prefix + '標籤'))}</span></div>
  <div style="display:grid; grid-template-columns: 1fr 1fr 0.8fr; row-gap:2px; background:rgba(6,9,17,0.6); border:1px solid rgba(148,163,184,0.14); border-radius:16px; padding:12px 8px 8px;">
    {head(prefix)}{sheet_rows(prefix)}
  </div>
  <div style="display:flex; align-items:baseline; gap:14px; margin-top:4px;">
    <span class="t mono" style="font-size:64px; font-weight:700; color:{score_col}; line-height:1;">{esc(s.r(prefix + '分數'))}</span>
  </div>
  <div class="t" style="font-size:22px; color:#CBD5E1; line-height:1.45;">{esc(s.r(prefix + '結語'))}</div>
</div>"""

    main = f"""
<div>
  <div class="h1 t">{marked(s.d['title'], "co")}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px;">
  {card('左卡', 'c-co', '#FDA4AF', 'color:#FDA4AF; background:rgba(244,63,94,0.16);', '#FDA4AF')}
  {card('右卡', 'c-em', '#6EE7B7', 'color:#064E3B; background:#34D399;', '#34D399', 'box-shadow:0 0 50px rgba(16,185,129,0.12);')}
</div>
<div class="note t" style="font-size:21px;">{esc(s.r('示意註'))}</div>"""
    glows = '<div class="glow g-em" style="top:-180px; right:-160px;"></div><div class="glow g-co" style="bottom:-220px; left:-200px;"></div>'
    return frame(n, total, s.series["name"], "", "右滑看怎麼考 →", "#34D399", glows, main)


def pw_slide2(s: Slide, n, total):
    def paper(title_key, opt_key, cls, col):
        opts = []
        for o in s.parts(opt_key):
            letter, text = o.split(" ", 1)
            star = "★" in text
            text = text.replace("★", "").strip()
            opts.append(f"""
<div style="display:flex; align-items:center; gap:16px; padding:20px 18px; border-radius:16px; background:{'rgba(16,185,129,0.14)' if star else 'rgba(6,9,17,0.55)'}; border:1px solid {'rgba(52,211,153,0.45)' if star else 'rgba(148,163,184,0.18)'};">
  <span class="chip"><span class="t">{letter}</span></span>
  <span class="t" style="font-size:29px; font-weight:700; color:#F8FAFC;">{esc(text)}</span>
  {'<span class="t" style="font-size:26px; color:#FBBF24; margin-left:auto;">★</span>' if star else ''}
</div>""")
        return f"""
<div class="card {cls} box" style="padding:26px 22px; display:flex; flex-direction:column; gap:16px;">
  <div class="t" style="font-size:27px; font-weight:700; color:{col};">{esc(s.r(title_key))}</div>
  {''.join(opts)}
</div>"""

    outcomes = []
    styles = [("c-em", "#6EE7B7", "ok"), ("c-co", "#FDA4AF", "ng"), ("", "#CBD5E1", "ng")]
    for key, (cls, col, mk) in zip(("結果一", "結果二", "結果三"), styles):
        what, verdict = s.parts(key)
        outcomes.append(f"""
<div class="card {cls} box" style="padding:24px 30px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
  <span class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(what)}</span>
  <span class="t {mk}" style="font-size:28px; white-space:nowrap;">{esc(verdict)}</span>
</div>""")

    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:grid; grid-template-columns: 1fr 176px 1fr; align-items:center; gap:14px;">
  {paper('第一次標題', '第一次選項', '', '#CBD5E1')}
  <div class="box" style="display:flex; flex-direction:column; align-items:center; gap:8px;">
    <svg width="110" height="70" viewBox="0 0 110 70"><path d="M10 22 H92" stroke="#34D399" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M80 10 L96 22 L80 34" stroke="#34D399" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 50 H18" stroke="#FBBF24" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M30 38 L14 50 L30 62" stroke="#FBBF24" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <span class="t" style="font-size:22px; font-weight:700; color:#E2E8F0; text-align:center; line-height:1.35;">{esc(s.r('對調箭頭'))}</span>
  </div>
  {paper('第二次標題', '第二次選項', 'c-em', '#6EE7B7')}
</div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(outcomes)}</div>
{note(s)}"""
    glows = '<div class="glow g-em" style="top:160px; right:-260px;"></div>'
    return frame(n, total, f"01 · {s.d['label']}", "", "亂猜能拿幾分？ →", "#8391A7", glows, main, s.series['name'])


def pw_slide3(s: Slide, n, total):
    def pct(v: str) -> float:
        return float(v.rstrip("%"))

    groups = []
    for key in ("橫條一", "橫條二"):
        name, once, twice = s.parts(key)
        bars = ""
        for val, color, txtcol in ((once, "rgba(251,113,133,0.75)", "#FDA4AF"), (twice, "#34D399", "#34D399")):
            w = pct(val)  # 軸 0–100%，長度與數值成正比
            bars += f"""
<div class="bar-track" style="position:relative; width:680px; height:48px;">
  <div class="bar" data-value="{w}" style="position:absolute; left:0; top:7px; height:34px; width:{w / 100 * 680:.1f}px; background:{color}; border-radius:7px; min-width:{0 if w else 4}px;"></div>
  <span class="t mono" style="position:absolute; left:{w / 100 * 680 + 16:.1f}px; top:4px; font-size:28px; font-weight:700; color:{txtcol}; white-space:nowrap;">{esc(val)}</span>
</div>"""
        groups.append(f"""
<div style="display:flex; flex-direction:column; gap:6px;">
  <div class="t" style="font-size:27px; font-weight:700; color:#F8FAFC;">{esc(name)}</div>
  {bars}
</div>""")

    ticks = "".join(
        f'<div style="position:absolute; left:{v / 100 * 680:.1f}px; top:0; transform:translateX(-50%);"><span class="t mono" style="font-size:20px; color:#94A3B8;">{v}%</span></div>'
        for v in (0, 25, 50, 75, 100))
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card box" style="padding:24px 30px 20px; display:flex; gap:26px;">
  <div style="flex:1; display:flex; flex-direction:column; gap:16px;">
    <div style="display:flex; gap:26px; font-size:20px; color:#CBD5E1;">
      <span class="t"><span style="display:inline-block;width:14px;height:14px;background:rgba(251,113,133,0.8);border-radius:3px;margin-right:8px;"></span>{esc(s.r('圖例紅'))}</span>
      <span class="t"><span style="display:inline-block;width:14px;height:14px;background:#34D399;border-radius:3px;margin-right:8px;"></span>{esc(s.r('圖例綠'))}</span>
    </div>
    {''.join(groups)}
    <div style="position:relative; width:680px; height:26px; border-top:1px solid rgba(148,163,184,0.3); margin-top:4px; padding-top:4px;">{ticks}</div>
  </div>
</div>
<div style="display:grid; grid-template-columns: 330px 1fr; gap:20px; align-items:stretch;">
  <div class="card c-em box" style="display:flex; align-items:center; justify-content:center; padding:20px;">
    <span class="t mono" style="font-size:34px; font-weight:700; color:#34D399; white-space:nowrap;">{esc(s.r('算式'))}</span>
  </div>
  <div class="strip t" style="font-size:25px; display:flex; align-items:center;">{esc(s.r('所以呢'))}</div>
</div>
{note(s)}"""
    glows = '<div class="glow g-em" style="bottom:80px; right:-240px;"></div><div class="glow g-co" style="top:-240px; left:-260px;"></div>'
    return frame(n, total, f"02 · {s.d['label']}", "", "真實模型呢？ →", "#8391A7", glows, main, s.series['name'])


def pw_slide4(s: Slide, n, total):
    def cell(key, cls, col, sub_col):
        num, verdict = s.parts(key)
        n_, unit = num.split(" ", 1)
        return f"""
<div class="card {cls} box" style="padding:18px 16px; display:flex; flex-direction:column; justify-content:center; align-items:center; gap:6px; height:150px; border-radius:18px;">
  <span style="line-height:1.05;"><span class="t mono" style="font-size:50px; font-weight:700; color:{col};">{esc(n_)}</span><span class="t" style="font-size:26px; font-weight:700; color:{col}; margin-left:8px;">{esc(unit)}</span></span>
  <span class="t" style="font-size:21px; font-weight:700; color:{sub_col}; text-align:center;">{esc(verdict)}</span>
</div>"""

    grid = f"""
<div style="display:grid; grid-template-columns: 112px 1fr 1fr; grid-template-rows: 34px 150px 150px; gap:10px;">
  <div></div>
  <div class="t" style="font-size:21px; font-weight:700; color:#6EE7B7; text-align:center;">{esc(s.r('欄軸'))} 對</div>
  <div class="t" style="font-size:21px; font-weight:700; color:#FDA4AF; text-align:center;">{esc(s.r('欄軸'))} 錯</div>
  <div class="t" style="font-size:21px; font-weight:700; color:#6EE7B7; display:flex; align-items:center; justify-content:center;">{esc(s.r('列軸'))} 對</div>
  {cell('兩次都對', 'c-em', '#34D399', '#A7F3D0')}
  {cell('只有第一次對', 'c-co', '#FDA4AF', '#FECDD3')}
  <div class="t" style="font-size:21px; font-weight:700; color:#FDA4AF; display:flex; align-items:center; justify-content:center;">{esc(s.r('列軸'))} 錯</div>
  {cell('只有第二次對', 'c-co', '#FDA4AF', '#FECDD3')}
  {cell('兩次都錯', '', '#CBD5E1', '#94A3B8')}
</div>"""
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div class="card box" style="padding:20px 24px; display:grid; grid-template-columns: 1fr 230px; gap:20px; align-items:center;">
  <div style="display:flex; flex-direction:column; gap:10px;">
    <div class="t" style="font-size:22px; color:#CBD5E1; font-weight:700;">{esc(s.r('格子標題'))}</div>
    {grid}
  </div>
  <div class="card c-em box" style="padding:22px 18px; text-align:center; display:flex; flex-direction:column; gap:10px;">
    <span class="t" style="font-size:23px; font-weight:700; color:#A7F3D0;">嚴格準確率</span>
    <span class="t mono" style="font-size:24px; color:#E2E8F0; white-space:nowrap;">{esc(s.r('嚴格準確率').split('=')[0].strip())}</span>
    <span class="t mono" style="font-size:52px; font-weight:700; color:#34D399; line-height:1.1; white-space:nowrap;">{esc(s.r('嚴格準確率').split('=')[1].strip())}</span>
    <span class="t" style="font-size:21px; color:#FDE68A; border-top:1px solid rgba(148,163,184,0.25); padding-top:10px;">{esc(s.r('基準線對照'))}</span>
  </div>
</div>
<div class="strip t" style="border-left-color:#FB7185;">{esc(s.r('所以呢'))}</div>"""
    glows = '<div class="glow g-co" style="top:-160px; left:-200px;"></div><div class="glow g-em" style="bottom:-200px; right:-200px;"></div>'
    return frame(n, total, f"03 · {s.d['label']}", "eb-co", "代價是什麼？ →", "#8391A7", glows, main, s.series['name'])


def pw_slide5(s: Slide, n, total):
    cards = []
    spec = [("代價一", "c-am", "#090D16", "#FBBF24", "01"), ("代價二", "", "#FBBF24", "rgba(251,191,36,0.16)", "02"), ("補救", "c-bl", "#082F49", "#38BDF8", "+")]
    for key, cls, fg, bg, no in spec:
        cards.append(f"""
<div class="card {cls} box" style="padding:32px 34px; display:grid; grid-template-columns: 1fr 120px; gap:24px; align-items:center;">
  <div>
    <div style="display:flex; align-items:center; gap:16px; margin-bottom:12px;">
      <span class="num-badge t" style="color:{fg}; background:{bg};">{no}</span>
      <span class="t" style="font-size:32px; font-weight:700; color:#F8FAFC;">{esc(s.r(key + '標題'))}</span>
    </div>
    <div class="t" style="font-size:25px; color:#CBD5E1; line-height:1.6;">{esc(s.r(key + '內文'))}</div>
  </div>
  <div class="deco">{ICONS[no]}</div>
</div>""")
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:24px;">{''.join(cards[:2])}</div>
<div style="display:flex; flex-direction:column; gap:10px;">{cards[2]}</div>"""
    glows = '<div class="glow g-am" style="top:60px; right:-240px;"></div><div class="glow g-bl" style="bottom:-240px; left:-220px;"></div>'
    return frame(n, total, f"04 · {s.d['label']}", "eb-am", "存一張檢查表 →", "#FBBF24", glows, main, s.series['name'])


def pw_slide6(s: Slide, n, total):
    steps = []
    for i, key in enumerate(("步驟一", "步驟二", "步驟三"), 1):
        steps.append(f"""
<div class="card c-em box" style="padding:30px 30px; display:flex; align-items:center; gap:24px;">
  <span class="t mono" style="font-size:40px; font-weight:700; color:#064E3B; background:#34D399; width:62px; height:62px; border-radius:16px; display:flex; align-items:center; justify-content:center; flex-shrink:0;">{i}</span>
  <span class="t" style="font-size:29px; font-weight:700; color:#F8FAFC; line-height:1.45;">{esc(s.r(key))}</span>
</div>""")
    main = f"""
<div>
  <div class="h2 t">{marked(s.d['title'])}</div>
  <div class="sub t">{esc(s.d['body'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:16px;">{''.join(steps)}</div>
<div class="card c-bl box" style="padding:26px 30px; display:flex; align-items:center; gap:20px;">
  <span class="pill t" style="color:#082F49; background:#38BDF8; flex-shrink:0;">加分</span>
  <span class="t" style="font-size:26px; color:#E0F2FE; line-height:1.5;">{esc(s.r('加分'))}</span>
</div>
<div style="background:rgba(15,23,42,0.85); border:1px dashed rgba(251,191,36,0.5); border-radius:16px; padding:20px 24px; text-align:center;">
  <span class="t" style="font-size:27px; font-weight:700; color:#FDE68A;">代價：{esc(s.r('代價').replace('推論成本', '推論成本 '))}</span>
</div>"""
    glows = '<div class="glow g-em" style="top:-160px; right:-180px;"></div><div class="glow g-bl" style="bottom:-200px; left:-200px;"></div>'
    return frame(n, total, f"05 · {s.d['label']} · 檢查表", "eb-bl", "最後：3 句帶走 →", "#8391A7", glows, main, s.series['name'])


def pw_slide7(s: Slide, n, total):
    items = []
    for i, key in enumerate(("帶走一", "帶走二", "帶走三"), 1):
        items.append(f"""
<div class="card box" style="padding:28px 30px; display:flex; gap:22px; align-items:flex-start;">
  <span style="width:14px; height:14px; border-radius:50%; background:#34D399; flex-shrink:0; margin-top:15px;"></span>
  <span class="t" style="font-size:27px; color:#E2E8F0; line-height:1.55;">{esc(s.r(key))}</span>
</div>""")
    main = f"""
<div>
  <div class="t" style="font-size:28px; color:#94A3B8; font-weight:700; line-height:1.45;">{esc(s.d['question'])}</div>
  <div class="h2 t" style="margin-top:12px;">{marked(s.d['title'])}</div>
</div>
<div style="display:flex; flex-direction:column; gap:18px;">{''.join(items)}</div>
<div style="background:rgba(15,23,42,0.85); border:1px solid rgba(148,163,184,0.18); border-radius:18px; padding:16px 26px; display:flex; flex-direction:column; gap:4px;">
  <span class="t" style="font-size:21px; color:#CBD5E1;">{esc(s.r('來源'))}</span>
  <span class="t mono" style="font-size:20px; color:#6EE7B7;">{esc(s.r('連結'))}</span>
</div>
<div class="box" style="background:linear-gradient(90deg, rgba(16,185,129,0.22) 0%, rgba(56,189,248,0.18) 100%); border:1.5px solid rgba(52,211,153,0.45); border-radius:22px; padding:22px 28px; display:flex; align-items:center; justify-content:space-between; gap:16px;">
  <div>
    <div class="t" style="font-size:28px; font-weight:700; color:#F8FAFC;">{esc(s.r('收藏標題'))}</div>
    <div class="t" style="font-size:22px; color:#E2E8F0; margin-top:4px;">{esc(s.r('收藏內文'))}</div>
  </div>
  <span class="t mono" style="font-size:22px; font-weight:700; color:#064E3B; background:#34D399; padding:12px 22px; border-radius:999px; white-space:nowrap;">SAVE ★</span>
</div>"""
    glows = '<div class="glow g-em" style="top:-180px; left:160px;"></div>'
    return frame(n, total, "06 · 30 秒複習", "", "你的評測有對調嗎？留言聊聊", "#34D399", glows, main, s.series['name'])


ICONS = {   # 純裝飾、不帶文字的小圖示：兩張考卷（考兩次）、往下的箭頭（分數變低）、一高一矮兩條（兩種計分的差距）
    "01": '<svg width="120" height="110" viewBox="0 0 120 110"><rect x="14" y="10" width="62" height="80" rx="9" fill="none" stroke="#FBBF24" stroke-width="4"/><rect x="40" y="22" width="62" height="80" rx="9" fill="#1A2233" stroke="#FBBF24" stroke-width="4"/><path d="M54 46 H88 M54 62 H88 M54 78 H76" stroke="#FDE68A" stroke-width="4" stroke-linecap="round"/></svg>',
    "02": '<svg width="120" height="110" viewBox="0 0 120 110"><path d="M60 12 V84" stroke="#FBBF24" stroke-width="7" stroke-linecap="round"/><path d="M32 60 L60 90 L88 60" stroke="#FBBF24" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "+": '<svg width="120" height="110" viewBox="0 0 120 110"><rect x="18" y="44" width="30" height="58" rx="5" fill="#34D399"/><rect x="66" y="16" width="30" height="86" rx="5" fill="#38BDF8"/><path d="M104 16 H112 V44 H104" stroke="#E2E8F0" stroke-width="3" fill="none"/></svg>',
}

PW = [pw_slide1, pw_slide2, pw_slide3, pw_slide4, pw_slide5, pw_slide6, pw_slide7]


# ================================================================ 共用小元件（第 2、3 則）


def hbars(s: Slide, keys: list[str], axis_max: float, colors: list[str], legend: str, ticks=(0, 25, 50, 75, 100), unit="%", emph: int | None = None) -> str:
    """單一量的橫條圖（名稱在條上方）：rows 值＝「名稱｜數值字串」；軸從 0 起、長度與數值成正比。"""
    groups = []
    for i, k in enumerate(keys):
        name, val = s.parts(k)
        v = float(val.replace("%", "").replace(",", ""))
        groups.append((name, [(val, v, colors[i])]))
    return paired_bars(groups, [(legend, colors[0])], axis_max, list(ticks), unit)


def tb_frame(s, n, total, label_no, eb, swipe, glows, main):
    return frame(n, total, f"{label_no} · {s.d['label']}", eb, swipe, "#8391A7", glows, main, s.series["name"])


# ================================================================ 第 2 則：taste-bench-frontier-results（＋ taste-fork-outcome-labels）


def tb_slide1(s: Slide, n, total):
    a, b = s.parts("岔路口選項")
    fork = f"""
<div class="card box" style="padding:22px 26px; display:grid; grid-template-columns: 300px 1fr; gap:22px; align-items:center;">
  <svg width="300" height="150" viewBox="0 0 300 150">
    <path d="M10 75 H120" stroke="#94A3B8" stroke-width="7" stroke-linecap="round"/>
    <path d="M120 75 C160 75 170 30 220 30 H250" stroke="#FBBF24" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M120 75 C160 75 170 120 220 120 H250" stroke="#FBBF24" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="2 14"/>
    <circle cx="120" cy="75" r="13" fill="#090D16" stroke="#FBBF24" stroke-width="6"/>
  </svg>
  <div style="display:flex; flex-direction:column; gap:14px;">
    <div class="t" style="font-size:31px; font-weight:700; color:#F8FAFC;">{esc(s.r('岔路口問題'))}</div>
    <div style="display:flex; gap:14px;">
      <span class="pill t" style="font-size:24px; color:#451A03; background:#FBBF24;">{esc(a)}</span>
      <span class="pill t" style="font-size:24px; color:#FDE68A; background:rgba(251,191,36,0.16); border:1px solid rgba(251,191,36,0.4);">{esc(b)}</span>
    </div>
  </div>
</div>"""
    W = 780
    marks = []
    spec = [("標記一", "#94A3B8", "below", "#CBD5E1"), ("標記二", "#FBBF24", "above", "#FDE68A"), ("標記三", "#34D399", "below", "#6EE7B7")]
    for key, col, where, txt in spec:
        name, val = s.parts(key)
        v = float(val.rstrip("%"))
        x = v / 100 * W
        anchor = "translateX(-100%)" if v >= 99 else "translateX(-50%)"
        top = "-112px" if where == "above" else "34px"
        big = 52 if key == "標記二" else 30
        marks.append(f"""
<div style="position:absolute; left:{x:.1f}px; top:-14px; width:{8 if key == '標記二' else 4}px; height:42px; margin-left:-{4 if key == '標記二' else 2}px; background:{col}; border-radius:3px;"></div>
<div style="position:absolute; left:{x:.1f}px; top:{top}; transform:{anchor}; text-align:{'right' if v >= 99 else 'center'}; white-space:nowrap;">
  <div class="t mono" style="font-size:{big}px; font-weight:700; color:{col}; line-height:1.1;">{esc(val)}</div>
  <div class="t" style="font-size:22px; font-weight:700; color:{txt}; margin-top:4px;">{esc(name)}</div>
</div>""")
    scale = f"""
<div class="card c-am box" style="padding:26px 40px 30px;">
  <div class="t" style="font-size:22px; font-weight:700; color:#CBD5E1;">{esc(s.r('刻度標題'))}</div>
  <div style="position:relative; width:{W}px; height:220px; margin-top:6px;">
    <div style="position:absolute; left:0; right:0; top:126px;">
      <div style="position:absolute; left:0; width:{W}px; height:14px; top:0; background:rgba(148,163,184,0.18); border-radius:7px;"></div>
      <div style="position:absolute; left:0; width:{59.7 / 100 * W:.1f}px; height:14px; top:0; background:linear-gradient(90deg, rgba(251,191,36,0.25), #FBBF24); border-radius:7px;"></div>
      {''.join(marks)}
    </div>
  </div>
</div>"""
    main = f"""
<div><div class="h1 t">{marked(s.d['title'], 'am')}</div><div class="sub t">{esc(s.d['body'])}</div></div>
{fork}
{scale}"""
    glows = glow("g-am", "top:-200px; right:-180px;") + glow("g-em", "bottom:-240px; left:-220px;")
    return frame(n, total, s.series["name"], "eb-am", "怎麼出題的？ →", "#FBBF24", glows, main)


def tb_slide2(s: Slide, n, total):
    return recap(s, n, total, "怎麼出題 →")


def tb_slide3(s: Slide, n, total):
    def branch(cand_key, res_key, win):
        tag, text = s.parts(cand_key)
        res, verdict = s.parts(res_key)
        cls = "c-em" if win else ""
        col = "#34D399" if win else "#CBD5E1"
        return (f"""
<div class="card {cls} box" style="padding:20px 22px;">
  <span class="pill t" style="font-size:21px; color:{'#064E3B' if win else '#E2E8F0'}; background:{'#34D399' if win else '#334155'};">{esc(tag)}</span>
  <div class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; margin-top:12px; line-height:1.4;">{esc(text)}</div>
</div>""", f"""
<div class="card {cls} box" style="padding:18px 22px; display:flex; flex-direction:column; gap:6px;">
  <span class="t mono" style="font-size:30px; font-weight:700; color:{col};">{esc(res)}</span>
  <span class="t {'ok' if win else ''}" style="font-size:22px; color:{col if win else '#94A3B8'};">{esc(verdict)}</span>
</div>""")
    ca, ra = branch("候選甲", "結果甲", True)
    cb, rb = branch("候選乙", "結果乙", False)
    main = f"""
{heading(s)}
<div style="display:flex; flex-direction:column; gap:12px;">
  <div class="card box" style="padding:18px 24px; display:flex; align-items:center; gap:18px;">
    <span style="flex:1; height:8px; background:#94A3B8; border-radius:4px;"></span>
    <span class="t" style="font-size:25px; font-weight:700; color:#E2E8F0; white-space:nowrap;">{esc(s.r('前綴'))}</span>
  </div>
  <div style="display:flex; align-items:center; justify-content:center; gap:12px;">
    <svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="13" fill="#090D16" stroke="#FBBF24" stroke-width="6"/></svg>
    <span class="t" style="font-size:24px; font-weight:700; color:#FDE68A;">{esc(s.r('岔路口'))}</span>
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{ca}{cb}</div>
  <div class="box" style="border:2px dashed rgba(148,163,184,0.45); border-radius:18px; padding:16px; text-align:center; background:repeating-linear-gradient(135deg, rgba(148,163,184,0.06) 0 14px, transparent 14px 28px);">
    <span class="t" style="font-size:24px; font-weight:700; color:#CBD5E1;">{esc(s.r('藏起來'))}</span>
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:18px;">{ra}{rb}</div>
</div>
{strip(s.r('所以呢'))}
{note(s)}"""
    return tb_frame(s, n, total, "01", "eb-am", "最強模型考幾分？ →", glow("g-am", "top:120px; right:-260px;"), main)


def tb_slide4(s: Slide, n, total):
    bars = hbars(s, ["橫條一", "橫條二", "橫條三", "基準"], 100, ["#FBBF24", "#FBBF24", "#FBBF24", "#94A3B8"], s.r("圖例"))
    main = f"""
{heading(s)}
{bars}
{strip(s.r('所以呢'), '#FBBF24', 24)}"""
    return tb_frame(s, n, total, "02", "eb-am", "哪種題最難？ →", glow("g-am", "top:-200px; left:-220px;"), main)


def tb_slide5(s: Slide, n, total):
    bars = hbars(s, ["橫條一", "橫條二", "橫條三", "橫條四"], 100, ["#34D399", "#FBBF24", "#FB923C", "#FB7185"], s.r("圖例"))
    main = f"""
{heading(s)}
{bars}
{note(s)}"""
    return tb_frame(s, n, total, "03", "eb-co", "還有更難的 →", glow("g-co", "bottom:-200px; right:-220px;"), main)


def tb_slide6(s: Slide, n, total):
    def cell(key, hard=False):
        pct, cnt = s.parts(key)
        cls, col, sub = ("c-co", "#FB7185", "#FECDD3") if hard else ("", "#F8FAFC", "#94A3B8")
        return f"""
<div class="card {cls} box" style="padding:18px; height:170px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; border-radius:20px;">
  <span class="t mono" style="font-size:58px; font-weight:700; color:{col}; line-height:1;">{esc(pct)}</span>
  <span class="t" style="font-size:22px; color:{sub};">{esc(cnt)}</span>
</div>"""
    lab = 'class="t" style="font-size:25px; font-weight:700; color:#CBD5E1; display:flex; align-items:center; justify-content:center;"'
    grid = f"""
<div class="card box" style="padding:22px 26px; display:flex; flex-direction:column; gap:12px;">
  <div class="t" style="font-size:22px; font-weight:700; color:#CBD5E1;">{esc(s.r('格子標題'))}</div>
  <div style="display:grid; grid-template-columns: 110px 1fr 1fr; grid-template-rows: 40px 170px 170px; gap:14px;">
    <div></div><div {lab}>{esc(s.r('欄一'))}</div><div {lab}>{esc(s.r('欄二'))}</div>
    <div {lab}>{esc(s.r('列一'))}</div>{cell('平行工程')}{cell('平行研究')}
    <div {lab}>{esc(s.r('列二'))}</div>{cell('繞路工程', True)}{cell('繞路研究')}
  </div>
</div>"""
    main = f"""
{heading(s, hl='co')}
{grid}
{strip(s.r('所以呢'), '#FB7185', 24)}"""
    return tb_frame(s, n, total, "04", "eb-co", "存一份造題配方 →", glow("g-co", "top:-200px; right:-200px;"), main)


def tb_slide7(s: Slide, n, total):
    funnel = []
    cols = ["#64748B", "#94A3B8", "#FBBF24", "#34D399"]
    for i, key in enumerate(["漏斗一", "漏斗二", "漏斗三", "漏斗四"]):
        name, val = s.parts(key)
        v = float(val.replace(",", ""))
        w = v / 4657 * 680
        funnel.append(f"""
<div style="display:flex; flex-direction:column; gap:4px;">
  <div class="t" style="font-size:23px; font-weight:700; color:#E2E8F0;">{esc(name)}</div>
  <div style="position:relative; width:680px; height:36px;">
    <div class="bar" data-value="{v}" data-max="4657" style="position:absolute; left:0; top:4px; height:28px; width:{w:.1f}px; background:{cols[i]}; border-radius:7px;"></div>
    <span class="t mono" style="position:absolute; left:{w + 14:.1f}px; top:1px; font-size:26px; font-weight:700; color:{cols[i] if i else '#CBD5E1'}; white-space:nowrap;">{esc(val)}</span>
  </div>
</div>""")
    ingred = "".join(f"""
<div style="display:flex; align-items:center; gap:18px;">
  <span class="num-badge t" style="color:#064E3B; background:#34D399;">{i:02d}</span>
  <span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(s.r(k))}</span>
</div>""" for i, k in enumerate(["原料一", "原料二", "原料三"], 1))
    main = f"""
{heading(s, body=False)}
<div class="card box" style="padding:18px 30px; display:flex; flex-direction:column; gap:4px;">
  {''.join(funnel)}
  <div class="t" style="font-size:24px; font-weight:700; color:#34D399; text-align:right;">{esc(s.r('漏斗結語'))}</div>
</div>
<div class="card c-em box" style="padding:22px 30px; display:flex; flex-direction:column; gap:14px;">{ingred}</div>
{strip(s.r('提醒'), '#FBBF24', 24)}
<div class="note t">{esc(s.r('原料來源'))}</div>"""
    return tb_frame(s, n, total, "05", "", "冷靜看 3 件事 →", glow("g-em", "top:-200px; left:-200px;"), main)


def tb_slide8(s: Slide, n, total):
    cards = "".join(badge_card(f"{i:02d}", s.r(f"濾鏡{c}標題"), s.r(f"濾鏡{c}內文"), "am", 30, 24) for i, c in enumerate("一二三", 1))
    main = f"""
{heading(s, body=False, hl='am')}
<div style="display:flex; flex-direction:column; gap:22px;">{cards}</div>"""
    return tb_frame(s, n, total, "06", "eb-am", "最後：3 句帶走 →", glow("g-am", "top:80px; right:-240px;"), main)


def tb_slide9(s: Slide, n, total):
    return takeaway(s, n, total, "你們的評測看中途決策嗎？", s.series["name"])


TB = [tb_slide1, tb_slide2, tb_slide3, tb_slide4, tb_slide5, tb_slide6, tb_slide7, tb_slide8, tb_slide9]


# ================================================================ 第 3 則：taste-privileged-teacher-distillation（＋ advice-deployment-gap、forward-kl-truncation）


def td_slide1(s: Slide, n, total):
    def person(tk, ik, cls, col, icon):
        return f"""
<div class="card {cls} box" style="padding:24px 24px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; align-items:center; gap:14px;">{icon}<span class="t" style="font-size:28px; font-weight:700; color:{col};">{esc(s.r(tk))}</span></div>
  <div class="t" style="font-size:23px; color:#E2E8F0; line-height:1.5;">{esc(s.r(ik))}</div>
</div>"""
    eye = '<svg width="44" height="44" viewBox="0 0 44 44"><path d="M3 22 C12 8 32 8 41 22 C32 36 12 36 3 22 Z" fill="none" stroke="#FBBF24" stroke-width="4"/><circle cx="22" cy="22" r="7" fill="#FBBF24"/></svg>'
    cap = '<svg width="44" height="44" viewBox="0 0 44 44"><path d="M4 18 L22 9 L40 18 L22 27 Z" fill="#34D399"/><path d="M12 23 V32 C18 37 26 37 32 32 V23" fill="none" stroke="#34D399" stroke-width="4"/></svg>'
    b0, v0 = s.parts("之前")
    b1, v1 = s.parts("之後")
    main = f"""
<div><div class="h1 t" style="font-size:68px;">{marked(s.d['title'], 'em')}</div><div class="sub t">{esc(s.d['body'])}</div></div>
<div style="display:grid; grid-template-columns: 1fr 130px 1fr; gap:12px; align-items:center;">
  {person('老師標題', '老師輸入', 'c-am', '#FDE68A', eye)}
  <div class="box" style="display:flex; flex-direction:column; align-items:center; gap:6px;">
    <svg width="100" height="40" viewBox="0 0 100 40"><path d="M6 20 H86" stroke="#34D399" stroke-width="6" stroke-linecap="round"/><path d="M72 6 L90 20 L72 34" stroke="#34D399" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <span class="t" style="font-size:21px; font-weight:700; color:#A7F3D0; text-align:center; line-height:1.35;">{esc(s.r('箭頭'))}</span>
  </div>
  {person('學生標題', '學生輸入', 'c-em', '#6EE7B7', cap)}
</div>
<div class="card box" style="padding:24px 34px; display:flex; flex-direction:column; gap:12px;">
  <div style="display:flex; align-items:center; justify-content:center; gap:34px;">
    <div style="text-align:center;"><div class="t mono" style="font-size:64px; font-weight:700; color:#94A3B8; line-height:1;">{esc(v0)}</div><div class="t" style="font-size:22px; color:#CBD5E1; margin-top:8px;">{esc(b0)}</div></div>
    <svg width="90" height="40" viewBox="0 0 90 40"><path d="M4 20 H76" stroke="#E2E8F0" stroke-width="5" stroke-linecap="round"/><path d="M64 8 L80 20 L64 32" stroke="#E2E8F0" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div style="text-align:center;"><div class="t mono" style="font-size:80px; font-weight:700; color:#34D399; line-height:1;">{esc(v1)}</div><div class="t" style="font-size:22px; color:#A7F3D0; margin-top:8px;">{esc(b1)}</div></div>
  </div>
  <div class="t" style="font-size:21px; color:#94A3B8; text-align:center;">{esc(s.r('數字註'))}</div>
</div>"""
    glows = glow("g-em", "top:-200px; right:-180px;") + glow("g-am", "bottom:-240px; left:-220px;")
    return frame(n, total, s.series["name"], "", "怎麼教的？ →", "#34D399", glows, main)


def td_slide2(s: Slide, n, total):
    return recap(s, n, total, "怎麼教 →")


def td_slide3(s: Slide, n, total):
    steps = "".join(f"""
<div class="card {'c-am' if i == 1 else 'c-em'} box" style="padding:24px 28px; display:flex; align-items:center; gap:22px;">
  <span class="t mono" style="font-size:36px; font-weight:700; color:{'#451A03' if i == 1 else '#064E3B'}; background:{'#FBBF24' if i == 1 else '#34D399'}; width:58px; height:58px; border-radius:15px; display:flex; align-items:center; justify-content:center; flex-shrink:0;">{i}</span>
  <span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.45;">{esc(s.r(k))}</span>
</div>""" for i, k in enumerate(["步驟一", "步驟二", "步驟三"], 1))
    main = f"""
{heading(s)}
<div style="display:flex; flex-direction:column; gap:16px;">{steps}</div>
{strip(s.r('為什麼'), '#FBBF24', 24)}
{note(s)}"""
    return tb_frame(s, n, total, "01", "", "成績呢？ →", glow("g-em", "top:-160px; right:-200px;"), main)


def td_slide4(s: Slide, n, total):
    groups = []
    for k in ["組一", "組二"]:
        name, a, b = s.parts(k)
        groups.append((name, [(a, float(a.rstrip('%')), "#94A3B8"), (b, float(b.rstrip('%')), "#34D399")]))
    bars = paired_bars(groups, [(s.r("圖例一"), "#94A3B8"), (s.r("圖例二"), "#34D399")], 100, [0, 25, 50, 75, 100], "%")
    main = f"""
{heading(s)}
{bars}
{strip(s.r('所以呢'), '#34D399', 24)}
{note(s)}"""
    return tb_frame(s, n, total, "02", "", "能幫別人做嗎？ →", glow("g-em", "bottom:-220px; left:-200px;"), main)


def td_slide5(s: Slide, n, total):
    bars = hbars(s, ["橫條一", "橫條二", "橫條三"], 50, ["#94A3B8", "#34D399", "#38BDF8"], s.r("圖例"), ticks=(0, 10, 20, 30, 40, 50))
    main = f"""
{heading(s)}
{bars}
{strip(s.r('所以呢'), '#38BDF8', 24)}"""
    return tb_frame(s, n, total, "03", "eb-bl", "但有個前提 →", glow("g-bl", "top:-200px; right:-220px;"), main)


def td_slide6(s: Slide, n, total):
    rows = []
    for k in ["步驟一", "步驟二", "步驟三", "步驟四"]:
        what, verdict = s.parts(k)
        tested = verdict.startswith("有測")
        cls, col, mk = ("c-em", "#34D399", "✓") if tested else ("c-co", "#FB7185", "✗")
        rows.append(f"""
<div class="card {cls} box" style="padding:22px 28px; display:flex; align-items:center; gap:20px;">
  <span class="t" style="font-size:34px; font-weight:700; color:{col}; width:36px; flex-shrink:0;">{mk}</span>
  <span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC; flex:1;">{esc(what)}</span>
  <span class="t" style="font-size:24px; font-weight:700; color:{col}; white-space:nowrap;">{esc(verdict)}</span>
</div>""")
    main = f"""
{heading(s, hl='co')}
<div style="display:flex; flex-direction:column; gap:14px;">{''.join(rows)}</div>
{strip(s.r('所以呢'), '#FB7185', 24)}"""
    return tb_frame(s, n, total, "04", "eb-co", "工程彩蛋 →", glow("g-co", "top:-200px; left:-220px;"), main)


def td_slide7(s: Slide, n, total):
    groups = []
    for k, col in [("橫條一", "#FB7185"), ("橫條二", "#34D399")]:
        name, val = s.parts(k)
        groups.append((name, [(val, float(val), col)]))
    bars = paired_bars(groups, [(s.r("圖例"), "#94A3B8")], 2.5, [0, 0.5, 1, 1.5, 2, 2.5])
    rules = "".join(f"""
<div style="display:grid; grid-template-columns: 210px 1fr; gap:16px; align-items:center;">
  <span class="code-chip t" style="font-size:22px; color:{c};">{esc(a)}</span>
  <span class="t" style="font-size:24px; font-weight:700; color:#F8FAFC;">{esc(b)}</span>
</div>""" for (a, b), c in zip([s.parts(k) for k in ["規則一", "規則二", "規則三"]], ["#34D399", "#38BDF8", "#FBBF24"]))
    main = f"""
{heading(s, sub_style='font-size:25px;')}
{bars}
{strip(s.r('所以呢'), '#FB7185', 24)}
<div class="card c-vi box" style="padding:22px 28px; display:flex; flex-direction:column; gap:14px;">{rules}</div>
{note(s)}"""
    return tb_frame(s, n, total, "05", "eb-vi", "冷靜看 3 件事 →", glow("g-vi", "top:-200px; right:-200px;"), main)


def td_slide8(s: Slide, n, total):
    cards = "".join(badge_card(f"{i:02d}", s.r(f"濾鏡{c}標題"), s.r(f"濾鏡{c}內文"), "am", 30, 24) for i, c in enumerate("一二三", 1))
    main = f"""
{heading(s, body=False, hl='am')}
<div style="display:flex; flex-direction:column; gap:22px;">{cards}</div>"""
    return tb_frame(s, n, total, "06", "eb-am", "最後：3 句帶走 →", glow("g-am", "top:80px; right:-240px;"), main)


def td_slide9(s: Slide, n, total):
    return takeaway(s, n, total, "你截斷留誰的前 K 名？", s.series["name"])


TD = [td_slide1, td_slide2, td_slide3, td_slide4, td_slide5, td_slide6, td_slide7, td_slide8, td_slide9]

BUILDERS = {
    "pairwise-eval-swap-order-twice": PW,
    "taste-bench-frontier-results": TB,
    "taste-privileged-teacher-distillation": TD,
}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__))

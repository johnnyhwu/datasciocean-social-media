"""獨立貼文「答案在會議記錄裡，AI 搜專案名卻搜不到」的版型：Dark Transit Editorial × Bento，1080×1350。

共用核心 `scripts/bento.py`（spec 驅動、file:// 字型、內建程式 B）；這裡只寫每一張怎麼排，圖上每段字都從 spec 讀
（rows 沒用到會報錯），腳本只寫結構文字（翻頁提示、軸刻度）。語意色見 philosophy.md：圓＝實體（轉乘站）、方＝文件（車站）。
用法：uv run python standalone/corpusmap-entity-map-method/render_slides.py out/standalone/corpusmap-entity-map-method/_build/spec.json
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "make-social-post" / "scripts"))
from bento import (TRACK_W, Slide, esc, frame, glow, heading, note, run, strip, takeaway)  # noqa: E402

EM, CO, AM, BL, SL = "#34D399", "#FB7185", "#FBBF24", "#38BDF8", "#94A3B8"
SW = "#8391A7"

CSS = """
.stop { position:absolute; display:flex; align-items:center; justify-content:center; }
.s-ent { border-radius:50%; background:#2A2110; border:5px solid #FBBF24; }
.s-doc { border-radius:12px; background:#0B2233; border:5px solid #38BDF8; }
.s-miss { border-radius:12px; background:rgba(251,113,133,0.12); border:4px dashed #FB7185; }
.src { display:inline-block; font-size:21px; font-weight:700; color:#BAE6FD; background:rgba(56,189,248,0.13); border:1.5px solid rgba(56,189,248,0.45); border-radius:9px; padding:4px 12px; white-space:nowrap; }
"""


def pill(text: str, fg: str, bg: str, size: int = 23) -> str:
    return f'<span class="pill t" style="color:{fg}; background:{bg}; font-size:{size}px; align-self:flex-start;">{esc(text)}</span>'


def stop(kind: str, x: float, y: float, r: int) -> str:
    """一站：kind＝ent（圓、琥珀）／doc（方、藍）／miss（虛線、珊瑚）；(x, y) 是中心。純圖形、不含文字。"""
    return f'<div class="stop s-{kind}" style="left:{x - r}px; top:{y - r}px; width:{2 * r}px; height:{2 * r}px;"></div>'


def bar(val: float, axis_max: float, color: str, h: int = 32) -> str:
    """長度＝val／axis_max × TRACK_W（程式 B 驗）；窄欄位用較大的 axis_max 換算，0 起點不變。"""
    return f'<div class="bar" data-value="{val}" data-max="{axis_max}" style="flex-shrink:0; height:{h}px; width:{val / axis_max * TRACK_W:.1f}px; background:{color}; border-radius:7px;"></div>'


# ================================================================ 投影片


def cover(s: Slide, n, total):
    left = f"""
<div class="card c-co box" style="padding:28px 26px; display:flex; flex-direction:column; justify-content:space-between; gap:22px;">
  {pill(s.r('左標題'), '#FDA4AF', 'rgba(244,63,94,0.16)')}
  <div class="term box" style="font-size:27px; padding:18px 20px;"><span class="t" style="white-space:nowrap;">{esc(s.r('左指令'))}</span></div>
  <div style="display:flex; align-items:center; gap:18px;"><div class="s-doc" style="width:48px; height:48px; flex-shrink:0;"></div><span class="t" style="font-size:27px; font-weight:700; color:#E2E8F0; white-space:nowrap;">{esc(s.r('左命中'))}</span></div>
  <div style="display:flex; align-items:center; gap:18px;"><div class="s-miss" style="width:48px; height:48px; flex-shrink:0; box-shadow:0 0 26px rgba(251,113,133,0.4);"></div>
    <div><div class="t" style="font-size:27px; font-weight:700; color:#FDA4AF; white-space:nowrap;">{esc(s.r('左漏掉'))}</div><div class="t" style="font-size:26px; font-weight:700; color:#FECDD3; margin-top:4px;">{esc(s.r('左原因'))}</div></div></div>
  <div class="t" style="font-size:25px; font-weight:700; color:#FECDD3; line-height:1.45;"><span class="ng">✗ </span>{esc(s.r('左結果'))}</div>
</div>"""
    ys = [40, 167, 294]
    kinds = ["doc", "ent", "doc"]
    names = "".join(f'<span class="t" style="position:absolute; left:92px; top:{y - 21}px; font-size:27px; font-weight:700; color:{"#FDE68A" if k == "ent" else "#E2E8F0"}; white-space:nowrap;">{esc(s.r(key))}</span>' for key, y, k in zip(("站一", "站二", "站三"), ys, kinds))
    right = f"""
<div class="card c-em box" style="padding:28px 26px; display:flex; flex-direction:column; justify-content:space-between; gap:22px; box-shadow:0 0 50px rgba(16,185,129,0.12);">
  {pill(s.r('右標題'), '#064E3B', EM)}
  <div style="position:relative; width:400px; height:336px;">
    <div style="position:absolute; left:34px; top:40px; width:10px; height:254px; background:{EM}; border-radius:5px; box-shadow:0 0 20px rgba(52,211,153,0.5);"></div>
    {''.join(stop(k, 39, y, 32) for k, y in zip(kinds, ys))}{names}
  </div>
  <div class="t" style="font-size:25px; font-weight:700; color:#A7F3D0; line-height:1.45;"><span class="ok">✓ </span>{esc(s.r('右結果'))}</div>
</div>"""
    main = f"""
{heading(s, 'h1', 'co')}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">{left}{right}</div>"""
    return frame(n, total, s.d["label"], "eb-co", "右滑看怎麼接上 →", "#FDA4AF",
                 glow("g-co", "top:-200px; left:-240px;") + glow("g-em", "bottom:-220px; right:-200px;"), main)


def route(s: Slide, n, total):
    step, r = 142, 34
    ys = [46 + k * step for k in range(4)]
    kinds = ["ent", "doc", "ent", "doc"]
    rows = ""
    for key, y, k in zip(("步驟一", "步驟二", "步驟三", "步驟四"), ys, kinds):
        kind, name, why = s.parts(key)
        c = AM if k == "ent" else BL
        rows += f"""
<div style="position:absolute; left:112px; top:{y - 44}px; width:730px;">
  <div style="display:flex; align-items:center; gap:16px;"><span class="pill t" style="color:{c}; border:1.5px solid {c};">{esc(kind)}</span><span class="t" style="font-size:31px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(name)}</span></div>
  <div class="t" style="font-size:25px; color:#CBD5E1; margin-top:8px;">{esc(why)}</div>
</div>"""
    main = f"""
{heading(s)}
<div class="card box" style="padding:32px 36px;">
  <div style="position:relative; height:{ys[-1] + 52}px;">
    <div style="position:absolute; left:32px; top:{ys[0]}px; width:12px; height:{ys[-1] - ys[0]}px; background:{EM}; border-radius:6px; box-shadow:0 0 22px rgba(52,211,153,0.45);"></div>
    {''.join(stop(k, 38, y, r) for k, y in zip(kinds, ys))}{rows}
  </div>
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "一頁裡面寫什麼？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def entity_page(s: Slide, n, total):
    facts = ""
    for key in ("事實一", "事實二", "事實三"):
        fact, src = s.parts(key)
        facts += f'<div style="display:flex; justify-content:space-between; align-items:center; gap:16px;"><span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC;">{esc(fact)}</span><span class="src t">{esc(src)}</span></div>'
    line = lambda key: (lambda a, b: f'<div style="display:flex; gap:20px; align-items:baseline;"><span class="t" style="font-size:22px; font-weight:700; color:{AM}; width:150px; flex-shrink:0;">{esc(a)}</span><span class="t" style="font-size:24px; color:#CBD5E1; line-height:1.5;">{esc(b)}</span></div>')(*s.parts(key))
    rule = '<div style="height:1px; background:rgba(251,191,36,0.25);"></div>'
    main = f"""
{heading(s, hl='am')}
<div class="card c-am box" style="padding:28px 34px; display:flex; flex-direction:column; gap:20px;">
  <div style="display:flex; align-items:center; gap:18px;"><div class="s-ent" style="width:46px; height:46px;"></div><span class="t" style="font-size:34px; font-weight:700; color:#FDE68A;">{esc(s.r('頁名'))}</span></div>
  {line('概述')}{rule}
  <span class="t" style="font-size:22px; font-weight:700; color:{AM};">{esc(s.r('事實標題'))}</span>
  <div style="display:flex; flex-direction:column; gap:16px;">{facts}</div>{rule}
  {line('別名')}{line('文件')}
</div>
{strip(s.r('所以呢'), AM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-am", "最難的是哪一步？ →", SW, glow("g-am", "top:-220px; left:-240px;"), main)


def resolve(s: Slide, n, total):
    ln = lambda x1, y1, x2, y2, c, dash="": f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="6" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
    box = lambda lines, stops: f'<div style="position:relative; width:270px; height:120px; flex-shrink:0;"><svg width="270" height="120" style="position:absolute; left:0; top:0;">{lines}</svg>{stops}</div>'
    # 斷橋：文件—人　　人—文件（中間斷開）
    d1 = box(ln(28, 60, 98, 60, EM) + ln(172, 60, 242, 60, EM) + ln(120, 60, 150, 60, CO, "6 7"),
             stop("doc", 28, 60, 22) + stop("ent", 98, 60, 22) + stop("ent", 172, 60, 22) + stop("doc", 242, 60, 22))
    # 併錯：四份文件全擠到一個人身上，其中兩條是不相干的
    d2 = box(ln(34, 28, 135, 60, EM) + ln(34, 92, 135, 60, EM) + ln(236, 28, 135, 60, CO) + ln(236, 92, 135, 60, CO),
             stop("doc", 34, 28, 20) + stop("doc", 34, 92, 20) + stop("doc", 236, 28, 20) + stop("doc", 236, 92, 20) + stop("ent", 135, 60, 28))
    # 不連：文件和人之間留空
    d3 = box("", stop("doc", 60, 60, 24) + stop("ent", 210, 60, 24))
    cards = ""
    for key, d, cls, c in (("錯一", d1, "c-co", "#FDA4AF"), ("錯二", d2, "c-co", "#FDA4AF"), ("解", d3, "c-em", "#A7F3D0")):
        lead, why = s.parts(key)
        cards += f"""
<div class="card {cls} box" style="padding:26px 30px; display:flex; gap:34px; align-items:center;">{d}
  <div><div class="t" style="font-size:30px; font-weight:700; color:#F8FAFC; line-height:1.4;">{esc(lead)}</div>
  <div class="t" style="font-size:25px; color:{c}; line-height:1.5; margin-top:8px;">{esc(why)}</div></div>
</div>"""
    main = f"""
{heading(s, hl='co')}
<div style="display:flex; flex-direction:column; gap:20px;">{cards}</div>
{strip(s.r('所以呢'), CO, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "eb-co", "畫了真的有用嗎？ →", SW, glow("g-co", "top:-220px; right:-240px;"), main)


def results(s: Slide, n, total):
    """兩欄不同單位、各自從 0 起：左欄 0–20 分、右欄 0–80%，欄寬都是 400px。"""
    colw = 400
    k = TRACK_W / colw
    rows = ""
    for key in ("模型一", "模型二", "模型三", "模型四"):
        name, gain, tok = s.parts(key)
        rows += f"""
<div style="display:flex; flex-direction:column; gap:8px;">
  <span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; white-space:nowrap;">{esc(name)}</span>
  <div style="display:grid; grid-template-columns:{colw}px {colw}px; gap:76px; align-items:center;">
    <div style="display:flex; align-items:center; gap:14px;">{bar(float(gain), 20 * k, EM)}<span class="t mono" style="font-size:27px; font-weight:700; color:{EM}; white-space:nowrap;">{esc(gain)}</span></div>
    <div style="display:flex; align-items:center; gap:14px;">{bar(float(tok.strip('−%')), 80 * k, BL)}<span class="t mono" style="font-size:27px; font-weight:700; color:{BL}; white-space:nowrap;">{esc(tok)}</span></div>
  </div>
</div>"""
    main = f"""
{heading(s)}
<div class="card box" style="padding:26px 34px; display:flex; flex-direction:column; gap:22px;">
  <div style="display:grid; grid-template-columns:{colw}px {colw}px; gap:76px;"><span class="t" style="font-size:24px; font-weight:700; color:{EM};">{esc(s.r('欄一'))}</span><span class="t" style="font-size:24px; font-weight:700; color:{BL};">{esc(s.r('欄二'))}</span></div>
  {rows}
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "畫地圖要花多少？ →", SW, glow("g-em", "top:-220px; right:-240px;"), main)


def reuse(s: Slide, n, total):
    def panel(title, keys, colors, mx):
        body = ""
        for key, c in zip(keys, colors):
            name, v = s.parts(key)
            body += f"""
<div style="display:flex; flex-direction:column; gap:6px;"><span class="t" style="font-size:25px; color:#E2E8F0; font-weight:700;">{esc(name)}</span>
  <div style="display:flex; align-items:center; gap:14px;">{bar(float(v.replace(',', '')), mx, c, 30)}<span class="t mono" style="font-size:28px; font-weight:700; color:{c}; white-space:nowrap;">{esc(v)}</span></div></div>"""
        return f'<div class="card box" style="padding:26px 34px; display:flex; flex-direction:column; gap:16px;"><span class="t" style="font-size:26px; font-weight:700; color:#F8FAFC;">{esc(title)}</span>{body}</div>'
    main = f"""
{heading(s)}
<div style="display:flex; flex-direction:column; gap:20px;">
{panel(s.r('圖一標題'), ("成本一", "成本二"), (SL, EM), 5000)}
{panel(s.r('圖二標題'), ("分數一", "分數二", "分數三"), (CO, EM, SL), 100)}
</div>
{strip(s.r('所以呢'), EM, 26)}
{note(s)}"""
    return frame(n, total, s.d["label"], "", "有什麼但書？ →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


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
    return frame(n, total, s.d["label"], "eb-am", "那我該不該畫？ →", SW, glow("g-am", "top:-220px; left:-240px;"), main)


def decide(s: Slide, n, total):
    def col(side, keys, cls, c, mark, dark):
        items = "".join(f'<div style="display:flex; gap:14px; align-items:flex-start;"><span class="t" style="font-size:27px; font-weight:700; color:{c}; line-height:1.5;">{mark}</span><span class="t" style="font-size:27px; font-weight:700; color:#F8FAFC; line-height:1.5;">{esc(s.r(k))}</span></div>' for k in keys)
        return f'<div class="card {cls} box" style="padding:30px 28px; display:flex; flex-direction:column; gap:26px;">{pill(s.r(side), dark, c, 27)}{items}</div>'
    main = f"""
{heading(s)}
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:stretch;">
  {col('左標題', ('左一', '左二', '左三'), 'c-em', EM, '✓', '#064E3B')}{col('右標題', ('右一', '右二'), 'c-co', CO, '✗', '#4C0519')}
</div>
<div class="card c-am box" style="padding:26px 30px;"><div class="t" style="font-size:29px; font-weight:700; color:#FDE68A;">{esc(s.r('提醒標題'))}</div>
<div class="t" style="font-size:25px; color:#CBD5E1; line-height:1.6; margin-top:8px;">{esc(s.r('提醒'))}</div></div>"""
    return frame(n, total, s.d["label"], "", "30 秒複習 →", SW, glow("g-em", "top:-220px; left:-240px;"), main)


def end(s: Slide, n, total):
    return takeaway(s, n, total, "收藏起來 ★", None)


BUILDERS = {"corpusmap-entity-map-method": [cover, route, entity_page, resolve, results, reuse, filters, decide, end]}

if __name__ == "__main__":
    sys.exit(run(BUILDERS, __file__, CSS))

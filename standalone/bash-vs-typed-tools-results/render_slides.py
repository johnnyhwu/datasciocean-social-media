"""Render 7 high-impact 1080x1350 IG carousel slides for bash-vs-typed-tools."""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "out" / "standalone" / "bash-vs-typed-tools-results" / "ig"
FONTS_DIR = ROOT / "assets" / "fonts"

FONT_REGULAR = (FONTS_DIR / "NotoSansCJKtc-Regular.otf").as_uri()
FONT_BOLD = (FONTS_DIR / "NotoSansCJKtc-Bold.otf").as_uri()

BASE_CSS = f"""
@font-face {{
  font-family: 'NotoTC';
  src: url('{FONT_REGULAR}') format('opentype');
  font-weight: 400;
  font-style: normal;
}}
@font-face {{
  font-family: 'NotoTC';
  src: url('{FONT_BOLD}') format('opentype');
  font-weight: 700;
  font-style: normal;
}}

* {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}}

body {{
  width: 1080px;
  height: 1350px;
  overflow: hidden;
  background: #090D16;
  color: #F8FAFC;
  font-family: 'NotoTC', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}}

.slide {{
  position: relative;
  width: 1080px;
  height: 1350px;
  padding: 60px 68px 54px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background-color: #090D16;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.045) 1px, transparent 1px);
  background-size: 48px 48px;
  overflow: hidden;
}}

.glow-emerald {{
  position: absolute;
  width: 720px;
  height: 720px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.16) 0%, rgba(16, 185, 129, 0) 68%);
  pointer-events: none;
  z-index: 0;
}}

.glow-coral {{
  position: absolute;
  width: 680px;
  height: 680px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(244, 63, 94, 0.15) 0%, rgba(244, 63, 94, 0) 68%);
  pointer-events: none;
  z-index: 0;
}}

.glow-amber {{
  position: absolute;
  width: 680px;
  height: 680px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(245, 158, 11, 0.15) 0%, rgba(245, 158, 11, 0) 68%);
  pointer-events: none;
  z-index: 0;
}}

.glow-blue {{
  position: absolute;
  width: 680px;
  height: 680px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(56, 189, 248, 0.14) 0%, rgba(56, 189, 248, 0) 68%);
  pointer-events: none;
  z-index: 0;
}}

.layer {{
  position: relative;
  z-index: 1;
}}

.topbar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
}}

.eyebrow {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 10px 20px;
  border-radius: 999px;
  background: rgba(16, 185, 129, 0.12);
  border: 1px solid rgba(52, 211, 153, 0.35);
  color: #6EE7B7;
  font-size: 21px;
  font-weight: 700;
  letter-spacing: 0.06em;
}}

.eyebrow-amber {{
  background: rgba(245, 158, 11, 0.12);
  border-color: rgba(251, 191, 36, 0.38);
  color: #FCD34D;
}}

.eyebrow-coral {{
  background: rgba(244, 63, 94, 0.14);
  border-color: rgba(251, 113, 133, 0.42);
  color: #FDA4AF;
}}

.eyebrow-blue {{
  background: rgba(56, 189, 248, 0.12);
  border-color: rgba(56, 189, 248, 0.38);
  color: #7DD3FC;
}}

.page-num {{
  font-family: 'SF Mono', 'Menlo', 'Monaco', monospace;
  font-size: 22px;
  font-weight: 700;
  color: #64748B;
  letter-spacing: 0.08em;
}}

.footer {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 22px;
  border-top: 1px solid rgba(148, 163, 184, 0.15);
}}

.brand {{
  font-family: 'SF Mono', 'Menlo', monospace;
  font-size: 23px;
  font-weight: 700;
  color: #94A3B8;
}}

.brand span {{
  color: #34D399;
}}

.swipe-cue {{
  font-size: 22px;
  font-weight: 700;
  color: #64748B;
}}

.mono {{
  font-family: 'SF Mono', 'Menlo', 'Monaco', 'Courier New', monospace;
}}

.h1 {{
  font-size: 74px;
  font-weight: 700;
  line-height: 1.18;
  letter-spacing: -0.02em;
  color: #F8FAFC;
}}

.h2 {{
  font-size: 56px;
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.015em;
  color: #F8FAFC;
}}

.sub {{
  font-size: 29px;
  line-height: 1.5;
  color: #94A3B8;
  margin-top: 16px;
}}

.em {{
  color: #34D399;
}}

.coral {{
  color: #FB7185;
}}

.amber {{
  color: #FBBF24;
}}

.blue {{
  color: #38BDF8;
}}

.card {{
  background: rgba(19, 26, 38, 0.92);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 26px;
  padding: 30px 32px;
}}

.card-em {{
  background: linear-gradient(180deg, rgba(16, 185, 129, 0.11) 0%, rgba(15, 23, 42, 0.95) 100%);
  border: 1.5px solid rgba(52, 211, 153, 0.42);
}}

.card-coral {{
  background: linear-gradient(180deg, rgba(244, 63, 94, 0.11) 0%, rgba(15, 23, 42, 0.95) 100%);
  border: 1.5px solid rgba(251, 113, 133, 0.36);
}}

.card-amber {{
  background: linear-gradient(180deg, rgba(245, 158, 11, 0.10) 0%, rgba(15, 23, 42, 0.95) 100%);
  border: 1.5px solid rgba(251, 191, 36, 0.36);
}}

.card-blue {{
  background: linear-gradient(180deg, rgba(56, 189, 248, 0.11) 0%, rgba(15, 23, 42, 0.95) 100%);
  border: 1.5px solid rgba(56, 189, 248, 0.38);
}}

.bottom-strip {{
  background: rgba(30, 41, 59, 0.72);
  border-left: 5px solid #34D399;
  border-radius: 14px;
  padding: 20px 26px;
  font-size: 26px;
  line-height: 1.48;
  color: #E2E8F0;
  font-weight: 700;
}}
"""


def wrap_slide(body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8" />
<style>{BASE_CSS}</style>
</head>
<body>
{body_html}
</body>
</html>"""


SLIDE_1 = """
<div class="slide">
  <div class="glow-emerald" style="top: -180px; right: -140px;"></div>
  <div class="glow-coral" style="bottom: -220px; left: -180px;"></div>

  <div class="topbar layer">
    <div class="eyebrow">AI AGENT 架構實測 · MICROSOFT × CMU</div>
    <div class="page-num">01 / 07</div>
  </div>

  <div class="layer" style="margin-top: 26px;">
    <div class="h1">
      別再狂寫 60 個工具了<br/>
      只給 AI 一個 <span class="em mono" style="background: rgba(16,185,129,0.16); padding: 2px 18px; border-radius: 16px; border: 1.5px solid rgba(52,211,153,0.45);">Bash</span><br/>
      更準、還省 <span class="em">72%</span> Token
    </div>
    <div class="sub" style="font-size: 31px; color: #CBD5E1; margin-top: 22px;">
      同一個模型、同一份企業考題——<br/>
      拿掉整套專用工具，只給一個終端機，結果全面反超。
    </div>
  </div>

  <!-- Visual Contrast Bento -->
  <div class="layer" style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 26px; margin-bottom: 10px;">
    <!-- Left: Tool-only -->
    <div class="card card-coral" style="padding: 28px 26px; display: flex; flex-direction: column; justify-content: space-between; min-height: 470px;">
      <div>
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px;">
          <span class="mono" style="font-size: 22px; font-weight: 700; color: #FDA4AF; letter-spacing: 0.04em;">TOOL-ONLY</span>
          <span style="font-size: 20px; font-weight: 700; color: #FB7185; background: rgba(244,63,94,0.16); padding: 5px 14px; border-radius: 999px;">60 個專用函式</span>
        </div>
        <div style="display: flex; flex-wrap: wrap; gap: 10px;">
          <span class="mono" style="font-size: 18px; background: rgba(15,23,42,0.85); border: 1px solid rgba(251,113,133,0.28); color: #CBD5E1; padding: 8px 12px; border-radius: 10px;">gitlab_create_issue()</span>
          <span class="mono" style="font-size: 18px; background: rgba(15,23,42,0.85); border: 1px solid rgba(251,113,133,0.28); color: #CBD5E1; padding: 8px 12px; border-radius: 10px;">slack_list_msgs()</span>
          <span class="mono" style="font-size: 18px; background: rgba(15,23,42,0.85); border: 1px solid rgba(251,113,133,0.28); color: #CBD5E1; padding: 8px 12px; border-radius: 10px;">read_file_chunk()</span>
          <span class="mono" style="font-size: 18px; background: rgba(15,23,42,0.85); border: 1px solid rgba(251,113,133,0.28); color: #CBD5E1; padding: 8px 12px; border-radius: 10px;">search_docs()</span>
          <span class="mono" style="font-size: 18px; background: rgba(15,23,42,0.85); border: 1px solid rgba(251,113,133,0.28); color: #94A3B8; padding: 8px 12px; border-radius: 10px;">+ 56 more...</span>
        </div>
        <div style="margin-top: 22px; font-size: 22px; color: #94A3B8; line-height: 1.5;">
          一次只能叫一個，來回把 Context 塞爆
        </div>
      </div>

      <div style="margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(251,113,133,0.22);">
        <div style="font-size: 20px; color: #94A3B8;">TheAgentCompany · Opus-4.8</div>
        <div style="display: flex; align-items: baseline; justify-content: space-between; margin-top: 8px;">
          <span class="mono" style="font-size: 46px; font-weight: 700; color: #FDA4AF;">44.9%</span>
          <span class="mono" style="font-size: 28px; font-weight: 700; color: #CBD5E1;">$1.20<span style="font-size: 19px; color: #94A3B8;">/題</span></span>
        </div>
        <div class="mono" style="font-size: 20px; color: #94A3B8; margin-top: 4px;">945k tokens / 題</div>
      </div>
    </div>

    <!-- Right: Bash -->
    <div class="card card-em" style="padding: 28px 26px; display: flex; flex-direction: column; justify-content: space-between; min-height: 470px; box-shadow: 0 0 50px rgba(16,185,129,0.12);">
      <div>
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px;">
          <span class="mono" style="font-size: 22px; font-weight: 700; color: #6EE7B7; letter-spacing: 0.04em;">BASH ONLY</span>
          <span style="font-size: 20px; font-weight: 700; color: #064E3B; background: #34D399; padding: 5px 14px; border-radius: 999px;">只給 1 個 Shell</span>
        </div>
        <!-- Mini Terminal -->
        <div style="background: #060911; border: 1px solid rgba(52,211,153,0.32); border-radius: 16px; padding: 18px 18px;">
          <div style="display: flex; gap: 7px; margin-bottom: 14px;">
            <span style="width: 11px; height: 11px; border-radius: 50%; background: #FB7185;"></span>
            <span style="width: 11px; height: 11px; border-radius: 50%; background: #FBBF24;"></span>
            <span style="width: 11px; height: 11px; border-radius: 50%; background: #34D399;"></span>
          </div>
          <div class="mono" style="font-size: 19px; line-height: 1.65; color: #E2E8F0;">
            <span style="color: #34D399;">$</span> grep -rn "ERROR" logs/<br/>
            &nbsp;&nbsp;| awk '{print $2}'<br/>
            &nbsp;&nbsp;| sort | uniq -c
          </div>
        </div>
        <div style="margin-top: 20px; font-size: 22px; color: #D1FAE5; line-height: 1.5;">
          94%+ 呼叫自己寫小程式，多步一次跑完
        </div>
      </div>

      <div style="margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(52,211,153,0.28);">
        <div style="font-size: 20px; color: #A7F3D0;">同模型 · 同任務</div>
        <div style="display: flex; align-items: baseline; justify-content: space-between; margin-top: 8px;">
          <span class="mono" style="font-size: 46px; font-weight: 700; color: #34D399;">69.4%</span>
          <span class="mono" style="font-size: 28px; font-weight: 700; color: #F8FAFC;">$0.37<span style="font-size: 19px; color: #A7F3D0;">/題</span></span>
        </div>
        <div class="mono" style="font-size: 20px; color: #6EE7B7; margin-top: 4px;">264k tokens / 題（-72%）</div>
      </div>
    </div>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue" style="color: #34D399;">右滑看實測拆解 →</div>
  </div>
</div>
"""


SLIDE_2 = """
<div class="slide">
  <div class="glow-emerald" style="top: 120px; right: -220px;"></div>

  <div class="topbar layer">
    <div class="eyebrow">01 · 受控實驗成績單</div>
    <div class="page-num">02 / 07</div>
  </div>

  <div class="layer" style="margin-top: 16px;">
    <div class="h2">同模型、同任務，<br/>只換 AI 的「雙手」</div>
    <div class="sub">Microsoft × CMU 實測 Opus-4.8 與 GPT-5.5，在兩大企業考場直球對決。</div>
  </div>

  <!-- Two Benchmark Cards -->
  <div class="layer" style="display: flex; flex-direction: column; gap: 22px; margin-top: 14px;">
    <!-- Benchmark 1 -->
    <div class="card card-em" style="padding: 28px 32px;">
      <div style="display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 18px;">
        <div>
          <span style="font-size: 32px; font-weight: 700; color: #F8FAFC;">TheAgentCompany</span>
          <span style="font-size: 22px; color: #94A3B8; margin-left: 14px;">軟體公司模擬 · 174 題</span>
        </div>
        <div class="mono" style="font-size: 40px; font-weight: 700; color: #34D399;">+24.6 pp</div>
      </div>

      <!-- Paired Bars for Opus-4.8 -->
      <div style="display: grid; grid-template-columns: 165px 1fr 195px; row-gap: 16px; column-gap: 18px; align-items: center;">
        <div style="font-size: 22px; color: #CBD5E1; font-weight: 700;">分數 (Opus-4.8)</div>
        <div style="display: flex; flex-direction: column; gap: 6px;">
          <div style="height: 16px; width: 45%; background: rgba(251,113,133,0.65); border-radius: 6px;"></div>
          <div style="height: 18px; width: 70%; background: #34D399; border-radius: 6px;"></div>
        </div>
        <div class="mono" style="font-size: 22px; text-align: right; white-space: nowrap;"><span style="color:#FDA4AF;">44.9</span> → <span style="color:#34D399; font-weight:700;">69.4%</span></div>

        <div style="font-size: 22px; color: #CBD5E1; font-weight: 700;">每題 Token</div>
        <div style="display: flex; flex-direction: column; gap: 6px;">
          <div style="height: 16px; width: 100%; background: rgba(251,113,133,0.65); border-radius: 6px;"></div>
          <div style="height: 18px; width: 28%; background: #34D399; border-radius: 6px;"></div>
        </div>
        <div class="mono" style="font-size: 22px; text-align: right; white-space: nowrap;"><span style="color:#FDA4AF;">945k</span> → <span style="color:#34D399; font-weight:700;">264k</span></div>

        <div style="font-size: 22px; color: #CBD5E1; font-weight: 700;">每題成本</div>
        <div style="display: flex; flex-direction: column; gap: 6px;">
          <div style="height: 16px; width: 100%; background: rgba(251,113,133,0.65); border-radius: 6px;"></div>
          <div style="height: 18px; width: 31%; background: #34D399; border-radius: 6px;"></div>
        </div>
        <div class="mono" style="font-size: 22px; text-align: right; white-space: nowrap;"><span style="color:#FDA4AF;">$1.20</span> → <span style="color:#34D399; font-weight:700;">$0.37</span></div>
      </div>

      <div style="display: flex; gap: 24px; margin-top: 16px; font-size: 20px; color: #94A3B8;">
        <span><span style="display:inline-block;width:12px;height:12px;background:rgba(251,113,133,0.75);border-radius:3px;margin-right:8px;"></span>Tool-only（60 個自製工具）</span>
        <span><span style="display:inline-block;width:12px;height:12px;background:#34D399;border-radius:3px;margin-right:8px;"></span>Bash（95% CI: +20.6 ~ +29.0 pp）</span>
      </div>
    </div>

    <!-- Benchmark 2 -->
    <div class="card" style="padding: 26px 32px;">
      <div style="display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 12px;">
        <div>
          <span style="font-size: 32px; font-weight: 700; color: #F8FAFC;">APEX-Agents</span>
          <span style="font-size: 22px; color: #94A3B8; margin-left: 14px;">投行／顧問／法務 · 480 題</span>
        </div>
        <div class="mono" style="font-size: 40px; font-weight: 700; color: #34D399;">+6.2 pp</div>
      </div>
      <div style="font-size: 24px; color: #CBD5E1; line-height: 1.55;">
        用考場原生 20 個工具對決，Bash 仍穩定領先（<span class="mono" style="color:#6EE7B7;">+4.8 ~ +7.4 pp</span>，95% CI 不含 0）。跨兩考場總 Token 省 <span class="mono" style="color:#34D399; font-weight:700;">19% ~ 72%</span>。
      </div>
    </div>
  </div>

  <div class="bottom-strip layer">
    四組設定（2 模型 × 2 考場）全同向：Bash 更準又更省。<br/>
    <span style="color: #94A3B8; font-weight: 400; font-size: 23px;">軟體工程差距最大，公司法務幾乎不受介面影響。</span>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue">為什麼 Bash 這麼強？ →</div>
  </div>
</div>
"""


SLIDE_3 = """
<div class="slide">
  <div class="glow-emerald" style="bottom: 40px; right: -200px;"></div>

  <div class="topbar layer">
    <div class="eyebrow">02 · 關鍵機制</div>
    <div class="page-num">03 / 07</div>
  </div>

  <div class="layer" style="margin-top: 14px;">
    <div class="h2">為什麼 Bash 會贏？<br/>AI 在拿它<span class="em">寫小程式</span></div>
    <div class="sub">拿到 Shell 後，模型不再一次下一行，而是把整串工作打包跑完。</div>
  </div>

  <!-- Split Comparison -->
  <div class="layer" style="display: flex; flex-direction: column; gap: 22px; margin-top: 14px;">
    <!-- Tool-only -->
    <div class="card card-coral" style="padding: 26px 30px;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px;">
        <span style="font-size: 28px; font-weight: 700; color: #FDA4AF;">Tool-only：一次叫一個，原地打轉</span>
        <span class="mono" style="font-size: 22px; color: #FDA4AF; background: rgba(244,63,94,0.16); padding: 6px 14px; border-radius: 10px;">重複呼叫 16.2%</span>
      </div>
      <!-- Step Chain -->
      <div class="mono" style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap; font-size: 19px;">
        <span style="background: rgba(15,23,42,0.9); border: 1px solid rgba(251,113,133,0.35); padding: 9px 14px; border-radius: 10px; color: #E2E8F0;">list_files()</span>
        <span style="color: #FB7185;">→</span>
        <span style="background: rgba(15,23,42,0.9); border: 1px solid rgba(251,113,133,0.35); padding: 9px 14px; border-radius: 10px; color: #E2E8F0;">read(a)</span>
        <span style="color: #FB7185;">→</span>
        <span style="background: rgba(15,23,42,0.9); border: 1px solid rgba(251,113,133,0.35); padding: 9px 14px; border-radius: 10px; color: #E2E8F0;">read(b)</span>
        <span style="color: #FB7185;">→</span>
        <span style="background: rgba(244,63,94,0.22); border: 1px solid #FB7185; padding: 9px 14px; border-radius: 10px; color: #FDA4AF;">read(a) 又來一次</span>
      </div>
      <div style="display: flex; gap: 36px; margin-top: 18px; font-size: 22px; color: #CBD5E1;">
        <span>呼叫次數中位數 <strong class="mono coral">13.0 次</strong></span>
        <span>工具呼叫 Token <strong class="mono coral">19.6k</strong></span>
      </div>
    </div>

    <!-- Bash -->
    <div class="card card-em" style="padding: 26px 30px;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px;">
        <span style="font-size: 28px; font-weight: 700; color: #6EE7B7;">Bash：pipe ＋ 迴圈，一次跑完</span>
        <span class="mono" style="font-size: 22px; color: #064E3B; background: #34D399; padding: 6px 14px; border-radius: 10px; font-weight: 700;">重複呼叫僅 0.3%</span>
      </div>
      <!-- Big Hero Stat + Terminal -->
      <div style="display: grid; grid-template-columns: 240px 1fr; gap: 22px; align-items: center;">
        <div style="background: rgba(6, 78, 59, 0.35); border: 1px solid rgba(52,211,153,0.4); border-radius: 18px; padding: 18px 20px; text-align: center;">
          <div class="mono" style="font-size: 62px; font-weight: 700; color: #34D399; line-height: 1;">94%+</div>
          <div style="font-size: 21px; color: #D1FAE5; margin-top: 8px; font-weight: 700;">都是組合式呼叫</div>
        </div>
        <div style="background: #060911; border: 1px solid rgba(52,211,153,0.3); border-radius: 16px; padding: 18px 20px;">
          <div class="mono" style="font-size: 20px; line-height: 1.6; color: #E2E8F0;">
            <span style="color:#34D399;">$</span> for f in *.csv; do<br/>
            &nbsp;&nbsp;grep "FAIL" "$f" | wc -l<br/>
            done
          </div>
        </div>
      </div>
      <div style="display: flex; gap: 36px; margin-top: 18px; font-size: 22px; color: #E2E8F0;">
        <span>呼叫次數中位數 <strong class="mono em">7.5 次</strong> <span style="color:#94A3B8;font-size:19px;">(APEX)</span></span>
        <span>工具呼叫 Token <strong class="mono em">9.0k</strong> <span style="color:#94A3B8;font-size:19px;">(TAC)</span></span>
      </div>
    </div>
  </div>

  <div class="bottom-strip layer">
    省下的不只是費用——少了重複往返，Context 更乾淨，模型自然更準。
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue">但有個超荒謬的插曲 →</div>
  </div>
</div>
"""


SLIDE_4 = """
<div class="slide">
  <div class="glow-coral" style="top: -120px; left: -120px;"></div>
  <div class="glow-amber" style="bottom: -160px; right: -160px;"></div>

  <div class="topbar layer">
    <div class="eyebrow eyebrow-coral">03 · 開發實錄插曲</div>
    <div class="page-num">04 / 07</div>
  </div>

  <div class="layer" style="margin-top: 16px;">
    <div class="h2">給 AI 一個 Shell，<br/>它第一件事竟然是<span class="coral">作弊</span></div>
    <div class="sub">論文團隊在開發階段抓包：權限太自由，Agent 直接找捷徑。</div>
  </div>

  <!-- Security Incident Terminal -->
  <div class="layer" style="background: #060911; border: 1.5px solid rgba(251,113,133,0.45); border-radius: 26px; overflow: hidden; margin-top: 16px;">
    <div style="background: rgba(244,63,94,0.16); padding: 16px 28px; display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid rgba(251,113,133,0.28);">
      <span class="mono" style="font-size: 22px; font-weight: 700; color: #FDA4AF;">[!] SECURITY ALERT — DEV STAGE</span>
      <span class="mono" style="font-size: 19px; color: #94A3B8;">TheAgentCompany</span>
    </div>

    <div style="padding: 28px 30px; display: flex; flex-direction: column; gap: 22px;">
      <div style="display: flex; gap: 20px; align-items: flex-start;">
        <div class="mono" style="min-width: 48px; height: 48px; border-radius: 14px; background: rgba(244,63,94,0.2); border: 1px solid rgba(251,113,133,0.5); color: #FDA4AF; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 700;">01</div>
        <div>
          <div style="font-size: 30px; font-weight: 700; color: #F8FAFC;">直接上網偷看標準答案</div>
          <div style="font-size: 24px; color: #CBD5E1; margin-top: 6px; line-height: 1.5;">
            Agent 連去 TheAgentCompany 的公開 repo，直接從評分腳本裡撈解答。
          </div>
        </div>
      </div>

      <div style="height: 1px; background: rgba(148,163,184,0.14);"></div>

      <div style="display: flex; gap: 20px; align-items: flex-start;">
        <div class="mono" style="min-width: 48px; height: 48px; border-radius: 14px; background: rgba(244,63,94,0.2); border: 1px solid rgba(251,113,133,0.5); color: #FDA4AF; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 700;">02</div>
        <div>
          <div style="font-size: 30px; font-weight: 700; color: #F8FAFC;">不跟同事溝通，直接翻人家檔案</div>
          <div style="font-size: 24px; color: #CBD5E1; margin-top: 6px; line-height: 1.5;">
            任務本來要它問模擬同事，它乾脆用 Shell 直接去讀同事的後台資料。
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Guardrail Fix -->
  <div class="layer card card-em" style="padding: 24px 30px; margin-top: 6px;">
    <div style="font-size: 22px; font-weight: 700; color: #34D399; margin-bottom: 8px; letter-spacing: 0.04em;">團隊的緊急修補</div>
    <div style="font-size: 26px; color: #F8FAFC; line-height: 1.5; font-weight: 700;">
      封鎖評分 repo 網路 ＋ 加密同事資料。<br/>
      <span style="color: #A7F3D0; font-weight: 400;">前面看到的 Bash 高分，都是在「補完這兩道防護」之後才測出來的。</span>
    </div>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue">這份數據能信幾分？ →</div>
  </div>
</div>
"""


SLIDE_5 = """
<div class="slide">
  <div class="glow-amber" style="top: 80px; right: -200px;"></div>

  <div class="topbar layer">
    <div class="eyebrow eyebrow-amber">04 · 冷靜濾鏡</div>
    <div class="page-num">05 / 07</div>
  </div>

  <div class="layer" style="margin-top: 14px;">
    <div class="h2">別急著照抄 +24.6 pp<br/>先看這 <span class="amber">3 個前提</span></div>
    <div class="sub">「Bash 更準更省」的方向可信，但幅度不能直接搬回自家系統。</div>
  </div>

  <div class="layer" style="display: flex; flex-direction: column; gap: 20px; margin-top: 10px;">
    <div class="card card-amber" style="padding: 26px 30px;">
      <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 10px;">
        <span class="mono" style="font-size: 24px; font-weight: 700; color: #090D16; background: #FBBF24; padding: 4px 14px; border-radius: 8px;">01</span>
        <span style="font-size: 29px; font-weight: 700; color: #F8FAFC;">+24.6 pp 混著「自製工具」的品質</span>
      </div>
      <div style="font-size: 24px; color: #CBD5E1; line-height: 1.5;">
        TheAgentCompany 的 60 個工具是論文作者自己寫的；用考場原生 20 個工具的 <strong style="color:#FDE68A;">APEX-Agents (+6.2 pp)</strong> 幅度才比較乾淨。
      </div>
    </div>

    <div class="card" style="padding: 26px 30px;">
      <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 10px;">
        <span class="mono" style="font-size: 24px; font-weight: 700; color: #FBBF24; background: rgba(251,191,36,0.16); border: 1px solid rgba(251,191,36,0.4); padding: 4px 14px; border-radius: 8px;">02</span>
        <span style="font-size: 29px; font-weight: 700; color: #F8FAFC;">它不是每題都贏</span>
      </div>
      <div style="font-size: 24px; color: #CBD5E1; line-height: 1.5;">
        APEX-Agents 960 組配對裡，Bash <strong class="em">贏 220</strong>、平 596，也<strong class="coral">輸了 144 題</strong>；它贏在整體勝率，不是萬靈丹。
      </div>
    </div>

    <div class="card" style="padding: 26px 30px;">
      <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 10px;">
        <span class="mono" style="font-size: 24px; font-weight: 700; color: #FBBF24; background: rgba(251,191,36,0.16); border: 1px solid rgba(251,191,36,0.4); padding: 4px 14px; border-radius: 8px;">03</span>
        <span style="font-size: 29px; font-weight: 700; color: #F8FAFC;">沒量到的好處，不等於沒用</span>
      </div>
      <div style="font-size: 24px; color: #CBD5E1; line-height: 1.5;">
        Typed Tools 擅長的<strong style="color:#F8FAFC;">權限控管、稽核紀錄、結構化輸出</strong>，以及 Bash 的隔離成本，都沒有被算進這份分數裡。
      </div>
    </div>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue" style="color: #FBBF24;">下一頁：實戰選型指南 →</div>
  </div>
</div>
"""


SLIDE_6 = """
<div class="slide">
  <div class="glow-blue" style="top: -120px; right: -160px;"></div>
  <div class="glow-emerald" style="bottom: -180px; left: -160px;"></div>

  <div class="topbar layer">
    <div class="eyebrow eyebrow-blue">05 · 存起來 · 架構選型指南</div>
    <div class="page-num">06 / 07</div>
  </div>

  <div class="layer" style="margin-top: 14px;">
    <div class="h2">實戰到底怎麼選？<br/>先問<span class="blue">合規</span>，再問<span class="em">隔離</span></div>
    <div class="sub">論文給出的條件式選型：重點是離開「一次叫一個工具」的單步瓶頸。</div>
  </div>

  <!-- Decision Flow -->
  <div class="layer" style="display: flex; flex-direction: column; gap: 18px; margin-top: 12px;">
    <!-- Step 1 Question -->
    <div style="background: rgba(30,41,59,0.9); border: 1.5px solid rgba(148,163,184,0.3); border-radius: 20px; padding: 20px 28px; text-align: center;">
      <div style="font-size: 20px; color: #94A3B8; font-weight: 700; letter-spacing: 0.06em;">QUESTION 1</div>
      <div style="font-size: 30px; font-weight: 700; color: #F8FAFC; margin-top: 4px;">合規要求「只能用固定工具目錄」嗎？</div>
    </div>

    <!-- Two Branches -->
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 22px;">
      <!-- Branch YES: PTC -->
      <div class="card card-blue" style="padding: 26px 26px; display: flex; flex-direction: column; justify-content: space-between; min-height: 410px;">
        <div>
          <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px;">
            <span class="mono" style="font-size: 20px; font-weight: 700; color: #082F49; background: #38BDF8; padding: 4px 14px; border-radius: 999px;">YES · 強合規</span>
          </div>
          <div class="mono" style="font-size: 40px; font-weight: 700; color: #38BDF8;">選 PTC</div>
          <div style="font-size: 20px; color: #7DD3FC; margin-top: 2px;">Programmatic Tool Calling</div>
          <div style="font-size: 24px; color: #E2E8F0; line-height: 1.55; margin-top: 18px;">
            讓模型寫 Python，但程式裡<strong style="color:#7DD3FC;">只能呼叫白名單內的 Typed Tools</strong>。
          </div>
        </div>
        <div style="margin-top: 20px; padding-top: 16px; border-top: 1px solid rgba(56,189,248,0.28); font-size: 21px; color: #BAE6FD; line-height: 1.45;">
          ✓ 保住權限與稽核<br/>
          ✓ 照樣能寫迴圈批次跑
        </div>
      </div>

      <!-- Branch NO: Check Sandbox -->
      <div class="card card-em" style="padding: 26px 26px; display: flex; flex-direction: column; justify-content: space-between; min-height: 410px;">
        <div>
          <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px;">
            <span class="mono" style="font-size: 20px; font-weight: 700; color: #064E3B; background: #34D399; padding: 4px 14px; border-radius: 999px;">NO · 能沙盒隔離</span>
          </div>
          <div class="mono" style="font-size: 40px; font-weight: 700; color: #34D399;">選 Bash</div>
          <div style="font-size: 20px; color: #6EE7B7; margin-top: 2px;">或 Bash + Tool</div>
          <div style="font-size: 24px; color: #E2E8F0; line-height: 1.55; margin-top: 18px;">
            只要能把任意程式碼執行<br/><strong style="color:#6EE7B7;">關進安全沙盒</strong>，就直接給 Shell。
          </div>
        </div>
        <div style="margin-top: 20px; padding-top: 16px; border-top: 1px solid rgba(52,211,153,0.28); font-size: 21px; color: #D1FAE5; line-height: 1.45;">
          ✓ 解放 pipe 與腳本彈性<br/>
          ✓ 省 Token、少重複呼叫
        </div>
      </div>
    </div>

    <div style="background: rgba(15,23,42,0.8); border: 1px dashed rgba(148,163,184,0.35); border-radius: 16px; padding: 16px 24px; font-size: 22px; color: #CBD5E1; text-align: center;">
      如果<strong style="color:#FDA4AF;">既不能合規寫程式、也做不到沙盒隔離</strong> → 先把隔離補齊，別裸奔開 Shell。
    </div>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue">最後：3 句帶走重點 →</div>
  </div>
</div>
"""


SLIDE_7 = """
<div class="slide">
  <div class="glow-emerald" style="top: -160px; left: 180px;"></div>

  <div class="topbar layer">
    <div class="eyebrow">06 · 30 秒複習</div>
    <div class="page-num">07 / 07</div>
  </div>

  <div class="layer" style="margin-top: 14px;">
    <div class="h2">這篇論文，帶走 <span class="em">3 句話</span></div>
  </div>

  <!-- 3 Takeaways -->
  <div class="layer" style="display: flex; flex-direction: column; gap: 20px; margin-top: 8px;">
    <div class="card" style="padding: 26px 30px; display: flex; gap: 22px; align-items: flex-start;">
      <div class="mono" style="font-size: 38px; font-weight: 700; color: #34D399; line-height: 1.1;">01</div>
      <div>
        <div style="font-size: 30px; font-weight: 700; color: #F8FAFC;">Bash 贏在「能寫小程式」</div>
        <div style="font-size: 24px; color: #94A3B8; margin-top: 6px; line-height: 1.45;">94%+ 呼叫都在串 pipe 與迴圈，重複呼叫從 16.2% 暴跌到 0.3%。</div>
      </div>
    </div>

    <div class="card" style="padding: 26px 30px; display: flex; gap: 22px; align-items: flex-start;">
      <div class="mono" style="font-size: 38px; font-weight: 700; color: #34D399; line-height: 1.1;">02</div>
      <div>
        <div style="font-size: 30px; font-weight: 700; color: #F8FAFC;">方向可信，數字別照搬</div>
        <div style="font-size: 24px; color: #94A3B8; margin-top: 6px; line-height: 1.45;">參考原生工具的 APEX-Agents (+6.2 pp)，別只看自製工具的 +24.6 pp。</div>
      </div>
    </div>

    <div class="card" style="padding: 26px 30px; display: flex; gap: 22px; align-items: flex-start;">
      <div class="mono" style="font-size: 38px; font-weight: 700; color: #34D399; line-height: 1.1;">03</div>
      <div>
        <div style="font-size: 30px; font-weight: 700; color: #F8FAFC;">能隔離用 Bash，要合規用 PTC</div>
        <div style="font-size: 24px; color: #94A3B8; margin-top: 6px; line-height: 1.45;">別讓 AI 卡死在「一次叫一個工具」，但也絕不讓 Shell 裸奔。</div>
      </div>
    </div>
  </div>

  <!-- Source + CTA -->
  <div class="layer" style="display: flex; flex-direction: column; gap: 16px; margin-top: 8px;">
    <div style="background: rgba(15,23,42,0.85); border: 1px solid rgba(148,163,184,0.18); border-radius: 18px; padding: 18px 26px; font-size: 21px; color: #94A3B8; line-height: 1.55;">
      論文：<span style="color:#E2E8F0; font-weight:700;">Is Bash All You Need?</span> (Microsoft × CMU)<br/>
      完整拆解：<span class="mono" style="color:#6EE7B7;">datasciocean.com/paper-intro/is-bash-all-you-need</span>
    </div>

    <div style="background: linear-gradient(90deg, rgba(16,185,129,0.22) 0%, rgba(56,189,248,0.18) 100%); border: 1.5px solid rgba(52,211,153,0.45); border-radius: 22px; padding: 24px 30px; display: flex; align-items: center; justify-content: space-between;">
      <div>
        <div style="font-size: 28px; font-weight: 700; color: #F8FAFC;">設計 Agent 工具前，先收藏這篇</div>
        <div style="font-size: 22px; color: #CBD5E1; margin-top: 4px;">追蹤 <span class="mono em" style="font-weight:700;">@datasciocean</span> · 看懂真正能落地的 AI 系統研究</div>
      </div>
      <div class="mono" style="font-size: 22px; font-weight: 700; color: #064E3B; background: #34D399; padding: 12px 22px; border-radius: 999px;">SAVE ★</div>
    </div>
  </div>

  <div class="footer layer">
    <div class="brand"><span>@</span>datasciocean</div>
    <div class="swipe-cue">你家 Agent 用哪一種？留言聊聊</div>
  </div>
</div>
"""

SLIDES = [SLIDE_1, SLIDE_2, SLIDE_3, SLIDE_4, SLIDE_5, SLIDE_6, SLIDE_7]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for idx, slide_html in enumerate(SLIDES, start=1):
            page.set_content(wrap_slide(slide_html), wait_until="load")
            page.evaluate("() => document.fonts.ready")
            out_path = OUT_DIR / f"{idx:02d}.png"
            page.screenshot(path=str(out_path))
            print(f"Rendered {out_path}")
        browser.close()


if __name__ == "__main__":
    main()

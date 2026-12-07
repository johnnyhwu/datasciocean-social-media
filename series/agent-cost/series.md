---
id: agent-cost
name: "AI Coding Agent 帳單拆解"
philosophy: series/agent-cost/philosophy.md   # Dark Ledger Editorial × Bento（帳單收據、逐回合成本條、熔斷開關）
color: obsidian-coral   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet、obsidian-cyan、obsidian-amber）
style: dark-ledger-bento
renderer: series/agent-cost/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/agent-cost/render_slides.py <spec.json>
members:
  - concept: agent-cost-cache-read-dominates
    planned_title: AI 寫 code 的帳單，大頭不是寫 code
    summary: 成本幾乎全由 input 驅動：歷史每一輪都被重讀，單價最便宜的 cache read 反而是帳單主角
  - concept: agent-cost-high-spend-failure-signal
    also: [agent-cost-upfront-quote-unreliable]
    planned_title: 同一題重跑，AI 帳單可以差 30 倍
    summary: 多花的 token 沒換到更高成功率，人和 AI 也估不準價；改用熔斷與風險分級管預算
hashtag: CodingAgent
status: locked
members_locked: true   # 2026-12-07 人 review 兩則成品後接受系列名、各則標題與 hook（state.py ready --hook-accepted）
---

# AI Coding Agent 帳單拆解

來源文章：`coding-agents-spend-your-money`（3 張卡，全部用上，做成 2 則）。
文章標題：AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解
網址：https://datasciocean.com/paper-intro/coding-agents-spend-your-money/

## 規劃備忘（2026-12-06，Claude 依 AGENTS.md 規則 12 與 batch-and-publish.md §1 第 4 點「多卡彈性合併」決定）

- **3 張卡 → 2 則**，三張卡的重要觀念都有位置：
  1. `agent-cost-cache-read-dominates`（單卡）：回答「錢花在哪」。量級（3500 倍、153.85 比 1）→ 為什麼最便宜的 cache read 變最大塊（append-only 每輪重讀、1 元／80 元假設例子）→ 逐回合帳單的基線與尖峰 → 對應的防禦（Context 垃圾回收）。這張卡自己就有完整的「發現 → 機制 → 防禦」，密度夠撐一則，也是工程師最想收藏的「帳單解剖」。
  2. `agent-cost-high-spend-failure-signal` ＋ `agent-cost-upfront-quote-unreliable`：都在回答「花多少控得住嗎」。兩張卡共用同一個起點（同一題重跑可差 30 倍），前者說多花不等於做得好（鬼打牆、該熔斷），後者說事前也估不準（人類難度標籤、模型自我估價都不準，估價還可能比施工貴）；分開發，第一則只有「熔斷」沒有「為什麼不先報價」，第二則會重講一次 30 倍。合在一起，結尾的兩招（熔斷器＋兩階段風險分級）剛好一招管執行中、一招管開工前。
- 順序：錢花在哪 → 花多少控得住嗎。第 1 則講完帳單結構，第 2 則不回頭重講 cache read。
- 用語：token、input、output、cache read、context、prompt、agent 直接用（讀者是工程師）；「重讀歷史」統一指 cache read；「熔斷」統一指中斷執行；pending 的主張（各模型三群散佈圖、共同失敗子集、先天行為慣性、cache read 在五階段都最大）一律不用。
- 視覺：Dark Ledger Editorial × Bento（philosophy.md），兩則同一套模板 `render_slides.py`。

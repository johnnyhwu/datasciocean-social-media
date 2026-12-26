---
id: harness-tax
name: "Coding Agent 外殼實測"
philosophy: series/harness-tax/philosophy.md   # Dark Invoice Editorial × Bento（同一顆模型、兩張帳單、token 堆疊條、開關面板）
color: obsidian-lime   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet、obsidian-cyan、obsidian-amber、obsidian-coral、obsidian-indigo）
style: dark-invoice-bento
renderer: series/harness-tax/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/harness-tax/render_slides.py <spec.json>
members:
  - concept: harness-tax-success-model-cost-harness
    also: [harness-tax-three-cost-sinks]
    planned_title: 同一個 AI 模型換個外殼，帳單差 5.1 倍
    summary: 換外殼幾乎動不了成功率，卻動得了帳單；短任務燒在沒用到的工具定義，長任務燒在重送的歷史
  - concept: harness-component-ablations
    planned_title: 叫 AI 開 Subagent 分工，成本直接飆 3～24 倍
    summary: 一次只改一個開關：自動派工讓成本暴增、時間也沒省；把工具輸出截緊才真的省到錢
  - concept: compaction-threshold-escape-valve
    planned_title: 提早壓縮上下文想省錢，反而更貴更慢？
    summary: 把壓縮門檻調低，輪數與輸出變多、快取跟著失效；壓縮是快爆掉時的逃生閥，不是省錢鈕
  - concept: harness-system-failure-modes
    planned_title: AI 寫程式卡死 7.5 小時，問題不在模型
    summary: 請求大小、指令逾時、該留的行程、傳給子代理的規則：模型顧不到的系統基本功要靠外殼補
hashtag: AgentHarness
recap: false   # 沿用 A9（人 2026-12-13 always-on 定的原則）：每則零前情提要，第 2 張直接給可收藏清單
members_locked: true   # 2026-12-26 人 review 4 則成品後接受並鎖定
status: ready   # 2026-12-22 審查全過、已排程（日期看 `state.py schedule list`）
---

# Coding Agent 外殼實測

來源文章：`harness-tax`（5 張卡，全部用上，做成 4 則）。
文章標題：Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍
網址：https://datasciocean.com/paper-intro/harness-tax/

## 規劃備忘

### 2026-12-21 初版（A9 零前情提要＋白話痛點；同時套用 A3、A4、A5、A6）

- **5 張卡 → 4 則**：
  1. `harness-tax-success-model-cost-harness` ＋ `harness-tax-three-cost-sinks`（9 張）：同一個模型換外殼帳單差 5.1 倍 → 清單 → 72 組對照 → 換模型 vs 換外殼 → 外殼稅 2.0 倍例子 → 短任務的工具定義 → 長任務的重送歷史 → 冷靜濾鏡 → 帶走。成本黑洞卡的「為什麼貴」正是主卡封面承諾的答案，分開發第 1 則只剩數字、第 2 則要重講外殼是什麼，所以合併。成本黑洞卡的 Subagent 段落（Sol 63 次全開、73% 重讀）留在這則的清單與冷靜濾鏡，不另開。
  2. `harness-component-ablations`（8 張）：開 Subagent 成本 3～24 倍 → 清單 → 一次只改一個開關 → 成本倍率 → 子代理失控現場 → 工具輸出截緊 → 冷靜濾鏡 → 帶走。
  3. `compaction-threshold-escape-valve`（8 張）：提早壓縮反而貴又慢 → 清單 → 壓縮是什麼 → 四種門檻成績 → 帳單拆解 → 64.8K 反覆壓縮 → 不壓縮的 1M 視窗 → 帶走。
  4. `harness-system-failure-modes`（8 張）：卡死 7.5 小時 → 清單 → 圖片撐爆請求 → 指令沒有逾時 → 收尾太乾淨 → 規則沒傳給子代理 → 太早收工與拒答重試 → 帶走。
- 每則封面與 Threads 第一句自帶「AI／Coding Agent」＋具體數字或痛點；第 2 張都是可收藏清單（A5）；不放前情提要（`recap: false`）。
- hook 樣態：反直覺斷言 → 數字落差 → 讀者疑問 → 情境痛點（前一個系列 clm 最後一則是數字落差，第 1 則避開）。
- 用語：Harness 一律寫「外殼」，每則第一次出現用「包在模型外面、替它管工具與上下文的程式」白話帶過；Subagent 第一次出現寫「主代理派出去的子代理」；Holm 校正寫「門檻收緊後」；SWE-bench Lite、TB2 只當題組名稱，第一次出現說是短任務或長任務。

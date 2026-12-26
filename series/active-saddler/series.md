---
id: active-saddler
name: "Agent 外殼優化：先修哪一題"
philosophy: series/active-saddler/philosophy.md   # Dark Triage Editorial × Bento（同一份預算、先修哪一題：分診時間軸、以隨機順序為 0 的差距條）
color: obsidian-rose   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet、obsidian-cyan、obsidian-amber、obsidian-coral、obsidian-indigo、obsidian-lime、obsidian-sky）
style: dark-triage-bento
renderer: series/active-saddler/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/active-saddler/render_slides.py <spec.json>
members:
  - concept: activesaddler-curriculum-overview-results
    also: [activesaddler-cost-per-patch-vs-accuracy]
    planned_title: 同樣練到 58.5%，題目隨機排要花 4.6 倍的錢
    summary: 只換掉每輪挑哪幾題，準確率多 4.4% 與 7.5%；每個補丁變貴，達到同樣準確率卻花得少很多
  - concept: activesaddler-llm-arm-scoring
    also: [activesaddler-failure-pattern-arms]
    planned_title: Agent 重跑過關，不代表弱點修好了
    summary: 按失敗症狀追蹤弱點，再讓 LLM 讀完整證據評分，分得出真修好與運氣好
  - concept: activesaddler-explore-pull-draw
    planned_title: 該回頭修舊 bug，還是去找新 bug？
    summary: 看手上還剩多少沒修好的弱點決定，不要寫死每幾輪探索一次；修好的也要低頻抽檢
hashtag: AgentHarness
recap: false   # 沿用 A9（人 2026-12-13 always-on 定的原則）：每則零前情提要，第 2 張直接給可收藏清單
members_locked: true   # 2026-12-26 人 review 3 則成品後接受並鎖定
status: ready   # 2026-12-26 審查全過、已排程（日期看 `state.py schedule list`）
---

# Agent 外殼優化：先修哪一題

來源文章：`active-saddler`（5 張卡，全部用上，合併成 3 則）。
文章標題：ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題
網址：https://datasciocean.com/paper-intro/active-saddler/

## 規劃備忘

### 2026-12-26 初版（A9 零前情提要＋白話痛點；同時套用 A3、A4、A5、A6）

- **5 張卡 → 3 則**（`batch-and-publish.md` §1 多卡彈性合併）：
  1. 主卡 `activesaddler-curriculum-overview-results` ＋ 併入 `activesaddler-cost-per-patch-vs-accuracy`：總論的主成績（只換選題多 4.4% 與 7.5%、先易後難幾乎贏不了隨機）和「每個補丁變貴、達到同樣準確率卻省很多」是同一個問題的兩面（值不值得多花調度費），成本卡單獨成則只剩一張圖的份量，所以合併；封面用成本落差當 hook，主成績當證據。
  2. 主卡 `activesaddler-llm-arm-scoring` ＋ 併入 `activesaddler-failure-pattern-arms`：評分卡的「過關不等於修好」要先知道「失敗模式」是什麼（臂卡定義），兩張分開發都要重講一次定義，後半段也都在講 tnxtee／4bytkx／P8 這幾個案例，所以合併；主軸是「過關≠修好」，失敗模式的粒度與盲抽是前半段的工具。
  3. `activesaddler-explore-pull-draw`：修舊傷還是探新雷，加上兩條防退化抽檢路徑，是維護評測集可以直接借用的做法，單獨一則。
- 每則封面與 Threads 第一句自帶「AI Agent」＋具體數字或痛點；第 2 張都是可收藏清單（A5）；不放前情提要（`recap: false`）。
- hook 樣態：數字落差 → 反直覺斷言 → 讀者疑問（前一個系列 harness-design 最後一則是反直覺斷言，第 1 則避開）。
- 用語：Harness 寫「外殼」，每則第一次出現白話帶過（包在模型外面的 Prompt、工具介面與控制邏輯）；臂寫「失敗模式」（從失敗紀錄整理出的一種失敗症狀），只在第 2 則解釋一次 bandit 的「臂」；PULL 寫「回頭修」、DRAW 寫「探新題」，英文只在第一次出現放在後面；rollout 寫「跑一次任務」；準確率差距寫 %，補充寫清楚是誰減誰；「訓練題」寫「訓練集的題目」（`config/terms.yaml`）。

### 2026-12-26 審查結果

- 忠實者：第 1、2 則 2 輪通過（第 3 輪只複審第 7 張／第 3 張的小改）；第 3 則 3 輪（最後一輪唯一 blocker 是 caption 導流行把五點都框成「維護評測集」，已收窄成「排修與探之前」，屬削弱語氣不重審）。讀者 2 輪、編輯 1 輪。系列層讀者測試：封面 3／4／4，三則都要、會追完（`out/active-saddler/_series-reader-test.json`）。
- 第 2、3 則以 `cite_concepts` 借用第 1 則主卡的 c3（AutoSaddler 是什麼）、c4、c13（GAIA2／TB2 是什麼），讓每則零前情提要也看得懂。
- 第 2、3 則的第 2 張清單改成以 ActiveSaddler 為主詞的「做法」（忠實者：設計參數不能寫成讀者通用準則），只有卡上有部落格判斷推廣依據的項目標琥珀標籤（盲抽可搬到任何 LLM 歸類；兩個防退化動作可借來維護評測集）。
- 沒採用的建議：編輯三則都建議把「4.4%」改成「百分點」，照 `ig-carousel.md` §4「單位」維持寫 %；主標「前半，後半」句型部分保留；「補丁」「外殼」維持系列用語。

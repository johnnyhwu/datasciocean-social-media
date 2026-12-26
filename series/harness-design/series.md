---
id: harness-design
name: "Coding Agent 外殼怎麼設計"
philosophy: series/harness-design/philosophy.md   # Dark Switchboard Editorial × Bento（同一個開關、不同模型、方向翻轉）
color: obsidian-sky   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet、obsidian-cyan、obsidian-amber、obsidian-coral、obsidian-indigo、obsidian-lime）
style: dark-switchboard-bento
renderer: series/harness-design/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/harness-design/render_slides.py <spec.json>
members:
  - concept: toolset-vs-bash-capability-crossover
    planned_title: 強模型只給一個 Bash，成本砍 53%、成功率不降反升
    summary: 工具集保護不熟 Shell 的弱模型；強模型只給 Bash，反而一條指令做完好幾步，又準又省
  - concept: context-mgmt-survival-staged-elision
    planned_title: 32k 視窗不做上下文管理，550B 強模型只剩 6.4%
    summary: 上下文管理的價值幾乎全在不爆窗；先免費刪掉肥大的工具輸出、還不夠才花錢摘要，最省錢
  - concept: planning-scaffold-vs-brake
    planned_title: 要不要叫 AI 先列計畫？弱模型救命、強模型省 30%
    summary: 同一份待辦清單，對會提早放棄的弱模型是鷹架，對驗證停不下來的強模型是煞車
  - concept: harness-design-conditional-system
    planned_title: 跑了 176 組實驗，Agent 外殼沒有標準答案
    summary: 同一個開關換個模型就翻轉；換模型前要重測，評估不能只看最後的成功率
hashtag: AgentHarness
recap: false   # 沿用 A9（人 2026-12-13 always-on 定的原則）：每則零前情提要，第 2 張直接給可收藏清單
members_locked: true   # 2026-12-26 人 review 4 則成品後接受並鎖定
status: ready   # 2026-12-23 審查全過、已排程（日期看 `state.py schedule list`）
---

# Coding Agent 外殼怎麼設計

來源文章：`harness-design-coding-agents`（4 張卡，全部用上，做成 4 則）。
文章標題：Coding Agent Harness 怎麼設計？176 組實驗拆解上下文管理、規劃與 Bash vs 工具集
網址：https://datasciocean.com/paper-intro/harness-design-coding-agents/

## 規劃備忘

### 2026-12-22 初版（A9 零前情提要＋白話痛點；同時套用 A3、A4、A5、A6）

- **4 張卡 → 4 則，各一張主卡**：總論卡 `harness-design-conditional-system` 的 c6～c8 與另外三張卡的主軸重疊，但它獨有的內容（整包評測的困境、失敗點隨能力後移、只看 Pass Rate 會誤判、固定防呆底座、證據強度）撐得起一則，而且它是另外三則的「所以呢」，所以排最後當收尾。另外三則各自借用總論卡 c4（模型、基準、176 組的定義），用 `cite_concepts`，不改總論卡的狀態。
  1. `toolset-vs-bash-capability-crossover`（9 張）：強模型只給 Bash 又準又省 → 選工具前四題 → 怎麼測 → 交叉點（三種規模的差值翻轉）→ 30B 呼叫不存在的工具 → 550B 一條指令做完好幾步 → Mistral 依任務翻轉 → 冷靜濾鏡 → 帶走。
  2. `context-mgmt-survival-staged-elision`（9 張）：32k 沒管理只剩 6.4% → 抄作業清單 → 歷史切三段 → 三塊積木與 T4 → 視窗越小越救命 → 活得夠久而已 → T4 最省錢 → 回溯幾乎沒人用 → 帶走。
  3. `planning-scaffold-vs-brake`（9 張）：要不要先列計畫 → 加計畫功能前的清單 → 計畫是什麼 → 小模型撐到第一次改檔 → 大模型知道該停 → Terminal-Bench 成本有漲有跌 → 計畫放尾端保住 Prefix Cache → 冷靜濾鏡 → 帶走。
  4. `harness-design-conditional-system`（9 張）：176 組實驗沒有標準答案 → 換模型前重測清單 → 整包比較看不出功勞 → 翻轉矩陣 → 失敗點往後移 → 只看 Pass Rate 會誤判 → 固定防呆底座 → 冷靜濾鏡 → 帶走。
- 每則封面與 Threads 第一句自帶「AI／Coding Agent」＋具體數字或工具詞；第 2 張都是可收藏清單（A5）；不放前情提要（`recap: false`）。
- hook 樣態：反直覺斷言 → 數字落差 → 讀者疑問 → 反直覺斷言（第 3、4 則之間隔了讀者疑問，batch_check 只擋相鄰同樣態）（前一個系列 harness-tax 最後一則是情境痛點，第 1 則避開）。
- 用語：Harness 一律寫「外殼」，每則第一次出現用「包在模型外面、替它管工具、上下文與歷史的程式」白話帶過；模型強弱照卡寫「弱模型 30B／強模型 550B」，第一次出現說明是同一家族 Nemotron-3 的三種規模；SWE-Bench Verified 寫「SWE-Bench（修真實 GitHub issue，全是 Python 專案）」、Terminal-Bench 寫「Terminal-Bench（命令列任務）」；成功率差距寫 %（`ig-carousel.md` §4「單位」），補充寫清楚是誰減誰。

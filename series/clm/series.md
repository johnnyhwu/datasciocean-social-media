---
id: clm
name: "讓模型自己改 Context"
philosophy: series/clm/philosophy.md   # Dark Editor Editorial × Bento（context 檔案開在編輯器裡：行號、刪除線、原地改的格子）
color: obsidian-cyan   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet）
style: dark-editor-bento
renderer: series/clm/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/clm/render_slides.py <spec.json>
members:
  - concept: clm-context-as-editable-file
    also: [context-chunk-keep-offload-compress-delete]
    planned_title: 把 context 變成一個檔案，讓模型自己改
    summary: 過去總有一件事鎖在人手裡；CLM 讓模型用 Bash 改 context，留、存檔、壓、刪、原地改自己選
  - concept: context-edit-cost-by-position
    also: [success-gated-efficiency-advantage]
    planned_title: 改 context 越前面越貴；只獎勵便宜，模型會直接放棄
    summary: 成本幾乎看要重算多少 token；教模型省錢，只能在答對的軌跡之間比成本
  - concept: clm-results-tight-budget-not-across-the-board
    also: [clm-text-steering-and-skill-evolution]
    planned_title: 論文說高 11.4%，換成絕對值約 6 點
    summary: 緊預算下以較低成本打平或稍好；預算放寬到 128K 準確率優勢消失，挑 skill 的分數不能報成績
hashtag: ContextManagement
status: planning
members_locked: true
---

# 讓模型自己改 Context

來源文章：`context-language-models`（6 張卡，全部用上，做成 3 則）。
文章標題：Context Language Models 解析：讓 agent 用 Bash 改自己的 context
網址：https://datasciocean.com/paper-intro/context-language-models/

## 規劃備忘（2026-12-02，Claude 依 AGENTS.md 規則 12 與 batch-and-publish.md §1 第 4 點「多卡彈性合併」決定）

- **6 張卡 → 3 則**，每張卡的重要觀念都有位置：
  1. `clm-context-as-editable-file` ＋ `context-chunk-keep-offload-compress-delete`：前者是方法（context 變成檔案、模型用 Bash 改、when／how 兩個維度），後者是「模型拿到這個權限後，對一塊 context 能做哪五件事」的決策表與 ContextBench。決策表的五個動作就是 CLM 比「只有摘要」多出來的選單，分開發會變成「有方法沒用法」與「有用法不知道誰能做」。主力貼文，也是 growth A1（真實系統怎麼搭）的一則；決策表是可收藏的 cheat-sheet。
  2. `context-edit-cost-by-position` ＋ `success-gated-efficiency-advantage`：都在講「成本」。前者定義成本怎麼算（prefix-reuse FLOPs：沒對上快取的要重算），後者講怎麼教模型省成本又不鼓勵放棄（只在答對的軌跡之間比）；後者的成本就是前者的公式，術語靠前者定義。
  3. `clm-results-tight-budget-not-across-the-board` ＋ `clm-text-steering-and-skill-evolution`：都是「數字怎麼讀」——摘要的 11.4% 是相對值、128K 優勢消失；skill 演化 dev 對 test、selection effect。第 2 則先定義 FLOPs，這則的「少 X% FLOPs」才看得懂，所以排最後。
- 順序：方法與用法 → 成本 → 成績怎麼讀。第 1 則不放實驗數字（留給第 3 則），只放 ContextBench 的定性結果與它的打折。
- 用語：context、harness、Bash、token、skill、subagent 直接用（讀者是工程師）；compaction 統一寫「壓成摘要」、offloading 統一寫「存到檔案」、in-place 統一寫「原地改」；live context 寫「下一輪真正餵給模型的 context」。
- 視覺：Dark Editor Editorial × Bento（philosophy.md），三則同一套模板 `render_slides.py`。

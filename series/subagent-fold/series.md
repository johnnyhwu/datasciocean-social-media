---
id: subagent-fold
name: "該不該拆 Subagent？"
philosophy: series/subagent-fold/philosophy.md   # Dark Org-Chart Editorial × Bento（傳話便條、組織圖、單一 loop 的目錄抽屜）
color: obsidian-violet   # 相鄰系列不同色（bash-agent 用 obsidian-terminal、tasteful-agent 用 obsidian-exam）
style: dark-orgchart-bento
renderer: series/subagent-fold/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/subagent-fold/render_slides.py <spec.json>
members:
  - concept: subagent-boundary-lossy-handoff
    also: [single-loop-progressive-disclosure]
    planned_title: 每拆一個 subagent，就多一次會掉細節的傳話
    summary: 交接只剩一份摘要，沒寫進去的細節就消失；知識改成按需載入後，很多時候可以折回單一 loop
  - concept: conway-law-agent-org-chart
    also: [subagent-fold-eval-gated-migration]
    planned_title: 多切一個 agent 之前，先問它是不是組織圖
    summary: 只有一個團隊時邊界還在，才有技術理由；要不要折，一次改一件事，讓 eval 逐題比對決定
  - concept: judgment-skill-hard-rules-tool-code
    planned_title: 規則寫在 prompt 是拜託，寫進 tool 才擋得住
    summary: 要判斷的交給模型與 skill，絕不能違反的寫進 tool 程式碼，固定步驟留給一般程式碼
hashtag: Subagent
status: locked
members_locked: true   # 2026-12-02 人 review 三則成品後接受系列名、各則標題與 hook
---

# 該不該拆 Subagent？

來源文章：`subagent-fold`（5 張卡，全部用上，做成 3 則）。
文章標題：該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop
網址：https://datasciocean.com/ai-concept/subagent-fold/

## 順序調整（2026-12-02）

系列讀者測試（`out/subagent-fold/_series-reader-test.json`）：原順序 1→規則→組織圖，第 2 則打斷「要不要拆」主線、第 3 則又回頭講組織圖；改成 1→組織圖→規則（先決定拆不拆與怎麼折，再講折完後元件放哪），兩則內容不變，只重渲前情提要頁。

## 規劃備忘（2026-12-02，Claude 依 AGENTS.md 規則 12 與 batch-and-publish.md §1 第 4 點「多卡彈性合併」決定）

- **5 張卡 → 3 則**，每張卡的重要觀念都有位置：
  1. `subagent-boundary-lossy-handoff` ＋ `single-loop-progressive-disclosure`：前者是「問題」（交接是有損摘要，發票例子），後者是「解法」（單一 loop＋漸進式揭露，同一個客服例子）。兩張共用同一個客服情境，分開發會變成「只有病、沒有藥」與「只有藥、不知道治什麼病」。主力貼文，也是 growth A1（真實系統怎麼分工）最直接的一則。
  2. `judgment-skill-hard-rules-tool-code`（單卡，18 條主張）：折成一個 loop 之後，router、流程、硬限制各搬去哪。卡本身密度夠撐一則，而且「規則寫 prompt 是請、寫 tool 是擋」是最能被工程師收藏的一張 cheat-sheet。
  3. `conway-law-agent-org-chart` ＋ `subagent-fold-eval-gated-migration`：都在回答「我手上這套多 agent 系統，要不要折、怎麼折」——先用 Conway 問句判斷邊界是不是組織圖，再用 eval 一次改一件事、逐題比對。三種保留 subagent 的情況兩張卡都有，合在一起講一次。
- 順序：問題與解法 → 元件搬家 → 怎麼判斷與遷移。第 1 則就講完「為什麼可以折」，後兩則不回頭重講交接有損。
- 用語：subagent、orchestrator、skill、tool、context、eval 這類詞直接用（讀者是工程師）；「有損摘要」統一叫「摘要」＋「掉細節」；單一 agent loop 統一寫「單一 loop」。
- 視覺：Dark Org-Chart Editorial × Bento（philosophy.md），三則同一套模板 `render_slides.py`。

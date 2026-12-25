# Stage 2 目前狀態（各系列的進度、發布網址、待辦）

各系列進度、發布網址與待決事項的唯一記錄處（`AGENTS.md` 不重複維護動態進度）。即時狀態以 `state.py status` 與 `out/README.md` 為準；Reels／Threads Video 的發布紀錄在 `state/*-publish-log.jsonl`（`kind: reel`／`short_video`），成效在 `growth/snapshots/` 的 `videos`。

## skillopt（已發完）

視覺「等深線」，Threads 用輪播；規劃與決定見 `series/skillopt/series.md`。
1. `skillopt-overview`（19 張，2026-10-12）：IG https://www.instagram.com/p/DeYn1j2oCAP/ 、Threads https://www.threads.com/@datasciocean/post/DeYo4JSIGcl
2. `skillopt-batch-evidence-minibatch`＋`skillopt-bounded-edit-budget`（雙卡，17 張，2026-10-13）：IG https://www.instagram.com/p/Dea5IgXIBKS/ 、Threads https://www.threads.com/@datasciocean/post/Dea6HxFICya
3. `skillopt-blind-acceptance-gate`＋`skillopt-epoch-level-control`（雙卡，17 張，2026-10-14）：IG https://www.instagram.com/p/DedaYcgk8zR/ 、Threads https://www.threads.com/@datasciocean/post/Dedbc--IMBp

## persona-aware-d2s（已發完）

視覺「一式四份」直切（`style: cards`）；3 卡 3 則不合併；hashtag `DSO_PersonaD2S`。第 1 則的定位語（人決定 A+C）：事實（EACL 2024、微調 GPT-3.5-turbo）加人口吻的一行「這個系列是在了解早期的簡報生成怎麼做」，這一行不在卡上，是人授權的放行項。新增圖型 `equation`、`quad` 的 `bars`、`dotgrid` 的 `cols`。第 1 則 `persona-d2s-task-and-pipeline`（16 張）已發布（2026-10-15）：IG https://www.instagram.com/p/DefqxZOH0Ot/ 、Threads https://www.threads.com/@datasciocean/post/DefrJYsH5nk 。第 2 則 `persona-d2s-training-design-flaws`（14 張）已發布（2026-10-16）：IG https://www.instagram.com/p/Dejx3ZWGGGt/ 、Threads https://www.threads.com/@datasciocean/post/DejyJ7bmJTr ；第 1 則 Threads 已回補（連到第 2 則）。第 3 則 `persona-d2s-what-to-borrow`（13 張）已發布（2026-10-17）：IG https://www.instagram.com/p/DelBriik7pd/ 、Threads https://www.threads.com/@datasciocean/post/DelDUocE7Zt ；第 1、2 則 Threads 已回補（連到第 3 則）。

## bradley-terry-pairwise-preference（獨立貼文，已發布）

2026-10-23，12 張：IG https://www.instagram.com/p/De0b1Udnw6Z/ 、Threads https://www.threads.com/@datasciocean/post/De0cNARn6v9 。視覺「蹺蹺板」（`standalone/bradley-terry-pairwise-preference/`，人從 S1 蹺蹺板／S2 對戰網／S3 八比二選 S1）；hook 反直覺斷言（候選 2，為了塞進兩行改了字）。人的決定：轉折張、延伸閱讀、導流連結都不放；第 5 與 6 張之間加一張 reward model 與 loss 的銜接；保留「改寫成指數」並另加逐步推導；DPO 與 InstructGPT 補作者、年份與 arXiv 短連結（`latin_allow`）。新增：`seesaw`／`hidden`／`cycle` 圖型、`pairs` 底部橫框、**LaTeX 數學式**（spec 頂層 `math: true`，KaTeX 在 `assets/katex/`；程式 A、發布程式讀 spec 都先 `untex`）。放行項：三組假設例子、第 7 張的 8 對 2 驗算（推導）、第 11 張「為什麼有這個假設」的推論句。

## decision-transformer-reward-conditioning（獨立貼文，已發布）

2026-10-21，9 張：IG https://www.instagram.com/p/DevHQBlk2nG/ 、Threads https://www.threads.com/@datasciocean/post/DevHi6skzg5 。視覺「地平線」（`standalone/decision-transformer-reward-conditioning/`）；hook 讀者疑問，人選 A 並微調。人的決定：不放 Persona-Aware-D2S 轉折張與延伸閱讀、導流行與文章連結全拿掉；老鼠走迷宮是假設的例子、PPO／DPO 的 arXiv 網址是放行項（`latin_allow`）；刪掉「多步驟威力」那張。新增：獨立貼文架構、`tokens` 圖型。

## jev-cascade（已發完；2026-10-10 的狀態）

- 系列 `jev-cascade`（JEV 串接 Judge 系列，來自文章 `jev-as-a-judge`；視覺哲學「潮線」）**5 張卡做成 3 則 post，三則都已用 API 發到 IG 與 Threads**（兩個格式都是 `published`）。系列標題（`planned_title`）是草案。
  1. `jev-cascade-overview`：IG https://www.instagram.com/p/DeLvR1goG7Z/ 、Threads https://www.threads.com/@datasciocean/post/DeMHNAeEzm2
  2. `judge-readable-vs-derive`＋`confidence-three-metrics`（雙卡，2026-10-08）：IG https://www.instagram.com/p/DeNyAsCGDTq/ 、Threads https://www.threads.com/@datasciocean/post/DeNyxyxmAFX
  3. `cascade-complementary-errors`＋`cascade-threshold-and-failure-mode`（雙卡，2026-10-10；封面「想用便宜的 Judge 幫 GPT-6 省錢？得先闖兩關！」）：IG https://www.instagram.com/p/DeTsWaOD3Pd/ 、Threads https://www.threads.com/@datasciocean/post/DeTsbyVjw9E
- 第 1、2 則發布時系列地圖列的是 4 則（第 3 則是 2026-10-10 才把最後兩張卡合併的，已發布的圖改不了）。存量（`ready`）0 則；下一則要開新系列或做獨立 post，先問人。
- **回補已完成**（2026-10-10）：第 1 則與第 2 則的 Threads 串文最後一則下面，各接了一則回覆，連到後面發布的則（`state/backfill.md` 現在是 0 項）。之後每發一則新貼文，都要再跑 `threads_publish.py backfill`（dry-run 給人看、人說「發」才發）。IG 回補、限時動態、精選集、置頂都不做。
- 模板 hash 目前是 `e6ea36d49aa3`（2026-10-10 加成對橫條圖）；前兩則記的是舊 hash，這是預期的（已發布的不重渲、`batch_check.py` 不比對）。
- 發布流程已用真實帳號跑過三次：照 `references/publish-flow.md`。已驗證的事實與還沒驗證的事項在 `instagram-publish.md`、`threads-publish.md`。
- **待人決定**：流程／分流圖版型與樣張（`design-series-visuals/references/principles.md` 八）；封面主標是否放寬成 3 行；`config/params.yaml` 的 `structure_text_max_chars` 與 `ai_tone_blacklist` 仍是初稿；Threads token 是否補上 `threads_delete` 權限（目前沒有，刪除只能手動）；hook 與副標偏好的整理（見 memory `feedback_hook_style`，人說之後再談）。

## 卡上參考圖（`figures`）的接入與 SAG 試作（2026-10-24）

上游契約（`concept-wiki/docs/card-format.md` §4.2）：主張可附 blog 的圖，圖只是參考；貼文要用就重製。這邊已同步：`cardlib.py` 讀 `figures`（缺檔報錯、sha256 核對）、程式 A 檢查 spec 的 `fig_refs`、`build_package.py` 產生 `_build/figure-review.md` 並在 caption 自動註明圖片出處、新增「重製圖審查者」（`references/figure-prompt.md`、`verify_figure.py`）、規則文件與 CLAUDE.md 規則 17、`tests/test_figures.py`、「部落格推論」新定義。新增圖型 `links`、`hops`（`tests/test_diagrams.py`）。


## SAG 系列（2026-10-24 起，進行中）

人決定（2026-10-24）：方案 1（5 卡合成 4 則：A＋B → C → D → E）與封面方向 S3「探照燈」。`series/sag/`：`series.md`（`status: planning`、已 `members_locked`（2026-10-25）；系列名「SAG：不先建圖，查詢時才連」與 `planned_title` 都是草案）、`philosophy.md`、`templates/`、`sketches/`。新視覺風格 `style: spotlight`（`render.py` 的 `sp_field`／`sp_strip`；`tests/test_spotlight_style.py`）。新圖型 `bubble`（金色泡泡圈住好幾個項目）與 `drift`（一路偏掉的路徑，純示意）（`tests/test_diagrams.py`）；2026-10-25 新增圖型 `ingest`（兩段式系統架構圖，仿論文 Figure 2：線下建索引、線上查詢；有回歸測試）；成對橫條圖有小數時整數值也顯示一位小數。
- 第 1 則 `out/sag/sag-latent-hyperedge-one-hop/`（A＋B 雙卡、19 張）spec 做完：程式 A、B 通過；重製圖審查者通過；忠實者第 1 輪 blocker 0，第 2 輪（改過的區塊）也 blocker 0；讀者與編輯建議已採用大部分易懂與圖的項目。2026-10-25 依人的 feedback 修改：封面與第 8 張補論文 arXiv（2606.15971，外部查證，非卡；2608.12129 已撤回不用）、全篇 Multi-Hop、第 3／8 張具體例子、第 9→10 張改用 `ingest` 架構圖並拿掉圖註、不標「我的想法」；之後忠實者第 3 輪 blocker 0，再改的區塊（讀者建議：SQL／實體白話、二元圖譜、例子）由忠實者第 4 輪重審。**已發布（2026-10-25）**：IG https://www.instagram.com/p/De5uaKSk-OW/ 、Threads https://www.threads.com/@datasciocean/post/De5vTr5E64N ；系列已鎖定（`members_locked`），第 2～4 則 spec 未做，發布後要做 Threads 回補。**hook 人已挑（2026-10-25，讀者疑問式「Multi-Hop 推理，一定要先建知識圖譜嗎？」）；arXiv 連結只寫網址、不寫「Wu 等人」；說明例子改為 TSMC／張忠謀；忠實者審查全過。**
- 第 2 則 `out/sag/sag-sql-vector-llm-division-and-funnel/`（單卡 C、16 張）**已發布（2026-10-26）**：IG https://www.instagram.com/p/De8MXyVGDo8/ 、Threads https://www.threads.com/@datasciocean/post/De8MzobmMZi 。hook 用候選 B（「SAG 不靠更強的模型，靠分工」）。人的 feedback 後新增：第 2 頁「前情回顧」`recap` 版型與系列地圖「標題＋細節」（細節 = `series.md` 每則 `summary`，忠實者審過）；新圖型 `roles`、`embed`、`online`、`gate`、`concat`、`joint`、`rails`（`online`／`concat` 重畫卡上 figure2，重製圖審查者通過；有回歸測試）。**待做**：第 1 則 Threads 回補（`state/backfill.md`）、第 3、4 則。
- 第 3 則 `out/sag/sag-results-and-gain-source/`（單卡 E、14 張）**已發布（2026-10-27）**：IG https://www.instagram.com/p/De-hkrKE_VA/ 、Threads https://www.threads.com/@datasciocean/post/De-h-d2k-fB 。hook 用候選 A（「SAG 贏在超邊，還是贏在 SQL？」；發布前人沒有單獨明講接受，只回「好的 可以 commit, push and publish」，之後起 `state.py ready` 會擋暫用 hook）。人的 feedback 後：Recall 一律寫英文（`terms.yaml`）、實驗頁補「所以呢」、文字不要制式（`ig-carousel.md` §4）；新圖型 `scoreboard`、`leak`、`amplify`，`hops` 加 `fade`／`shortcut`，`bubble` 加 `chain`（有回歸測試）。**待做**：第 1、2 則 Threads 回補（`state/backfill.md`）、第 4 則。第 1、2 則已發布的系列地圖仍寫舊的「找回率」，不重渲。
- 第 4 則 `out/sag/sag-tradeoffs-price-paid/`（單卡、13 張）**已發布（2026-10-28）**：IG https://www.instagram.com/p/DfCZvP4k6tz/ 、Threads https://www.threads.com/@datasciocean/post/DfCaIIyk0dJ 。hook 是人提的 F（「SAG 相較 GraphRAG 不先建圖，很省事沒錯，但要付三筆帳」）；忠實者 r6 對封面與 caption 第一行擋「範圍被放大」（相較 GraphRAG ＋ 三筆帳暗示 GraphRAG 沒有這些問題，卡上無支撐），人看過後接受爭議、維持原樣（`_build/reviews/faithful-r6.json`）。**待做**：第 1～3 則 Threads 回補（等人說「發」）。（以下為發布前紀錄）**發布包做完，待人決定（2026-10-27）**：程式 A 通過、程式 B 13/13、回歸測試 12/12、`batch_check` 通過（存量 WARN 是預期）。審查：忠實者第 1～3 輪、讀者與編輯第 1～2 輪（讀者第 3 輪）、改過的區塊由忠實者第 4 輪重審。第 1 輪初稿 15 張，依編輯建議刪掉「帳單」總結張、併掉重複的例子頁。新圖型 `receipt`（已不在這則使用）、`squeeze`、`alias`、`handoff`、`mismatch`、`ledger`（有回歸測試）；`series/sag/templates/style.css` 的 `.chip` padding 8→4（標題右緣超過小標籤左緣時，程式 B 對比度會量到小標籤的金色底線；已發布的記舊 hash 是預期）。**2026-10-28**：人指出「目前不能更新」會誤解，全篇改成「新舊衝突沒有內建／原生判斷」；人提出新 hook F「SAG 相較 GraphRAG 不先建圖，很省事沒錯，但要付三筆帳」並決定封面主標可放寬（`cover_title_max_lines: 3`；探照燈封面超過 2.5 行會縮成 56px），第 3 張補 GraphRAG 白話。**待人決定**：hook（候選在 `_build/hook-candidates.md`，目前封面是人提的 F，待人看過明講接受；第 3 則是讀者疑問式，所以候選 B 會違反相鄰）、放行項（論文網址、名詞白話補充、第 10 張假設例子、示意圖）、是否標 `ready`。發布後：`series_links.py` 並補第 1～3 則 Threads 回補連到第 4 則。
- （第 3 則的起手筆記，已完成）**第 3 則怎麼開始**（卡 `sag-results-and-gain-source`）：照 `make-social-post/SKILL.md` 從「開始前」起手；第 2 頁 `recap`（`current` 填這一則，內容來自 `series.md` 的 `summary`）、最後一頁 `series_map`（`current` 同）；`summary` 已改白話並限 ≤58 字（第 4 則要放得下 4 列，已試算）；圖像照 `CLAUDE.md`「大膽、有創意、變化多」那條，**不要沿用第 2 則的圖型當預設**（可重用，但先寫一句畫面再選）；Threads 回覆的「同系列」連結用 `series_links.py`；state 格式名是 `ig_carousel`／`threads_thread`。
- 第 2～4 則（C、D、E）還沒做；每發一則都要補 Threads 回補與「同系列」連結。

## Claude Code 系列（2026-10-28 起，進行中；視窗風格 `window`）

人決定：3 卡合成 2 則（迴圈＋權限雙卡、擴充），一則一則發；系列名「Claude Code：怎麼讓 AI 敢自己改你的程式」（2026-10-29）；hashtag `#ClaudeCode`（不加 `DSO_` 前綴）；可上網補充，但只准官方來源（`series/claude-code/research.md`）。系列已鎖定（`members_locked`，2026-10-29）。
- 第 1 則 `out/claude-code/claude-code-agentic-loop-and-tools/`（雙卡、16 張）**已發布（2026-10-29）**：IG https://www.instagram.com/p/DfDuOUJk09k/ 、Threads https://www.threads.com/@datasciocean/post/DfDupxOk16t 。hook 人挑定（讀者疑問式）。系列摘要（`series.md` 的 `summary`）已改白話，忠實者重審通過、讀者看過。
- 第 2 則 `out/claude-code/claude-code-extension-and-context/`（單卡、16 張）**已發布（2026-10-31）**：IG https://www.instagram.com/p/DfI172ND6Xv/ 、Threads https://www.threads.com/@datasciocean/post/DfI2QXrj7JH 。hook 人挑 C1。發布前官方文件 13 條補充逐條重新核對，文字沒有改版；Threads「同系列」連結已用 `series_links.py` 補上第 1 則。第 13 張 MCP 列（卡 c13 沒提載入時機，忠實者判定不矛盾但有張力）人決定照原樣發（2026-10-31）。新圖型 `sockets`、`lazy`、`hub`、`pinned`、`compact`、`sidecar`、`combo`（有回歸測試）。
- 系列 2 則全發完；第 1 則 Threads 回補（補上第 2 則連結）已於 2026-10-31 發布（reply_id 18080710904763396），`state/backfill.md` 清空。

## Cerebras RAG 系列（2026-10-31 起；沙漏風格 `hourglass`）

6 卡合成 3 則、每則雙卡；系列名「拆解 Cerebras 知識庫：資料怎麼進來，答案怎麼出去」、hashtag `#CerebrasRAG`。2026-11-01 三則（18／18／19 張）都通過審查、`ready`，`members_locked: true`。

| 則 | 觀念 | IG | Threads |
|---|---|---|---|
| 1 | `rag-narrow-waist`（＋`slack-distillation-and-bursting`） | https://www.instagram.com/p/DfM6X75kzNZ/ | https://www.threads.com/@datasciocean/post/DfM7L3Mk4a0 |
| 2 | `slack-vector-failure-orthogonal-signals`（＋`rrf-rank-fusion`） | https://www.instagram.com/p/DfQoMfAk5M2/ | https://www.threads.com/@datasciocean/post/DfQqGN0E7pE |
| 3 | `rag-planner-single-round-vs-agentic`（＋`retrieval-reasoning-decoupling`） | https://www.instagram.com/p/DfUs241E1cU/ | https://www.threads.com/@datasciocean/post/DfUtQ9NE_6k |

2026-11-01 發第 1 則；2026-11-03 發第 2 則（`series_links.py` 已補第 1 則連結；第 1 則 Threads 已回補，reply_id 18137195164732568）。2026-11-04 發第 3 則（`series_links.py` 已補第 1、2 則連結）；第 1、2 則 Threads 已回補（reply_id 17974440342156192、18016075967980030）。**系列 3 則全發完。**人的回饋整理成 `ig-carousel.md` §0b（敘事順序、主角先對照後、順序圖、敘事口吻）。

## LLM-as-a-Verifier 系列（2026-11-03 起；濃淡帶風格 `band`）

4 卡合成 3 則（人選方案 B：期望值＋G/K/C 雙卡 → PPT → 實驗怎麼讀）；系列名「拆解 LLM-as-a-Verifier：AI 怎麼替 AI 打分數」、hashtag `#LLMVerifier`（人 2026-11-03 定）。三則 spec 審查完成，`series.md` 已鎖定（2026-11-06）。

| # | 觀念 | IG | Threads |
|---|---|---|---|
| 1 | `verifier-expected-value-vs-argmax`（＋`verifier-three-knobs-g-k-c`） | https://www.instagram.com/p/DfYPlVKkwB2/ | https://www.threads.com/@datasciocean/post/DfYQGXSEyKm |
| 2 | `ppt-pivot-tournament` | https://www.instagram.com/p/DfbIBi-k-4J/ | https://www.threads.com/@datasciocean/post/DfbIeHfE8g2 |
| 3 | `verifier-results-how-to-read` | https://www.instagram.com/p/DfdwFqLE46O/ | https://www.threads.com/@datasciocean/post/DfdwdkTk3Qb |

2026-11-06 發第 1 則；2026-11-07 發第 2 則（`series_links.py` 已補第 1 則連結）。第 1 則 Threads 已回補（reply_id 17881844124631719）。2026-11-08 發第 3 則（`series_links.py` 已補第 1、2 則連結）；第 1、2 則 Threads 已回補（reply_id 18121555519955559、18004499750828828）。**系列 3 則全發完。**

## UniversalRAG 系列（2026-11-09 起；分岔軌道風格 `junction`）

2 卡 2 則，**系列完成**；人 2026-11-10 review 成品後接受系列名、標題與 hook（`members_locked: true`）。第 1 則 2026-11-10 發布：IG https://www.instagram.com/p/DfioeFskwS6/ 、Threads https://www.threads.com/@datasciocean/post/DfipBuME42W 。第 2 則 2026-11-11 發布：IG https://www.instagram.com/p/DflJQEaEjYw/ 、Threads https://www.threads.com/@datasciocean/post/DflJnf3EpSq ；同日已回補第 1 則 Threads 的「同系列」。這是第一次由 Claude 從頭做到尾、人只 review 成品（`CLAUDE.md` 規則 12）。第 1 則 `out/universal-rag/universalrag-routing-over-unified-embedding/`（2026-11-10 依讀者與編輯審查重整成 12 張：併掉重複的「三個階段」「Router 看的是什麼」與「只查一種資料」，提早揭曉原因）；第 2 則 `out/universal-rag/universalrag-router-design-and-rollout/`（13 張）。採用 instagram-agent-skill 的建議（第 2 張是第二封面、帶走張能單獨轉傳、caption 停在懸念、縮圖檢查…），2026-11-10 學到的寫進 `ig-carousel.md`、`hooks.md`、`threads-and-caption.md`、`self-check.md`、`spec-json.md`、`brand-and-layouts.md` §4.2。新圖型：第 1 則 9 種、第 2 則 `grain`、`ballot`、`thresh`、`murky`，封面岔路的站牌（`branches`／`hot`／`fork`）；未做草圖與樣張（人只 review 成品）。

## Prompt Repetition 系列（2026-11-11 起；複寫風格 `echo`）

3 卡 3 則不合併（理由在 `series/prompt-repetition/series.md` 規劃備忘）；系列名「拆解 Prompt Repetition：提示詞為什麼要貼兩次」、hashtag `#PromptRepetition`（Claude 依規則 12 決定，2026-11-15 人接受）。Claude 從頭做到尾，草圖與樣張省略（前例 UniversalRAG）。新風格 `echo`（`render.py` 的 `ec_*`，`tests/test_echo_style.py`）；新圖型 12 種（`tests/test_diagrams.py`）。三則 spec 在 `out/prompt-repetition/`（12／10／10 張），2026-11-11 三則審查全過、系列 summary 忠實者審過、`batch_check` 通過；2026-11-15 人 review：第 2、3 則沒問題，已 ready（hook accepted）；第 1 則依回饋改第 2、8 張與 Threads 正文，忠實者 r5、讀者 r3 通過，人確認後 ready；系列 `members_locked: true`。2026-11-15 第 1 則已發布：IG https://www.instagram.com/p/Dfv2LISCfKg/ 、Threads https://www.threads.com/@datasciocean/post/Dfv2hB6iT0h 。2026-11-16 第 2 則已發布：IG https://www.instagram.com/p/DfzO40XH4jo/ 、Threads https://www.threads.com/@datasciocean/post/DfzPNAhn0d8 。2026-11-17 第 3 則已發布：IG https://www.instagram.com/p/Df0mjunn8VA/ 、Threads https://www.threads.com/@datasciocean/post/Df0m2_kH31t ；同日回補第 1、2 則 Threads 的「同系列」。**系列完成**。

## CER 系列（2026-11-15 起；籌碼風格 `chips`）

3 卡 3 則不合併；系列名「拆解 CER：不只數票，還要看 AI 有多大信心」（Claude 依規則 12 決定，2026-11-17 人接受）。新風格 `chips`（`tests/test_chips_style.py`）；新圖型 9 種：`chips`、`midfail`、`tagged`、`weights`、`watch`、`tokprob`、`extract`、`sieve`、`lens`（`tests/test_diagrams.py`）。三則在 `out/cer/`（12／12／10 張），審查全過。2026-11-17 人 review 回饋：「把握」一律改「信心」（三則全改，記進 `config/terms.yaml`）；第 1 則第 7 張拆成兩張（信心怎麼變路徑分數、猶豫挪到最後一步）、第 9 張籌碼標籤改寫；第 1 則忠實者 r4、r5、讀者 r3 通過。三則 ready（hook accepted）、系列 `members_locked: true`。**系列完結**：第 1 則 2026-11-19（IG https://www.instagram.com/p/Df5yc_3H6XQ/、Threads https://www.threads.com/@datasciocean/post/Df5yzotH4IY）、第 2 則 2026-11-21（IG https://www.instagram.com/p/DgAo1VZj1GU/、Threads https://www.threads.com/@datasciocean/post/DgApDevj2aT）、第 3 則 2026-11-22（IG https://www.instagram.com/p/DgC0UGTiZtg/、Threads https://www.threads.com/@datasciocean/post/DgC0nqdCSWz）。第 2、3 則帶走張頁腳加了追蹤邀請（growth A3，人 review 後才加）；第 3 則 Threads 最後一則原本漏了同系列連結，發布前經人同意補上。

## RAGU 系列（2026-11-19 起；低天花板風格 `ceiling`）

- 2026-11-23 人 review 第一版（4 則）：封面上下顛倒、看不懂、不想看 → 整個重做。系列名改「GraphRAG 值不值得做」，每則只講一件事、8～9 張；封面改成字在上、圖在下；新增圖型 `dangle`（線接到不存在的點），`tokens` 加 `label_w`／`cell_pad`／`no_arrow`。規劃與理由：`series/ragu/series.md`。
- 順序：提示詞 vs 知識圖 → 撈得多不等於答得好 → 先給名單再讓 AI 挑 → 小模型夠用是因為題目簡單。
- 2026-11-25 四則審查全過（7／9／8／8 張）。**2026-11-27 定案**：人說四則都可以定案，兩格式標 `ready`（hook accepted）、`series.md` 加 `members_locked: true`；尚未發布，等人說「發」。
- 第 1 則 `ragu-results-peeling-confounds` 2026-11-30 發布：IG https://www.instagram.com/p/DgXhnYak3PR/ 、Threads https://www.threads.com/@datasciocean/post/DgXh6vCk0hL 。第 2 則 `retrieval-recall-not-answer-quality` 2026-12-01 發布（UTC 11-30 23:32）：IG https://www.instagram.com/p/DgYl0iiAcHM/ 、Threads https://www.threads.com/@datasciocean/post/DgYmCgTgfmV ；已回補第 1 則 Threads。
- 第 3 則 `ragu-pipeline-two-stage-extraction-consolidation` 2026-12-01 發布：IG https://www.instagram.com/p/DgaDz-AAUq_/ 、Threads https://www.threads.com/@datasciocean/post/DgaEGH7AR6Z 。
- 第 4 則 `small-extractor-saturation-not-scale` 2026-12-01 發布：IG https://www.instagram.com/p/DgaEjL8AfYr/ 、Threads https://www.threads.com/@datasciocean/post/DgaE0pSgdgf 。
- **系列完結**（2026-12-01）：四則都發布，Threads「同系列」回補完成（第 1 則補到 2、3、4 則，第 2 則補到 3、4 則，第 3 則補到第 4 則）；`series.md` `status: done`。

## 跨系列的人的決定與待決事項

- 封面主標可放寬成 3 行（人，2026-10-28，`cover_title_max_lines: 3`；探照燈封面超過 2.5 行自動縮成 56px，其他風格要自己確認）。
- 貼文不特別寫「blog 認為」「官方文件說」（人，2026-10-29）。
- **待人決定**：`config/params.yaml` 的 `structure_text_max_chars` 與 `ai_tone_blacklist` 仍是初稿；Threads token 是否補 `threads_delete` 權限（沒有則刪除只能手動）；系列名與標題的取名偏好（memory `feedback_series_naming`）。

## bash-agent「給 Agent 一個 Bash 就夠了？」（2026-12-06 完結）

2026-12-01，3 則（`is-bash-all-you-need` 5 張卡合併成 3 則）：① `bash-vs-typed-tools-results`（7 張；原 2026-11-30 獨立貼文標竿，舊 spec 程式 A 29 個 ERROR、`set_content` 字型沒載入，改為 spec 驅動重做，state 重置待人 review）② `intermediate-results-out-of-context`＋`ptc-batching-vs-reach`（8 張）③ `bash-add-ons-no-detectable-gain`＋`baseline-who-built-it`（8 張；系列讀者測試封面 2 分後重做封面、刪掉與第 1 則重複的基準線頁）。四類審查全過、系列讀者測試存 `out/bash-agent/_series-reader-test.json`，人要求發布即接受，`members_locked: true`。版型 `series/bash-agent/render_slides.py`（共用 `bento.py`）。合併理由：`series/bash-agent/series.md`。

已發布：① 2026-12-02 IG https://www.instagram.com/p/DgcopYcgUQp/ ／ Threads https://www.threads.com/@datasciocean/post/Dgco7SYgYCS　② 2026-12-04 IG https://www.instagram.com/p/DggZyMvH9lQ/ ／ Threads https://www.threads.com/@datasciocean/post/DggaHUTH50G　③ 2026-12-06 IG https://www.instagram.com/p/Dgllr6jEwFB/ ／ Threads https://www.threads.com/@datasciocean/post/Dgll80TE5_J。Threads 回補已做。第 3 則發布前 Threads 最後一則補同系列網址後超過 500 字，只刪不加（刪「論文：…（Microsoft、CMU）」行與「帶走一句：」），依 review-loop 免重審。

## tasteful-agent「AI 的決策品味」（審查全過，待人 review）

2026-12-01，3 則（The Tasteful Agent 6 張卡合併成 3 則）：① `pairwise-eval-swap-order-twice`（7 張，PR #5 的獨立貼文併入）② `taste-bench-frontier-results`＋`taste-fork-outcome-labels`（9 張）③ `taste-privileged-teacher-distillation`＋`taste-advice-deployment-gap`＋`forward-kl-truncation-teacher-topk`（9 張）。版型 `series/tasteful-agent/render_slides.py`。四類審查全過、系列讀者測試（封面 4／3／4）存 `out/tasteful-agent/_series-reader-test.json`，等人 review 後才 `state.py ready`／`members_locked`。合併理由：`series/tasteful-agent/series.md`。

## subagent-fold「該不該拆 Subagent？」（人已接受，三則 ready，待發布）

2026-12-02，3 則（subagent-fold 5 張卡合併成 3 則），發文順序：① `subagent-boundary-lossy-handoff`＋`single-loop-progressive-disclosure`（8 張）② `conway-law-agent-org-chart`＋`subagent-fold-eval-gated-migration`（8 張）③ `judgment-skill-hard-rules-tool-code`（8 張）。版型 `series/subagent-fold/render_slides.py`（Dark Org-Chart Editorial × Bento）。忠實者、讀者、編輯審查全過；系列讀者測試（封面 4／3／4，原順序）後把組織圖那則提前到第 2 則，存 `out/subagent-fold/_series-reader-test.json`。2026-12-02 人 review 成品接受，三則 `state.py ready --hook-accepted`、`members_locked: true`。合併理由：`series/subagent-fold/series.md`。

## agent-cost「AI Coding Agent 帳單拆解」（2026-12-11～12-12，已全部發布）

2026-12-06，2 則（`coding-agents-spend-your-money` 3 張卡合併成 2 則）：① `agent-cost-cache-read-dominates`（7 張）② `agent-cost-high-spend-failure-signal`＋`agent-cost-upfront-quote-unreliable`（10 張）。版型 `series/agent-cost/render_slides.py`（Dark Ledger Editorial × Bento）。2026-12-07 人 review 接受，`members_locked: true`。合併理由：`series/agent-cost/series.md`。

已發布：① 2026-12-11 IG https://www.instagram.com/p/DgypKlQgVex/ ／ Threads https://www.threads.com/@datasciocean/post/DgypUwHAYAL。② 2026-12-12 IG https://www.instagram.com/p/Dg2YlItgfjK/ ／ Threads https://www.threads.com/@datasciocean/post/Dg2Y4I-AR9k（Threads 回覆第一次送出遇 HTTP 400 subcode 4279047，重跑同指令從第 2 則續發成功）。第 1 則 Threads 已回補連到第 2 則（2026-12-12）。

## harness-tax「Coding Agent 外殼實測」（審查全過，已排程 2026-12-29～2027-01-01，待人 review）

2026-12-22，4 則（`harness-tax` 5 張卡合併成 4 則；A9 零前情提要，`recap: false`），發文順序：① `harness-tax-success-model-cost-harness`＋`harness-tax-three-cost-sinks`（9 張，「同一個 AI 模型換個外殼，帳單差 5.1 倍」）② `harness-component-ablations`（8 張，「叫 AI 開 Subagent 分工，成本直接飆 3～24 倍」）③ `compaction-threshold-escape-valve`（8 張，「提早壓縮上下文想省錢？反而貴 1.70 倍」）④ `harness-system-failure-modes`（8 張，「AI 寫程式卡死 7.5 小時，問題不在模型」）。版型 `series/harness-tax/render_slides.py`（Dark Invoice Editorial × Bento，`obsidian-lime`）。審查：忠實者 3 輪、讀者與編輯 1 輪，系列讀者測試封面 4/4/3/5（`out/harness-tax/_series-reader-test.json`）；系列名由「外殼省錢實測」改為「外殼實測」，因讀者指出第 4 則講失敗模式、不只省錢。待人 review 後設 `members_locked`；排程到期照 `publish-flow.md` 先 dry-run。

## harness-design「Coding Agent 外殼怎麼設計」（審查全過，已排程 2027-01-02～2027-01-05，待人 review）

2026-12-22，4 則（`harness-design-coding-agents` 4 張卡，一卡一則；A9 零前情提要，`recap: false`），發文順序：① `toolset-vs-bash-capability-crossover`（9 張，「強模型只給一個 Bash，成本砍 53%、成功率不降反升」）② `context-mgmt-survival-staged-elision`（9 張，「32k 視窗不做上下文管理，550B 強模型只剩 6.4%」）③ `planning-scaffold-vs-brake`（9 張，「要不要叫 AI 先列計畫？弱模型救命、強模型省 30%」）④ `harness-design-conditional-system`（9 張，「跑了 176 組實驗，Agent 外殼沒有標準答案」）。前三則以 `cite_concepts` 引用第 4 張卡的實驗設定。版型 `series/harness-design/render_slides.py`（Dark Switchboard Editorial × Bento，`obsidian-sky`；新圖型翻轉條 diverge、開關矩陣 matrix、三段條 segbar、Prefix Cache 序列條 prefix，回歸測試 `tests/test_switchboard_style.py`）。審查：忠實者 3～5 輪（第 3 輪起只審改過的區塊）、讀者 2～4 輪、編輯 2 輪。待人 review 後設 `members_locked`；排程到期照 `publish-flow.md` 先 dry-run。

## active-saddler「Agent 外殼優化：先修哪一題」（審查全過，已排程 2027-01-08～2027-01-10，待人 review）

2026-12-26，3 則（`active-saddler` 5 張卡合併成 3 則；A9 零前情提要，`recap: false`），發文順序：① `activesaddler-curriculum-overview-results`＋併入 `activesaddler-cost-per-patch-vs-accuracy`（9 張，「同樣練到 58.5%，題目隨機排要花 4.6 倍的錢」）② `activesaddler-llm-arm-scoring`＋併入 `activesaddler-failure-pattern-arms`（9 張，「Agent 重跑過關，不代表弱點修好了」）③ `activesaddler-explore-pull-draw`（9 張，「該回頭修舊 bug，還是去找新 bug？」）。第 2、3 則以 `cite_concepts` 引用第 1 則主卡的 AutoSaddler 與 GAIA2／TB2 定義。版型 `series/active-saddler/render_slides.py`（Dark Triage Editorial × Bento，`obsidian-rose`；沿用 harness-design 積木，新圖型分診時間軸 timeline、分組橫條 bars「組…」，回歸測試 `tests/test_triage_style.py`）。審查：忠實者 2～3 輪、讀者 2 輪、編輯 1 輪，系列層讀者測試封面 3／4／4。待人 review 後設 `members_locked`；排程到期照 `publish-flow.md` 先 dry-run。


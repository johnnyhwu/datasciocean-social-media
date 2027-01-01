# 實驗紀錄

`insights.py` 會讀「套用紀錄」表，把 action id 帶進每則貼文的快照（第一欄觀念 id、第三欄 action id，逗號分隔）。2026-11-21 以前發布的 29 則都沒有套用任何 action，是基準。

## 套用紀錄

| 觀念 | 發布日 | actions | 做了什麼 |
|---|---|---|---|
| `cer-critical-token-confidence` | 2026-11-21 | A3 | 帶走張頁腳加追蹤邀請（人已 review 成品後才加，只改頁腳） |
| `cer-results-how-to-read` | 2026-11-22 | A3 | 同上 |
| `ragu-results-peeling-confounds` | 2026-11-30 | A1, A3, A4 | 2026-11-23 重做：GraphRAG 值不值得做（系統取捨）；帶走張頁腳加追蹤邀請；7 張 |
| `retrieval-recall-not-answer-quality` | 2026-12-01 | A1, A3, A4 | 調 RAG 時該看哪個分數；帶走張頁腳加追蹤邀請；9 張 |
| `ragu-pipeline-two-stage-extraction-consolidation` | 2026-12-01 | A1, A3, A4 | 建圖的兩趟抽取（能帶走的做法）；帶走張頁腳加追蹤邀請；8 張 |
| `small-extractor-saturation-not-scale` | 2026-12-01 | A3, A4 | 帶走張頁腳加追蹤邀請；8 張 |
| `pairwise-eval-swap-order-twice` | （未發布） | A5, A6（另沿用 A3、A4） | 2026-12-01 併入系列 tasteful-agent 第 1 則；原為獨立貼文；第 2 張就放可帶走的做法（對調順序考兩次）；Threads 結尾問「你們的 pairwise judge 有做順序對調嗎？」；帶走張收藏＋追蹤 CTA；7 張 |
| `bash-vs-typed-tools-results` | （未發布） | A1, A3, A4, A6 | 系列 bash-agent 第 1 則：真實系統怎麼搭（工具介面選型）；帶走張收藏＋追蹤 CTA；7 張；Threads 結尾問「typed tools 還是 Bash」 |
| `intermediate-results-out-of-context` | （未發布） | A1, A3, A4, A5, A6 | 系列 bash-agent 第 2 則：工具結果該不該進上下文；第 7 張可收藏判斷規則；8 張 |
| `bash-add-ons-no-detectable-gain` | （未發布） | A3, A4, A5, A6 | 系列 bash-agent 第 3 則：三問檢查法（可帶走）；9 張 |
| `taste-bench-frontier-results` | （未發布） | A3, A4, A5, A6 | 系列 tasteful-agent 第 2 則：第 7 張「從自家 agent 紀錄挖評測題」配方；9 張 |
| `taste-privileged-teacher-distillation` | （未發布） | A3, A4, A6 | 系列 tasteful-agent 第 3 則；9 張；Threads 結尾問截斷詞表留誰的前 K 名 |
| `subagent-boundary-lossy-handoff` | 2026-12-25 | A1, A3, A4, A6 | 系列 subagent-fold 第 1 則：該不該拆 subagent（系統分工）；帶走張「拆之前先問這 3 題」＋追蹤 CTA；8 張；Threads 結尾提問 |
| `judgment-skill-hard-rules-tool-code` | 2026-12-27 | A1, A3, A4, A6, A12 | 系列 subagent-fold 第 3 則：規則寫 prompt 還是 tool、元件放哪（系統分工）；可收藏「三個家」分類；8 張；Threads 結尾問哪條規則還只寫在 prompt；2026-12-28 23:40 補發 E3 連結卡（`Dhf2GtAHbwc`，UTM `kept`） |
| `conway-law-agent-org-chart` | 2026-12-26 | A1, A3, A4, A6 | 系列 subagent-fold 第 2 則：邊界是技術需要還是組織圖、eval 決定要不要折；8 張；Threads 結尾問哪條邊界其實是組織圖 |
| `clm-context-as-editable-file` | 2026-12-28 | A1, A2, A3, A4, A6, A10, A12 | 系列 clm 第 1 則：context 變成檔案、模型用 Bash 改（系統怎麼搭）；可收藏「留／存檔／壓／刪／原地改」決策表；8 張；Threads 開場系統取捨句（A2 首次）、結尾問 context 爆掉怎麼處理；2026-12-29 10:09 補發 E3 連結卡（`Dhg-D5uiTaJ`，UTM `kept`） |
| `context-edit-cost-by-position` | 2026-12-29 | A1, A2, A3, A4, A6, A12 | 系列 clm 第 2 則：改 context 的成本看位置（KV 快取）、success-gated 效率獎勵（系統怎麼搭）；可收藏「改 context 前先問 3 題」；9 張；Threads 開場系統取捨句、結尾問會不會改開頭；2026-12-30 10:38 補發 E3 連結卡（`DhjmNcAgWsn`，UTM `kept`） |
| `clm-results-tight-budget-not-across-the-board` | 2026-12-30 | A1, A2, A3, A4, A6, A10, A12 | 系列 clm 第 3 則：論文數字怎麼讀（相對值、best-of-three、dev 對 test）、什麼時候該放手給模型；可收藏「讀論文數字先問 3 題」；9 張；Threads 開場系統取捨句、結尾問會不會換成絕對值；2026-12-31 10:43 補發 E3 連結卡（`DhmLkLjmA70`，UTM `kept`） |
| `discard-history-relevance-at-the-time` | （未發布） | A2, A3, A4, A5, A6 | 跨卡綜述獨立貼文（5 個來源、7 張卡）：Context 爆了怎麼辦；第 2 張放可收藏的五格決策表（A5 首次試）；9 張；Threads 開場「不是全部壓成摘要，而是每一塊各自決定」、結尾問踩過丟錯資料的坑嗎 |
| `agent-cost-cache-read-dominates` | 2026-12-11 | A2, A3, A4, A6 | 系列 agent-cost 第 1 則：帳單主角是 cache read；7 張；Threads 開場「大頭不是它寫的 code，而是每一輪重讀的歷史」、結尾問會不會清 context |
| `agent-cost-high-spend-failure-signal` | 2026-12-12 | A2, A3, A6 | 系列 agent-cost 第 2 則（併入 upfront-quote）：同題重跑差 30 倍、估價不準；10 張（超出 A4 目標 1 張）；Threads 開場 30 倍、結尾問預算上限怎麼定 |
| `always-on-sleep-wake-event-inbox` | 2026-12-13 | A3, A4, A5, A6, A9 | 系列 always-on 第 1 則：封面與 Threads 首句問「為什麼不會整天燒錢」；無前情提要，第 2 張「先做好這五件事」清單；7 張；帶走張追蹤 CTA；Threads 結尾問固定排程還是有事才醒。主題也接近 A1，但規劃時沒有以 A1 選題，看到成效後不補標 |
| `always-on-deferred-approval-toctou` | 2026-12-14 | A3, A4, A5, A6, A9 | 系列 always-on 第 2 則（併入 security-insider-threat）：痛點「主管晚 3 天才按同意，會不會多退一次款」；無前情提要，第 2 張上線檢查清單（六項）；8 張；帶走張追蹤 CTA；Threads 結尾問核准 API 有沒有檢查訂單版本 |
| `always-on-discernment-start-quiet` | 2026-12-21 | A3, A4, A5, A6, A9 | 系列 always-on 第 3 則：痛點「AI 助理太愛插嘴」；無前情提要，第 2 張「先做這六件事」清單；6 張（比 A4 目標 7～9 張再少 1 張）；帶走張追蹤 CTA；Threads 結尾問上次多嘴是什麼時候 |
| `always-on-memory-anti-rot` | 2026-12-24 | A3, A4, A5, A6, A9 | 系列 always-on 第 4 則（原排程 12-22，延到 12-24 17:01 台北時間發布）：痛點「AI 助理越用越亂、記一堆過時資料」；無前情提要，第 2 張「照這六件事整理」清單；7 張；帶走張收藏＋追蹤 CTA；Threads 結尾問記錯過什麼過時的事 |
| `harness-tax-success-model-cost-harness` | 2027-01-01 | A3, A4, A5, A6, A9 | 系列 harness-tax 第 1 則（併入 harness-tax-three-cost-sinks）：痛點「同一個 AI 模型換個外殼，帳單差 5.1 倍」；無前情提要，第 2 張選工具前的對照清單；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問算過工具定義吃掉多少 token 嗎 |
| `harness-component-ablations` | （未發布，排程 2027-01-02） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 2 則：痛點「叫 AI 開 Subagent 分工，成本直接飆 3～24 倍」；無前情提要，第 2 張改外殼設定前的五項清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問有沒有限制子代理再生子代理 |
| `compaction-threshold-escape-valve` | （未發布，排程 2027-01-04） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 3 則：讀者疑問「提早壓縮上下文想省錢？反而貴 1.70 倍」；無前情提要，第 2 張調壓縮門檻前的清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問壓縮門檻是預設值還是自己調過 |
| `harness-system-failure-modes` | （未發布，排程 2027-01-05） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 4 則：情境痛點「AI 寫程式卡死 7.5 小時，問題不在模型」；無前情提要，第 2 張「外殼該替 AI 補上的五件事」清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問指令逾時設多久 |
| `toolset-vs-bash-capability-crossover` | （未發布，排程 2027-01-07） | A3, A4, A5, A6, A9 | 系列 harness-design 第 1 則：反直覺斷言「強模型只給一個 Bash，成本砍 53%、成功率不降反升」；無前情提要，第 2 張配工具前的四個問題；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問換模型時有沒有重測工具配置 |
| `context-mgmt-survival-staged-elision` | （未發布，排程 2027-01-08） | A3, A4, A5, A6, A9 | 系列 harness-design 第 2 則：數字落差「32k 視窗不做上下文管理，550B 強模型只剩 6.4%」；無前情提要，第 2 張管對話歷史的五步；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問壓縮上下文是刪還是摘要 |
| `planning-scaffold-vs-brake` | （未發布，排程 2027-01-10） | A3, A4, A5, A6, A9 | 系列 harness-design 第 3 則：讀者疑問「要不要叫 AI 先列計畫？弱模型救命、強模型省 30%」；無前情提要，第 2 張加計畫功能前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問有沒有用待辦清單 |
| `harness-design-conditional-system` | （未發布，排程 2027-01-11） | A3, A4, A5, A6, A9 | 系列 harness-design 第 4 則：反直覺斷言「跑了 176 組實驗，Agent 外殼沒有標準答案」；無前情提要，第 2 張換模型前重測的五項；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問換模型會不會重測外殼設定 |
| `activesaddler-curriculum-overview-results` | （未發布，排程 2027-01-12） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 1 則（併入 cost-per-patch 卡）：數字落差「同樣練到 58.5%，題目隨機排要多花 4.6 倍的錢」；無前情提要，第 2 張自動修外殼前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問題目順序是不是寫死的 |
| `activesaddler-llm-arm-scoring` | （未發布，排程 2027-01-13） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 2 則（併入 failure-pattern-arms 卡）：反直覺斷言「Agent 重跑過關，不代表弱點修好了」；無前情提要，第 2 張追蹤弱點前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問怎麼判斷 bug 真的修好 |
| `activesaddler-explore-pull-draw` | （未發布，排程 2027-01-14） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 3 則：讀者疑問「該回頭修舊 bug，還是去找新 bug？」；無前情提要，第 2 張維護評測集的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問評測集多久全量重跑 |
| `decisionrag-tree-navigation-decision-model` | 2026-12-31 | A1, A3, A4, A6, A11 | 獨立貼文、E2 的 RAG 第 1 則（借用 `tree-routing-bounded-by-node-descriptions`、`decisionrag-results-gain-source`）：讀者疑問「RAG 一直答錯，換個強一點的 LLM 就好？」；檢索系統怎麼搭；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問答錯時先查檢索還是先換模型；不加標籤、不發連結卡 |
| `corpusmap-entity-map-method` | （未發布，排程 2027-01-03） | A1, A2, A3, A4, A6, A11 | 獨立貼文、E2 的 RAG 第 2 則（借用 `corpusmap-results-gain-source`、`corpusmap-build-reuse-incremental`、`bipartite-shared-neighbor-over-edges`）：情境痛點「答案在會議記錄裡，AI 搜專案名卻搜不到」；文件搜尋系統怎麼搭；9 張；帶走張收藏＋追蹤 CTA；Threads 開場系統取捨句、結尾問哪種文件 AI 老是搜不到；不加標籤、不發連結卡 |
| `graph-vs-vector-clustering-modularity` | （未發布，排程 2027-01-06） | A1, A3, A4, A6, A11 | 獨立貼文、E2 的 RAG 第 3 則（借用 `ragu-results-peeling-confounds`、`ragu-pipeline-two-stage-extraction-consolidation`）：讀者疑問「問 AI『他是誰』，該給同類，還是相關的事？」；向量分群和圖分群怎麼選；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問 RAG 只看語意還是也看關係；不加標籤、不發連結卡 |
| `multi-document-vs-multi-hop` | （未發布，排程 2027-01-09） | A1, A3, A4, A6, A11 | 獨立貼文、E2 的 RAG 第 4 則（借用 `corpusmap-entity-map-method`、`multihop-vector-vs-graphrag-pain-points`）：解除必要條件「答案散在好幾份文件，Agent 不一定要一步步查」；什麼時候跑 Agent 迴圈、什麼時候一次撈齊；9 張；第 5 張是可收藏的判斷圖；帶走張收藏＋追蹤 CTA；Threads 結尾問 RAG 比較常線索斷掉還是文件漏掉；不加標籤、不發連結卡 |
| `agent-skill-fixes-slips-not-judgment` | （未發布，排程 2027-01-15） | A2, A3, A4, A6, A9 | 系列 agent-skill 第 1 則（併入 procedural-anchor）：正面對決「SKILL.md 治得好粗心，治不好判斷力」；無前情提要；第 2 張直接給實測對照，清單改放第 8 張（不套用 A5）；9 張；帶走張收藏＋追蹤 CTA；Threads 開場系統取捨句、結尾問驗證寫的是提醒還是指令；不加標籤、不發連結卡 |
| `agent-skill-distill-from-successes` | （未發布，排程 2027-01-16） | A2, A3, A4, A6, A9 | 系列 agent-skill 第 2 則（併入 gain-vs-raw-uncertain，借用 procedural-anchor）：反直覺斷言「只拿失敗案例寫 Skill，還不如不寫」；無前情提要；第 2 張勝負格，清單放第 8 張（不套用 A5）；9 張；帶走張收藏＋追蹤 CTA；Threads 開場系統取捨句、結尾問 Skill 是從紀錄整理還是憑印象寫；不加標籤、不發連結卡 |
| `agent-skill-library-precision-vs-success` | （未發布，排程 2027-01-17） | A2, A3, A4, A6, A9 | 系列 agent-skill 第 3 則：數字落差「Skill 裝到 100 個，選準率掉到約九分之一」；無前情提要；第 2 張選準率與成功率對照，清單放第 7 張（不套用 A5）；8 張；帶走張收藏＋追蹤 CTA；Threads 開場系統取捨句、結尾問裝了幾個 Skill；不加標籤、不發連結卡 |
| `ptc-vs-json-tool-calling-audit` | （未發布，排程 2027-01-18） | A1, A2, A4, A6, A14 | 獨立貼文、**E5（A14）可轉傳頁第 1 則**（借用 `tool-calling-eval-design-traps`）：反直覺爭議「Agent 呼叫工具，該用 JSON 還是寫程式？」；7 張 Dark Editorial × Bento；第 6 張「實戰選型表」為可轉傳頁（傳給正在設計 Agent 工具介面的工程師），全篇與 caption 皆停用 A3 追蹤 CTA；Threads 開場系統取捨句、結尾問目前用純 JSON 還是寫腳本批次跑；不加標籤、不發連結卡 |

## 策略改動總表（改了什麼、改前多少、何時判讀）

每個策略改動一行，改動當天登記；**改前基準登記後不改**，之後重量的數字寫進「判讀紀錄」。判讀完在最後一欄補結果與日期。

| 實驗 | 改動日期 | 改了什麼 | 改前基準（來源） | 判讀門檻 | 判讀日 | 結果 |
|---|---|---|---|---|---|---|
| E1（A10） | 2026-12-27 | Threads 加 1 個 `topic_tag` | 無標籤組就是對照（見 E1） | 有標籤組第 7 天 views 中位數 ≥ 1.5 倍 | 2027-01-19（E2 的 4 則 RAG 都已插入） | 收集中 |
| E2（A11） | 2026-12-27 | Agent 排程每 2 則插 1 則 RAG，共 4 則 | Threads 累計中位數：RAG 13 則 445 看／5 分享；Agent 9 則 159 看／0 分享（`snapshots/2026-12-26.json`） | RAG 第 7 天分享中位數 ≥ Agent 2 倍且 ≥ 2，並且 ≥ 1 則破 1,000 看 | 2027-01-18 | 收集中 |
| E3（A12） | 2026-12-27 | 輪播後 24～48 小時，Threads 另發純文字＋連結卡 | 近 28 天 Threads UTM：6（2026-12-26 盤點）、9（2026-12-27 00:57 重量）；全部來自 `reply`，`post` 是 0 | 28 天 Threads UTM ≥ 25，並且 6 組合計連結卡點擊 ≥ 輪播回覆 2 倍 | 2027-01-22 | 收集中 |
| E4（A13） | 2026-12-27 | IG Reels 加到每週 2～3 支 | 觸及中位數：Reels 4 支 158.5、輪播 12 則 54.5；Reels 平均觀看 8.3 秒（`snapshots/2026-12-25.json`） | 新的 8 支第 7 天觸及中位數 ≥ 200、≥ 同期輪播 2 倍、平均觀看 ≥ 8.5 秒 | 第 8 支滿 7 天後 | 收集中 |
| E5（A14） | 2026-12-29 | 每則輪播一張可轉傳頁，停用追蹤 CTA（A3） | 滿 7 天的 43 則：有 IG 分享的 4 則、合計 9 次；其中有 A3 的 14 則：分享 0、追蹤 0（`snapshots/2026-12-29.json`） | 新的 8 則裡，第 7 天有 IG 分享的 ≥ 3 則 | 第 8 則滿 7 天後 | 還沒有貼文 |
| E6（A15） | 規則 2026-12-29 登記，還沒開始 | Threads 貼文跨發成 IG 限時動態 | 無跨發組就是對照（見 E6） | 跨發組第 7 天 Threads views 中位數 ≥ 1.5 倍 | 最後一則滿 7 天後 | 未啟動 |

**四個實驗同時跑，靠分組隔開**：E2 的 8 則 Agent 有／無標籤各 4；E3 的 6 組不在 E2 裡，和 E1 重疊的 4 組有／無標籤各 2；E4 只動 IG。`tests/test_threads_publish.py` 會檢查這些分組，改登記表後要重跑。

## 對照實驗 E1：Threads topic_tag

2026-12-27 登記，action 是 `plan.md` 的 A10。**問題**：Threads 貼文加 1 個精準的 `topic_tag`，瀏覽會不會變多？

- **做法**：照排程順序的 12 則，有／無標籤交替，各 6 則。發布前就分好組，不因為貼文好壞換組；排程日期變了照原組別發。只差標籤，正文、圖與其他 action 照原計畫。
- **執行**：「有」組發布前在 spec 寫 `threads.topic_tag`（建議標籤可換成更準的，換了就改這張表），重跑 `check_a.py` 與 `build_package.py`；「無」組不寫，正文也不能有 `#字詞`（平台會自動當成標籤，2026-12-21 的 `always-on-discernment-start-quiet` 就這樣被標成 engineering）。spec 和組別對不上，`threads_publish.py` 的 dry-run 會警告。
- **判讀**：每則滿 7 天後，比兩組**第 7 天（±1 天）Threads views 的中位數**。有標籤組 ≥ 1.5 倍 → **保留**（A10 改 `kept`，寫進 `threads-and-caption.md`）；不到 1.5 倍 → **不保留**（A10 改 `dropped`）。這個門檻只用在 E1，取代 `README.md` 規則 4 的一般門檻。
- **不計入**：標籤被平台丟掉、對照組卻有標籤、讀不到標籤、沒有第 7 天快照。任一組剩不到 4 則就寫「樣本不足」，不硬判。
- **時間**：最後一則預定 2027-01-12（E2 的 4 則 RAG 都插入後順延四天），2027-01-19 判讀（組別不變，RAG 不在 E1 裡）。之後沒有新貼文時，仍要在每則滿 7 天那天跑 `insights.py pull`，不然沒有第 7 天的數字。
- **發布後回讀**（逐則記）：第 1 則 `clm-context-as-editable-file` 2026-12-28 10:06 發布，要求與回讀都是「Context Engineering」，`kept`，可計入。第 2 則 `context-edit-cost-by-position`（無標籤組）2026-12-29 09:15 發布，沒有要求標籤，快照回讀 `topic_tag` 是 null（平台沒有自動加），可計入。第 3 則 `clm-results-tight-budget-not-across-the-board` 2026-12-30 10:37 發布，要求與回讀都是「Context Engineering」，`kept`，可計入。第 4 則 `harness-tax-success-model-cost-harness`（無標籤組）2027-01-01 11:58 發布，沒有要求標籤，快照回讀 `topic_tag` 是 null（平台沒有自動加），可計入。
- **看結果**：`insights.py align` 最後一段自動算兩組中位數、倍數與結論。
- **限制**：每組只有 6 則，一則爆紅就會影響結果。系列第 1 則在「有」組 1 則、「無」組 3 則，另外主題與發文日期也沒有控制。

| # | 觀念 | 預定發布日 | 組別 | 建議標籤 |
|---|---|---|---|---|
| 1 | `clm-context-as-editable-file` | 2026-12-28 | 有 | Context Engineering |
| 2 | `context-edit-cost-by-position` | 2026-12-29 | 無 | — |
| 3 | `clm-results-tight-budget-not-across-the-board` | 2026-12-30 | 有 | Context Engineering |
| 4 | `harness-tax-success-model-cost-harness` | 2027-01-01 | 無 | — |
| 5 | `harness-component-ablations` | 2027-01-02 | 有 | AI Agent |
| 6 | `compaction-threshold-escape-valve` | 2027-01-04 | 無 | — |
| 7 | `harness-system-failure-modes` | 2027-01-05 | 有 | AI Coding |
| 8 | `toolset-vs-bash-capability-crossover` | 2027-01-07 | 無 | — |
| 9 | `context-mgmt-survival-staged-elision` | 2027-01-08 | 有 | Context Engineering |
| 10 | `planning-scaffold-vs-brake` | 2027-01-10 | 無 | — |
| 11 | `harness-design-conditional-system` | 2027-01-11 | 有 | AI Agent |
| 12 | `activesaddler-curriculum-overview-results` | 2027-01-12 | 無 | — |

## 對照實驗 E2：排程穿插 RAG 題

2026-12-27 登記（SOC-P0-3，人已同意），action 是 `plan.md` 的 A11。**問題**：Threads 過去的爆紅是不是因為 RAG 題材？在 Agent 題材裡穿插 RAG，分享會不會明顯較高？

**改前基準**（`snapshots/2026-12-26.json`，2026-12-27 00:57 台北時間抓；Threads **累計**數字，不是第 7 天）：

| 組 | 則數 | 看：中位數（範圍） | 分享：中位數（範圍） | 破 1,000 看 |
|---|---|---|---|---|
| RAG（`sag` 4、`cerebras-rag` 3、`ragu` 4、`universal-rag` 2） | 13 | 445（162～7,882） | 5（0～138） | 5 |
| Agent（`claude-code`、`bash-agent`、`agent-cost`、`always-on` 裡滿 7 天的） | 9 | 159（74～732） | 0（0～4） | 0 |

- 全部 46 則裡，破 1,000 看的只有 5 則，全是 RAG，佔 63% 的看、81% 的分享。**但不是每個 RAG 題都紅**：4 則是 `sag`、1 則是 `cerebras-rag`；最近一個 RAG 系列 `ragu` 4 則的中位數只有 207 看／1.5 分享。爆紅也可能來自「真實系統怎麼分工」的寫法，或 10 月底那段時間（推論）。
- 第 7 天對齊的基準：Agent 只有 3 則（129、153、159 看，分享都是 0）；RAG 一則都沒有，因為當時還沒有每天抓快照。RAG 貼文也比較老，累計數字對它有利，所以判讀只用新的 12 則。

**可做的 RAG 卡**（2026-12-27 盤點 `concept-wiki`，都還沒做過貼文）：

| 卡 | 主張數／待確認 | 決定 | 理由 |
|---|---|---|---|
| `decisionrag-tree-navigation-decision-model` | 16／0 | **RAG 1** | 檢索系統怎麼搭，最接近過去爆紅的題型 |
| `corpusmap-entity-map-method` | 18／0 | **RAG 2** | Agent 怎麼在公司文件庫找答案，接近爆紅的 Cerebras |
| `graph-vs-vector-clustering-modularity` | 14／0 | **RAG 3** | 圖分群和向量分群差在哪；公式要收起來，過去偏數學的題沒有紅 |
| `multi-document-vs-multi-hop` | 10／0 | **RAG 4** | 什麼時候要 Agent 迴圈、什麼時候一次撈齊，讀完就能用來選做法 |
| `corpusmap-build-reuse-incremental`、`tree-routing-bounded-by-node-descriptions` | 12／0、12／0 | 不再單獨做 | 前者的重點已用 `cite_concepts` 併進 RAG 2；後者已用 `cite_concepts` 併進 RAG 1，不再單獨做 |
| `decisionrag-results-gain-source`、`corpusmap-results-gain-source` | 14／0、16／0 | 不選 | 「論文數字怎麼讀」型，過去表現普通 |
| `decisionrag-speedup-deployment-fairness` | 15／1（c5） | 不選 | 同上，而且結論主張 c5 還沒確認、不能用 |
| `entity-resolution-not-clustering`、`bipartite-shared-neighbor-over-edges` | 15／0、14／0 | 不選 | 建圖細節，題目太窄 |
| `pg-local-subgraph-vs-full-graph`（派工點名） | 11／0 | **不能算 RAG** | 講的是 Agent 做事流程的圖（Procedural Graphs），不是檢索；放進 RAG 組會混進 Agent 題材 |

**做法**：每則 RAG 後面接 2 則 Agent，共 12 則。RAG 不加標籤、不發連結卡。

| # | 觀念 | 預定發布日 | 組別 | 備註 |
|---|---|---|---|---|
| 1 | `decisionrag-tree-navigation-decision-model` | 2026-12-31 | RAG | 接在 `clm` 系列結束後。前後兩則的 hook 是「數字落差」「反直覺斷言」，這則要用別種。要帶到：最佳成績都是混入向量檢索的混合版 |
| 2 | `harness-tax-success-model-cost-harness` | 2027-01-01 | Agent | 原 12-31 |
| 3 | `harness-component-ablations` | 2027-01-02 | Agent | 原 01-01 |
| 4 | `corpusmap-entity-map-method` | 2027-01-03 | RAG | |
| 5 | `compaction-threshold-escape-valve` | 2027-01-04 | Agent | 原 01-02 |
| 6 | `harness-system-failure-modes` | 2027-01-05 | Agent | 原 01-03 |
| 7 | `graph-vs-vector-clustering-modularity` | 2027-01-06 | RAG | |
| 8 | `toolset-vs-bash-capability-crossover` | 2027-01-07 | Agent | 原 01-04 |
| 9 | `context-mgmt-survival-staged-elision` | 2027-01-08 | Agent | 原 01-05 |
| 10 | `multi-document-vs-multi-hop` | 2027-01-09 | RAG | |
| 11 | `planning-scaffold-vs-brake` | 2027-01-10 | Agent | 原 01-06 |
| 12 | `harness-design-conditional-system` | 2027-01-11 | Agent | 原 01-07 |

- 後面的 Agent 跟著順延：`activesaddler-curriculum-overview-results` 01-12、`activesaddler-llm-arm-scoring` 01-13、`activesaddler-explore-pull-draw` 01-14。
- **上表是 4 則都插進去之後的日期；實際日期看 `state.py schedule list`**。2026-12-27 做好第 1 則（同日人 review 接受、已標 `ready`），已用 `state.py schedule insert --pending-review` 插到 12-31，後面 11 則 Agent 各順延一天；同日做好第 2 則，插到 2027-01-03，後面 9 則 Agent 再順延一天。2026-12-28 做好第 3 則，插到 2027-01-06，後面 7 則 Agent 再順延一天；同日做好第 4 則，插到 2027-01-09，後面 5 則 Agent 再順延一天。4 則都已插入，實際日期和上表一致；第 2～4 則 2026-12-28 人 review 接受、已標 `ready`。
- **RAG 來不及就不等**：Agent 照原順序發，RAG 往後移到下 2 則 Agent 之後。整批只晚一格時，8 則 Agent 名單不變；晚超過一格，要在看到數據之前重新登記。

**判讀**（最後一則 Agent 滿 7 天，預定 2027-01-18；看 `insights.py align` 的第 7 天欄位）：
- **有效**：兩個條件都成立。(1) RAG 的分享中位數 ≥ Agent 的 2 倍，**而且 ≥ 2**；(2) 至少 1 則 RAG 破 1,000 看。成立就把「每 3 則有 1 則 RAG」寫成固定排程規則。
- **「≥ 2」是登記時補的下限**：Agent 的基準中位數是 0，只寫「2 倍」的話，RAG 也是 0 就會算過關。
- 只成立一個：寫「方向」。都不成立：A11 改 `dropped`，恢復連發。
- RAG 有第 7 天數字的不到 3 則，或 Agent 不到 6 則：寫「樣本不足」。
- **對照檢查**：另外只拿 Agent 裡沒加標籤的 4 則比一次。結論不同時寫「方向」，因為差別可能來自標籤。

## 對照實驗 E3：輪播後的原生文字＋連結卡

2026-12-27 登記（SOC-P0-4，人已同意規則調整；每則發布仍要人說「發」），action 是 `plan.md` 的 A12。**問題**：輪播發布 24～48 小時後，另發一則換角度的純文字貼文，把文章放在連結卡上，會不會比「連結放在輪播的回覆」帶來更多人進 blog？

**改前基準**：

| 指標 | 數字 | 時間與來源 |
|---|---|---|
| 近 28 天 Threads → blog（UTM） | **6** | 2026-12-26 盤點，驗收門檻「6 → 25」用的數字 |
| 同上，登記當天重量 | **9**，全部是 `utm_medium=reply`；`post` 是 0 | 2026-12-27 00:57，`/utm-summary?days=28` |
| 9 次的來源 | `subagent-boundary-lossy-handoff` 3、`conway-law-agent-org-chart` 2、`always-on-sleep-wake-event-inbox` 2、`always-on-deferred-approval-toctou` 1、`always-on-memory-anti-rot` 1 | 同上 |
| 近 28 天 Threads 連結點擊（平台數字） | 16：帶 UTM 的 blog 連結 5、**沒帶 UTM 的 blog 連結 8**、其他網站 3 | `snapshots/2026-12-26.json` |

讀這些基準要注意：
- UTM 是 2026-12-06 才上線，所以「近 28 天」其實只有約 3 週的資料。**就算什麼都不改，這個數字也會自己長大**，所以不能只看總數有沒有到 25。
- 輪播回覆的文字裡另有一行沒有 `https://` 的網址（「文章：datasciocean.com/…」），平台也把它變成連結，但它沒有 UTM。回覆的點擊因此被低估，比較時要把這些加回去。

| # | 觀念 | 輪播預定發布日 | 連結卡預定日 | E1 標籤組 |
|---|---|---|---|---|
| 1 | `judgment-skill-hard-rules-tool-code` | 2026-12-27 | 12-28～12-29 | 不在 E1 |
| 2 | `clm-context-as-editable-file` | 2026-12-28 | 12-29～12-30 | 有 |
| 3 | `context-edit-cost-by-position` | 2026-12-29 | 12-30～12-31 | 無 |
| 4 | `clm-results-tight-budget-not-across-the-board` | 2026-12-30 | 12-31～01-01 | 有 |
| 5 | `activesaddler-curriculum-overview-results` | 2027-01-12 | 01-13～01-14 | 無 |
| 6 | `activesaddler-llm-arm-scoring` | 2027-01-13 | 01-14～01-15 | 不在 E1 |

- **為什麼選這 6 則**：都不在 E2 裡，連結卡不會影響 RAG 和 Agent 的比較；和 E1 重疊的 4 則有／無標籤各 2，影響會抵銷。
- **執行**：文字寫在 spec 的 `threads.link_post`（寫法 `threads-and-caption.md` §1），最好和輪播一起寫、一起審。`threads_publish.py link-post <發布包>` 先 dry-run，人說「發」才加 `--confirm`。未滿 24 小時會被擋；超過 48 小時會警告，發了也不計入配對。
- **判讀**（最後一張連結卡滿 7 天，預定 2027-01-22；當天跑 `insights.py pull` 與 `/utm-summary?days=28`）：
  1. 近 28 天 Threads UTM 總數 **≥ 25**。
  2. 6 組**合計**，連結卡（`utm_medium=post`）的點擊 ≥ 輪播回覆的 **2 倍**。回覆＝帶 UTM 的點擊＋同一篇文章沒帶 UTM 的點擊。用合計是因為單則點擊多半只有 0～3 次，逐則算倍數沒有意義。
  - 兩個都成立 → **保留**，改成每則輪播的固定做法。只成立一個 → 寫「方向」。都不成立 → A12 改 `dropped`。有效的配對不到 4 組 → 「樣本不足」。
- **也要看副作用**：連結卡自己的看數，以及這 6 則輪播第 7 天的看數有沒有比同期其他輪播低。

## 實驗 E4：IG Reels 加量

2026-12-27 登記（SOC-P0-5，人已同意），action 是 `plan.md` 的 A13。**問題**：Reels 從每週約 1 支加到 2～3 支，單支觸及撐不撐得住？這是前後比較，沒有同時的對照組。

**改前基準**（登記的基準是 2026-12-25 的快照；12-26 的快照多了剛發 1 天的 `v011`，列出來參考）：

| 指標 | 2026-12-25（基準） | 2026-12-26（參考） |
|---|---|---|
| Reels 觸及中位數 | **158.5**（4 支，發布 4～21 天） | 147（5 支，1～22 天） |
| IG 輪播觸及中位數（發布 2～30 天） | **54.5**（12 則） | 54（13 則） |
| 倍數 | **2.9** | 2.7 |
| Reels 平均觀看時間中位數 | 8.3 秒 | 8.4 秒 |
| 同一支影片在 Threads 的看數中位數 | 32 | 33 |

第 7 天對齊的 Reels 數字（`snapshots/2026-12-28.json`，發布 6.5～6.6 天）：`v010` 觸及 133、平均觀看 7.2 秒；`v008` 觸及 148、平均觀看 8.4 秒。`v011` 在 2027-01-02 滿 7 天，那天要跑 `insights.py pull` 補上。

**已發布**（日期是台北時間；觸及與觀看時間來自 2026-12-26 快照）：

| 影片 | 發布日 | 天數 | 觸及 | 平均觀看 |
|---|---|---|---|---|
| `v006-bash-vs-typed-tools` | 2026-12-04 | 22.1 | 209 | 8.1 秒 |
| `v009-coding-agents-spend-your-money` | 2026-12-11 | 15.6 | 174 | 12.9 秒 |
| `v010-always-on-agent-sleeps` | 2026-12-21 | 5.2 | 131 | 7.3 秒 |
| `v008-context-keep-offload-compress-delete` | 2026-12-21 | 5.2 | 147 | 8.4 秒 |
| `v011-harness-tax` | 2026-12-26 | 1.0 | 143 | 8.7 秒 |

**還沒發布的庫存**（2026-12-27 看 `datasciocean-video` 的 `origin/main`）：
- 做好可以發的只有 **1 支**：`v012-harness-design`。長片 2026-12-29 09:00 才公開，Reel 要排在那之後，留言裡的長片連結才打得開。
- 製作中：`v013`（active-saddler）。
- 有長片、還沒有 Short：`v001`～`v005`、`v007`，共 6 支。
- **瓶頸是影片供應**：現有庫存撐不到每週 2 支。要湊滿 8 支，得由 Root 派 `datasciocean-video` 補做舊長片的 Short，剛好是 1＋1＋6＝8。

**每週節奏紀錄**（週一到週日，台北時間；目標每週 2～3 支，兩支之間隔 48 小時以上；每週結束時補「實際」與沒達標的原因）：

| 週 | 目標 | 預定 | 實際 | 備註 |
|---|---|---|---|---|
| 2026-11-30～12-06 | — | — | 1（`v006`） | 改前 |
| 2026-12-07～12-13 | — | — | 1（`v009`） | 改前 |
| 2026-12-14～12-20 | — | — | 0 | 改前 |
| 2026-12-21～12-27 | — | — | 3（`v010`、`v008`、`v011`） | 改前；前兩支同一天發。改前 4 週平均每週 1.25 支 |
| 2026-12-28～2027-01-03 | 2～3 | `v012`（12-29 晚上以後）、`v013`（做完的話） | 2（`v012` 12-29、`v013` 2027-01-01） | 兩支隔 74.8 小時，達標（本週到 01-03 結束） |
| 2027-01-04～01-10 | 2～3 | 要補做的 Short | | 等 Root 派工 |
| 2027-01-11～01-17 | 2～3 | 同上 | | |
| 2027-01-18～01-24 | 2～3 | 同上 | | |

- **不計入**：試用 Reel（`--trial`，只給非追蹤者看）。
- **執行**：照 `reel-publish.md`，由 Root 的 `distribute` 發；每支仍要人說「發」。Threads Video 順帶發，不另外加碼。
- **判讀**（2026-12-28 起新發的 8 支都滿 7 天後，看第 7 天數字）：觸及中位數 ≥ 200、≥ 同期輪播第 7 天觸及中位數的 2 倍、平均觀看時間中位數 ≥ 8.5 秒。
  - 三個都成立 → **保留**每週 2～3 支。觸及中位數低於 158.5 → 可能是發太密，退回每週 1～2 支。其餘 → 寫「方向」，再收 4 支。
- **限制**：舊長片改的 Short 主題和現在不同，判讀時和新片分開列。基準只有 4 支。

## 實驗 E5：可轉傳頁取代追蹤 CTA

2026-12-29 登記（SOC-P1-4），action 是 `plan.md` 的 A14。**問題**：每則放一張寫明「傳給誰」的頁，IG 分享會不會從幾乎是 0 變成常常有？這是前後比較，沒有同時的對照組。

**改前基準**（`snapshots/2026-12-29.json`，發布滿 7 天的 IG 輪播，**累計**數字）：

| 組 | 則數 | 有分享的則數 | 分享合計 | 因這則追蹤 | 點進個人檔案 > 0 |
|---|---|---|---|---|---|
| 全部 | 43 | 4 | 9 | 0 | 19 |
| 其中套用 A3（追蹤 CTA） | 14 | 0 | 0 | 0 | 5 |

有第 7 天對齊數字的只有 6 則，分享都是 0。有分享的 4 則都是 2026-10 發的老貼文，累計數字對改前有利。

- **做法**：寫法照 `ig-carousel.md` §3b。每則剛好一張、寫明對象；投影片與 caption 都不放追蹤 CTA。
- **名單**：2026-12-29 之後**新做**的輪播，照發布順序取前 8 則，在套用紀錄記 A14（寫明第幾張、傳給誰）。
- **已經做好的貼文不改也不計入**：排程中的貼文（含 E1～E3 的）都已審過、有舊的追蹤 CTA，照原樣發。改了要重審，也會讓進行中的實驗多一個變數。
- **判讀**（第 8 則滿 7 天後，用 `insights.py align` 的第 7 天數字；分享數＝分享率 × 觸及，或直接看快照的 `ig.shares`）：
  - 有 IG 分享的 ≥ 3 則 → **保留**（A14 改 `kept`）。照改前的比例（43 則有 4 則），8 則大約只會有 1 則。
  - 1～2 則 → 寫「方向」，再收 8 則。0 則 → A14 改 `dropped`，重想結尾要放什麼。
  - 有第 7 天數字的不到 6 則：寫「樣本不足」。
- **也要看副作用**：收藏率與 Threads 分享有沒有比改前低。追蹤本來就是 0，不會更差。
- **限制**：主題同時在變；8 則裡只要一則爆紅，分享次數就會被拉高，所以看「幾則有分享」，不看總次數。

## 對照實驗 E6：Threads 貼文跨發 IG 限時動態

2026-12-29 登記規則（SOC-P1-7），action 是 `plan.md` 的 A15。**還沒開始，沒有任何貼文跨發過。** **問題**：發 Threads 時同時分享成 IG 限時動態，Threads 的瀏覽會不會變多？

- **開始的條件**（全部成立才開始）：
  1. 人已連結 IG 與 Threads 帳號，並重新產生有 `threads_share_to_instagram` 的 token（`threads-publish.md`「跨發 IG 限時動態」）。
  2. E1～E3 都判讀完（預定 2027-01-22）。跨發會直接影響 Threads 看數，**登記在 E1～E3 的貼文一律不跨發**。
  3. 人同意開始；之後每則仍要人明確說可以跨發。
- **分組**：開始前先在下表填好 12 則，照排程順序有／無交替、各 6 則，之後不換組。
- **執行**：「有」組在 dry-run 與 `--confirm` 都加 `--crossreshare-to-ig`，「無」組不加。沒登記在「有」組卻加了參數，dry-run 會警告。套用紀錄記 A15。
- **基準**：同時的「無」組就是對照。開始前在這裡補記當天的 IG 與 Threads 追蹤數（登記當天是 1,678 與 584）。
- **判讀**（最後一則滿 7 天後）：比兩組第 7 天 Threads views 的中位數。「有」組 ≥ 1.5 倍 → 保留；不到 → A15 改 `dropped`。這個門檻只用在 E6。
- **不計入**：`crossreshare_to_ig_status` 不是 `SUCCESS`、沒有第 7 天快照。任一組剩不到 4 則就寫「樣本不足」。
- **也要看副作用**：IG 追蹤數有沒有掉。限時動態本身的觀看數 `insights.py` 沒有抓。

| # | 觀念 | 預定發布日 | 組別（跨發：有／無） |
|---|---|---|---|

## 判讀紀錄

每次發布後的判讀寫在這裡（新的在上面）：日期、用哪個快照、哪個 action 有幾則、結果或方向、狀態有沒有改。

| 日期 | 快照 | action | 則數 | 結果 | 狀態變化 |
|---|---|---|---|---|---|
| 2027-01-01 | 2027-01-01（台北時間 11:59） | A10（E1）、A11（E2）、A12（E3）、A13（E4） | harness-tax 第 1 則與 Reel `v013` 剛發（不計） | 發布日快照，只記錄不判讀。追蹤數和 12-31 持平：IG 1,678、Threads 587。**E1**：第 4 則（無標籤組）回讀 null，符合組別；目前還沒有任何一則滿 7 天。**E2**：RAG 第 1 則（decisionrag）1.1 天，Threads 235 看、7 分享，IG 觸及 72、收藏 3；Agent 第 1 則（harness-tax 第 1 則）今天發布。**E3**（看數／`post` 點擊／`reply` 點擊）：第 1 組 3.5 天 1,230／37／0，第 2 組 3.1 天 151／0／2，第 3 組 2.1 天 152／0／0，第 4 組 1.1 天 462／7／0。點擊集中在第 1 組，先不下結論。**E4**：`v012` 3.1 天觸及 918、平均觀看 13.0 秒，是目前最高的一支，但只有單則，不下結論；`v011` 6.5 天觸及 169、平均觀看 8.3 秒（第 7 天 ±1 天內）；`v013` 今天發布，是 E4 第 2 支 | 無；等各則滿 7 天 |
| 2026-12-31 | 2026-12-31（台北時間 08:47） | A5, A9；A11（E2）、A12（E3） | always-on 4 則全滿 7 天（第 4 則 6.7 天）；E2 RAG 第 1 則與 E3 第 4 組連結卡剛發（不計） | **A5、A9 正式結算（4 則滿 7 天）**：always-on 第 4 則（6.7 天）IG 看 147、觸及 59、收藏 2（3.4%），Threads 295 看、3 分享、1 外回。4 則合計中位數對前 11 則有套用 action 貼文（6.5～10.5 天）：IG 看 143 對 159（0.90×）、觸及 55 對 51（1.08×）、收藏 1.5 對 0（3/4 則有收藏）；Threads 看 224 對 159（1.41×，仍低於 2× 門檻與基準 250）、分享 1.5 對 0（低於基準 2）。結論：A5 雖小幅拉高收藏但未轉化為 IG 觸及；A9 未達 2× 門檻，兩者皆不晉升為強制規則（已做好排程貼文照發，後續新貼文改由 E5 可轉傳頁接棒）。**追蹤數**和 12-30 比：IG 1,679→1,678、Threads 586→587。**E2 RAG 第 1 則**（decisionrag）今日發布（不加標籤、不發連結卡）。**E3**：第 1 組 2.4 天 1,211 看／37 點擊；第 2 組 1.9 天 151 看／0 點擊；第 3 組 0.9 天 129 看／0 點擊；第 4 組（clm 第 3 則）10:43 補發（輪播後 24.1 小時，`DhmLkLjmA70`，UTM `kept`）；近 28 天 Threads 連結點擊 55→56。**Reels 亮點**：`v012-harness-design` 2.0 天達 IG 看 1,026、觸及 915（基準 158.5 的 5.8 倍）、Threads 473 看／3 分享 | A5、A9 改 `dropped`（結算未達 2× 門檻，不晉升） |
| 2026-12-30 | 2026-12-30（台北時間 10:40） | A1, A2, A3, A4, A6, A10；A12 | clm 第 3 則與 E3 第 3 組連結卡剛發（不計） | 發布日快照，只記錄不判讀。追蹤數和 12-29 比：IG 1,678→1,679、Threads 584→586。**E1**：第 3 則（有標籤組）回讀「Context Engineering」、第 2 則（無標籤組）回讀 null，都符合組別；1.1 天 224 看。第 1 則 2.0 天 583 看、14 分享。**E3**：第 1 組（judgment-skill）1.5 天 1,156 看、15 分享，連結點擊 `post` 37、`reply` 0；第 2 組（clm 第 1 則）1.0 天 146 看，`post` 0、`reply` 2，兩組差很多，先不下結論；第 3 組 10:38 發布（輪播後 25.4 小時），連結回讀 `kept`。Threads 近 28 天連結點擊 55（12-29 是 30）。clm 第 1、2 則已回補第 3 則的 Threads 連結 | 無；A5、A9 等 always-on 第 4 則滿 7 天（12-31）再看一次 |
| 2026-12-29 | 2026-12-29（台北時間 09:16） | A3 | 14（滿 7 天） | **A3 停用**。14 則的 IG 追蹤全是 0、分享全是 0，點進個人檔案 > 0 的有 5 則。基準時沒有 A3 的貼文追蹤也是 0，所以是看不到效果，不是變差 | A3 改 `dropped`；新增 A14（trying，E5）、A15（todo，E6） |
| 2026-12-29 | 2026-12-29（台北時間 09:16） | A1, A2, A3, A4, A6；A10, A12 | clm 第 2 則剛發（不計） | 發布日快照，只記錄不判讀。追蹤數和 12-28 比：IG 1,680→1,678、Threads 584 持平。clm 第 1 則 1.0 天：Threads 537 看、13 分享，IG 看 41、觸及 20。**E1 第 2 則**（無標籤組）：回讀 null，符合組別；第 1 則再讀一次仍是「Context Engineering」。**E3 第 1 組連結卡**（judgment-skill）0.4 天：621 看、8 分享，連結點擊 `post` 12、`reply` 0。Threads 近 28 天連結點擊 30（12-28 是 16）。clm 第 1 則已回補第 2 則的 Threads 連結 | 無；A5、A9 照舊等 always-on 第 4 則滿 7 天（12-31）再看一次 |
| 2026-12-28 | 2026-12-28（台北時間 10:07） | A5, A9；A10 | always-on 3 則：第 1 則取 8.5 天、第 2 則 7.0 天（都用 12-21 快照），第 3 則 6.5 天（12-28 快照；到今晚 21:00 才滿 7 天，在第 7 天 ±1 天的對齊範圍內）。clm 第 1 則剛發（不計） | **A5、A9：3 則到齊，沒達到「≥ 2 倍」的門檻**。第 3 則：IG 看 139、觸及 51、收藏 1；Threads 113 看、0 分享。3 則中位數對前 11 則有套用 action 的貼文（6.5～10.5 天）：IG 看 139 對 159、觸及 51 對 51、收藏 1 對 0，Threads 153 對 159 看、分享 0 對 0，大致相同。只有第 1 則明顯高（觸及 109、收藏 3、Threads 348 看／4 分享），第 2、3 則都沒有重現，所以那次的差別比較可能來自主題，不是寫法（推論）。A5 全部 5 則滿 7 天的收藏中位數是 0，和沒套用的一樣。照 `README.md` 規則 4，差距不明顯就不判無效，寫「方向：看不到效果」。**追蹤數**和 12-27 比持平：IG 1,680、Threads 584；Threads 近 28 天連結點擊 16，也持平。always-on 第 4 則 3.7 天：IG 觸及 51、收藏 2，Threads 294 看、3 分享。subagent-fold 第 1 則 2.5 天 Threads 391 看、5 分享。**E1 第 1 則**：`topic_tag` 發布後回讀是 `kept`（Context Engineering），這份快照再讀一次也相同 | A5、A9 維持 trying，只記方向；always-on 第 4 則 12-31 滿 7 天，那天的快照補進來再看一次。後面 harness-tax 起的貼文已照 A5、A9 做好，照排程發 |
| 2026-12-27 | 2026-12-27（台北時間 23:39） | A1, A3, A4, A6 | subagent-fold 第 3 則剛發（不計） | 發布日快照，只記錄不判讀。追蹤數和 12-26 比：IG 1,680 持平、Threads 583→584。subagent-fold 第 1 則 2.1 天：Threads 390 看、5 分享，IG 看 77、觸及 27；第 2 則 1.9 天：Threads 242 看、2 分享，IG 看 67、觸及 29。Threads 近 28 天連結點擊 16，持平。第 1、2 則已回補第 3 則的連結 | 無；A5、A9 照舊等 always-on 第 3 則滿 7 天（12-28）再判讀 |
| 2026-12-27 | 2026-12-26（UTC；台北時間 12-27 00:57） | A11, A12, A13 | 0（都還沒開始） | **E2、E3、E4 的改前基準**，數字在各實驗的「改前基準」。追蹤數 IG 1,679→1,680、Threads 582→583。Threads 近 28 天連結點擊 16，其中 8 次點的是沒帶 UTM 的 blog 網址 | 新增 A11、A12、A13（trying） |
| 2026-12-26 | 2026-12-25（UTC，覆寫同日稍早那份；稍早版本在 git 635760b） | A1, A3, A4, A6 | subagent-fold 的 conway-law-agent-org-chart 剛發（不計）；第 1 則 0.1 天 | 發布日快照，只記錄不判讀。追蹤數 IG 1,679、Threads 582，和 12-25 稍早持平。subagent-fold 第 1 則 0.1 天：IG 看 27、觸及 8；Threads 272 看、2 回覆（已接近 always-on 第 4 則 1.3 天的 289）。第 1 則已回補 conway-law-agent-org-chart 的 Threads 連結 | 無；A5、A9 照舊等 always-on 第 3 則滿 7 天（12-28）再判讀 |
| 2026-12-24 | 2026-12-24（對照 2026-12-21） | A3, A4, A5, A6, A9 | always-on 第 4 則剛發（不計）；第 3 則 2.8 天、未滿 7 天 | 發布日快照，只記錄不判讀。always-on 第 1 則 11.3 天：IG 看 335、觸及 114、收藏 3；Threads 348 看、4 分享，和 12-21 幾乎持平。第 2 則 9.8 天：IG 128、Threads 153。第 3 則 2.8 天：IG 110、觸及 41、收藏 1；Threads 108 看。這份快照的 always-on-memory-anti-rot 還沒帶 `experiments`（套用紀錄是發布後才補），下次 pull 才會帶入 | 無；A5、A9 等第 3 則滿 7 天（12-28）再判讀 |
| 2026-12-21 | 2026-12-21（對照 2026-12-14 與基準 2026-11-21） | A3, A4, A5, A6, A9 | always-on 3 則：第 1 則 8.5 天、第 2 則 7.0 天、第 3 則剛發（不計）。滿 7 天的累計：A3 13、A4 10、A5 4（第 2 張真的放清單的只有 always-on 2 則）、A6 7、A9 2 | **追蹤數**：IG 1,680→1,679、Threads 586→582（7 天；期間沒有發新輪播，到 12-21 才發第 3 則）；比基準報告 IG 1,688、Threads 583 少 9 與 1。**第 1 則**：IG 看 323、觸及 109、收藏 3、點進個人檔案 2、追蹤 0；Threads 348 看、4 分享。前 11 則套用 action 的貼文在 6.5～10.5 天時中位數是 IG 看 160、觸及 51、收藏 0，Threads 159 看、0 分享，第 1 則約 2 倍；比基準中位數（IG 約 190、Threads 約 250，貼文較老）約 1.7 與 1.4 倍。12-14（1.5 天）到 12-21，IG 202→323 還在長，Threads 330→348 幾乎停了。**第 2 則**：IG 看 112、觸及 38、收藏 0；Threads 153 看、0 分享，低於基準，和前 11 則比 IG 較低、Threads 相當。**方向**：同一套寫法一高一低，A5、A9 還看不出穩定效果，未滿 3 則不判；差別可能在主題（第 1 則講成本與系統怎麼搭，第 2 則講核准與資安；推論）。A3：13 則 IG 追蹤全 0，點進個人檔案 > 0 有 5 則（基準 29 則有 14 則），看不到效果。A4：收藏中位數 0，和基準相同。A6：`replies` 含自己的連結回覆與回補回覆，扣掉後（估計）always-on 第 1 則 2、第 2 則 0，7 則中位數約 1。限制：這份快照抓取時表裡還沒有 always-on，所以它們的 `experiments` 是空的，下次 pull 才會帶入 | 新增 A9（trying）；A3～A6 維持 trying。第 3 則滿 7 天後再判讀 A5、A9 |
| 2026-12-01 | 2026-12-01 | A1, A3, A4 | A1：3（RAGU 1～3）；A4：4（RAGU 1～4）；A3：6（CER 2、3、RAGU 1～4）；RAGU 3、4 剛發 | 追蹤數 IG 1,685（持平）、Threads 582→583。RAGU 1（1.0 天）IG 看 108、收藏 2、追蹤 0；Threads 152 看、1 分享。RAGU 2（0.6 天）IG 看 64、點進個人檔案 1（A3 以來第一次 > 0）；Threads 223 看、4 分享（CER 三則 9～12 天 126～190 看、0～2 分享）。方向：Threads 看與分享起步明顯比 CER 好（A1 方向正面）；IG 追蹤仍 0。RAGU 系列完結，3～7 天後的快照再正式判讀 A1、A3、A4，並依 plan.md 再提 A7 | — |
| 2026-12-01 | 2026-11-30（UTC 23:35，覆寫同日稍早那份；稍早版本在 git 1a8e324） | A1, A3, A4 | A1、A4：2（RAGU 1 0.4 天、RAGU 2 剛發）；A3：4 | 追蹤數 IG 1,685、Threads 581→582。RAGU 1 0.4 天：IG 看 73、觸及 25、收藏 2、因這則追蹤 0、點進個人檔案 0；Threads 141 看、4 讚、1 分享（CER 三則 8～12 天才 125～189）。方向：Threads 起步比 CER 快，IG 追蹤仍 0；樣本太小，RAGU 前 3 則發完再判讀 A1、A4 | — |
| 2026-11-30 | 2026-11-30 | A1, A3, A4 | A3：3（CER 2、CER 3 各 8～9 天，RAGU 1 剛發）；A1、A4：1（剛發） | 追蹤數 IG 1,687→1,685、Threads 583→581（11-22 起 8 天，各 −2）。A3 兩則 CER 8～9 天：IG 因這則追蹤 0／0、點進個人檔案 0／0，Threads 189／139 看。方向：A3 在 IG 仍看不到效果；RAGU 1 剛發（IG 看 2），下次快照才有數字，A3 滿 3 則後下一份快照判讀 | — |
| 2026-11-22 | 2026-11-22 | A3 | 2（1 則 0.8 天、1 則剛發） | 追蹤數 IG 1,687、Threads 583，和前一份相同。A3 第 1 則（CER 2）0.8 天：IG 看 104、觸及 36、因這則追蹤 0、點進個人檔案 0；Threads 187（第 1 則 3.5 天才 123）。方向：IG 還沒有效果，Threads 略高；未滿 3 則、樣本太小，不判讀 | — |
| 2026-11-22 | 2026-11-21（UTC，覆寫基準那份；基準版本在 git afdfa40） | A3 | 1（剛發） | 追蹤數 IG 1,688→1,687、Threads 583→583（距基準約 1 天，無變化）；A3 第 1 則剛發，下次快照才有數字 | — |
| 2026-11-21 | 2026-11-21 | — | — | 建立基準（`reports/2026-11-21-baseline.md`），還沒有套用任何 action | — |

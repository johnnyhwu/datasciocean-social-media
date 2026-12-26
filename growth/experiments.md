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
| `judgment-skill-hard-rules-tool-code` | （未發布） | A1, A3, A4, A6 | 系列 subagent-fold 第 2 則：規則寫 prompt 還是 tool、元件放哪（系統分工）；可收藏「三個家」分類；8 張；Threads 結尾問哪條規則還只寫在 prompt |
| `conway-law-agent-org-chart` | 2026-12-26 | A1, A3, A4, A6 | 系列 subagent-fold 第 3 則：邊界是技術需要還是組織圖、eval 決定要不要折；8 張；Threads 結尾問哪條邊界其實是組織圖 |
| `clm-context-as-editable-file` | （未發布） | A1, A2, A3, A4, A6 | 系列 clm 第 1 則：context 變成檔案、模型用 Bash 改（系統怎麼搭）；可收藏「留／存檔／壓／刪／原地改」決策表；8 張；Threads 開場系統取捨句（A2 首次）、結尾問 context 爆掉怎麼處理 |
| `context-edit-cost-by-position` | （未發布） | A1, A2, A3, A4, A6 | 系列 clm 第 2 則：改 context 的成本看位置（KV 快取）、success-gated 效率獎勵（系統怎麼搭）；可收藏「改 context 前先問 3 題」；9 張；Threads 開場系統取捨句、結尾問會不會改開頭 |
| `clm-results-tight-budget-not-across-the-board` | （未發布） | A1, A2, A3, A4, A6 | 系列 clm 第 3 則：論文數字怎麼讀（相對值、best-of-three、dev 對 test）、什麼時候該放手給模型；可收藏「讀論文數字先問 3 題」；9 張；Threads 開場系統取捨句、結尾問會不會換成絕對值 |
| `discard-history-relevance-at-the-time` | （未發布） | A2, A3, A4, A5, A6 | 跨卡綜述獨立貼文（5 個來源、7 張卡）：Context 爆了怎麼辦；第 2 張放可收藏的五格決策表（A5 首次試）；9 張；Threads 開場「不是全部壓成摘要，而是每一塊各自決定」、結尾問踩過丟錯資料的坑嗎 |
| `agent-cost-cache-read-dominates` | 2026-12-11 | A2, A3, A4, A6 | 系列 agent-cost 第 1 則：帳單主角是 cache read；7 張；Threads 開場「大頭不是它寫的 code，而是每一輪重讀的歷史」、結尾問會不會清 context |
| `agent-cost-high-spend-failure-signal` | 2026-12-12 | A2, A3, A6 | 系列 agent-cost 第 2 則（併入 upfront-quote）：同題重跑差 30 倍、估價不準；10 張（超出 A4 目標 1 張）；Threads 開場 30 倍、結尾問預算上限怎麼定 |
| `always-on-sleep-wake-event-inbox` | 2026-12-13 | A3, A4, A5, A6, A9 | 系列 always-on 第 1 則：封面與 Threads 首句問「為什麼不會整天燒錢」；無前情提要，第 2 張「先做好這五件事」清單；7 張；帶走張追蹤 CTA；Threads 結尾問固定排程還是有事才醒。主題也接近 A1，但規劃時沒有以 A1 選題，看到成效後不補標 |
| `always-on-deferred-approval-toctou` | 2026-12-14 | A3, A4, A5, A6, A9 | 系列 always-on 第 2 則（併入 security-insider-threat）：痛點「主管晚 3 天才按同意，會不會多退一次款」；無前情提要，第 2 張上線檢查清單（六項）；8 張；帶走張追蹤 CTA；Threads 結尾問核准 API 有沒有檢查訂單版本 |
| `always-on-discernment-start-quiet` | 2026-12-21 | A3, A4, A5, A6, A9 | 系列 always-on 第 3 則：痛點「AI 助理太愛插嘴」；無前情提要，第 2 張「先做這六件事」清單；6 張（比 A4 目標 7～9 張再少 1 張）；帶走張追蹤 CTA；Threads 結尾問上次多嘴是什麼時候 |
| `always-on-memory-anti-rot` | 2026-12-24 | A3, A4, A5, A6, A9 | 系列 always-on 第 4 則（原排程 12-22，延到 12-24 17:01 台北時間發布）：痛點「AI 助理越用越亂、記一堆過時資料」；無前情提要，第 2 張「照這六件事整理」清單；7 張；帶走張收藏＋追蹤 CTA；Threads 結尾問記錯過什麼過時的事 |
| `harness-tax-success-model-cost-harness` | （未發布，排程 2026-12-31） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 1 則（併入 harness-tax-three-cost-sinks）：痛點「同一個 AI 模型換個外殼，帳單差 5.1 倍」；無前情提要，第 2 張選工具前的對照清單；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問算過工具定義吃掉多少 token 嗎 |
| `harness-component-ablations` | （未發布，排程 2027-01-01） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 2 則：痛點「叫 AI 開 Subagent 分工，成本直接飆 3～24 倍」；無前情提要，第 2 張改外殼設定前的五項清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問有沒有限制子代理再生子代理 |
| `compaction-threshold-escape-valve` | （未發布，排程 2027-01-02） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 3 則：讀者疑問「提早壓縮上下文想省錢？反而貴 1.70 倍」；無前情提要，第 2 張調壓縮門檻前的清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問壓縮門檻是預設值還是自己調過 |
| `harness-system-failure-modes` | （未發布，排程 2027-01-03） | A3, A4, A5, A6, A9 | 系列 harness-tax 第 4 則：情境痛點「AI 寫程式卡死 7.5 小時，問題不在模型」；無前情提要，第 2 張「外殼該替 AI 補上的五件事」清單；8 張；帶走張收藏＋追蹤 CTA；Threads 結尾問指令逾時設多久 |
| `toolset-vs-bash-capability-crossover` | （未發布，排程 2027-01-04） | A3, A4, A5, A6, A9 | 系列 harness-design 第 1 則：反直覺斷言「強模型只給一個 Bash，成本砍 53%、成功率不降反升」；無前情提要，第 2 張配工具前的四個問題；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問換模型時有沒有重測工具配置 |
| `context-mgmt-survival-staged-elision` | （未發布，排程 2027-01-05） | A3, A4, A5, A6, A9 | 系列 harness-design 第 2 則：數字落差「32k 視窗不做上下文管理，550B 強模型只剩 6.4%」；無前情提要，第 2 張管對話歷史的五步；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問壓縮上下文是刪還是摘要 |
| `planning-scaffold-vs-brake` | （未發布，排程 2027-01-06） | A3, A4, A5, A6, A9 | 系列 harness-design 第 3 則：讀者疑問「要不要叫 AI 先列計畫？弱模型救命、強模型省 30%」；無前情提要，第 2 張加計畫功能前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問有沒有用待辦清單 |
| `harness-design-conditional-system` | （未發布，排程 2027-01-07） | A3, A4, A5, A6, A9 | 系列 harness-design 第 4 則：反直覺斷言「跑了 176 組實驗，Agent 外殼沒有標準答案」；無前情提要，第 2 張換模型前重測的五項；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問換模型會不會重測外殼設定 |
| `activesaddler-curriculum-overview-results` | （未發布，排程 2027-01-08） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 1 則（併入 cost-per-patch 卡）：數字落差「同樣練到 58.5%，題目隨機排要多花 4.6 倍的錢」；無前情提要，第 2 張自動修外殼前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問題目順序是不是寫死的 |
| `activesaddler-llm-arm-scoring` | （未發布，排程 2027-01-09） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 2 則（併入 failure-pattern-arms 卡）：反直覺斷言「Agent 重跑過關，不代表弱點修好了」；無前情提要，第 2 張追蹤弱點前的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問怎麼判斷 bug 真的修好 |
| `activesaddler-explore-pull-draw` | （未發布，排程 2027-01-10） | A3, A4, A5, A6, A9 | 系列 active-saddler 第 3 則：讀者疑問「該回頭修舊 bug，還是去找新 bug？」；無前情提要，第 2 張維護評測集的五點；9 張；帶走張收藏＋追蹤 CTA；Threads 結尾問評測集多久全量重跑 |

## 對照實驗 E1：Threads topic_tag

2026-12-27 登記，action 是 `plan.md` 的 A10。**問題**：Threads 貼文加 1 個精準的 `topic_tag`，瀏覽會不會變多？

- **做法**：照排程順序的 12 則，有／無標籤交替，各 6 則。發布前就分好組，不因為貼文好壞換組；排程日期變了照原組別發。只差標籤，正文、圖與其他 action 照原計畫。
- **執行**：「有」組發布前在 spec 寫 `threads.topic_tag`（建議標籤可換成更準的，換了就改這張表），重跑 `check_a.py` 與 `build_package.py`；「無」組不寫，正文也不能有 `#字詞`（平台會自動當成標籤，2026-12-21 的 `always-on-discernment-start-quiet` 就這樣被標成 engineering）。spec 和組別對不上，`threads_publish.py` 的 dry-run 會警告。
- **判讀**：每則滿 7 天後，比兩組**第 7 天（±1 天）Threads views 的中位數**。有標籤組 ≥ 1.5 倍 → **保留**（A10 改 `kept`，寫進 `threads-and-caption.md`）；不到 1.5 倍 → **不保留**（A10 改 `dropped`）。這個門檻只用在 E1，取代 `README.md` 規則 4 的一般門檻。
- **不計入**：標籤被平台丟掉、對照組卻有標籤、讀不到標籤、沒有第 7 天快照。任一組剩不到 4 則就寫「樣本不足」，不硬判。
- **時間**：最後一則預定 2027-01-08，最早 2027-01-15 判讀。之後沒有新貼文時，仍要在每則滿 7 天那天跑 `insights.py pull`，不然沒有第 7 天的數字。
- **看結果**：`insights.py align` 最後一段自動算兩組中位數、倍數與結論。
- **限制**：每組只有 6 則，一則爆紅就會影響結果。系列第 1 則在「有」組 1 則、「無」組 3 則，另外主題與發文日期也沒有控制。

| # | 觀念 | 預定發布日 | 組別 | 建議標籤 |
|---|---|---|---|---|
| 1 | `clm-context-as-editable-file` | 2026-12-28 | 有 | Context Engineering |
| 2 | `context-edit-cost-by-position` | 2026-12-29 | 無 | — |
| 3 | `clm-results-tight-budget-not-across-the-board` | 2026-12-30 | 有 | Context Engineering |
| 4 | `harness-tax-success-model-cost-harness` | 2026-12-31 | 無 | — |
| 5 | `harness-component-ablations` | 2027-01-01 | 有 | AI Agent |
| 6 | `compaction-threshold-escape-valve` | 2027-01-02 | 無 | — |
| 7 | `harness-system-failure-modes` | 2027-01-03 | 有 | AI Coding |
| 8 | `toolset-vs-bash-capability-crossover` | 2027-01-04 | 無 | — |
| 9 | `context-mgmt-survival-staged-elision` | 2027-01-05 | 有 | Context Engineering |
| 10 | `planning-scaffold-vs-brake` | 2027-01-06 | 無 | — |
| 11 | `harness-design-conditional-system` | 2027-01-07 | 有 | AI Agent |
| 12 | `activesaddler-curriculum-overview-results` | 2027-01-08 | 無 | — |

## 判讀紀錄

每次發布後的判讀寫在這裡（新的在上面）：日期、用哪個快照、哪個 action 有幾則、結果或方向、狀態有沒有改。

| 日期 | 快照 | action | 則數 | 結果 | 狀態變化 |
|---|---|---|---|---|---|
| 2026-12-26 | 2026-12-25（UTC，覆寫同日稍早那份；稍早版本在 git 635760b） | A1, A3, A4, A6 | subagent-fold 的 conway-law-agent-org-chart 剛發（不計）；第 1 則 0.1 天 | 發布日快照，只記錄不判讀。追蹤數 IG 1,679、Threads 582，和 12-25 稍早持平。subagent-fold 第 1 則 0.1 天：IG 看 27、觸及 8；Threads 272 看、2 回覆（已接近 always-on 第 4 則 1.3 天的 289）。第 1 則已回補 conway-law-agent-org-chart 的 Threads 連結 | 無；A5、A9 照舊等 always-on 第 3 則滿 7 天（12-28）再判讀 |
| 2026-12-24 | 2026-12-24（對照 2026-12-21） | A3, A4, A5, A6, A9 | always-on 第 4 則剛發（不計）；第 3 則 2.8 天、未滿 7 天 | 發布日快照，只記錄不判讀。always-on 第 1 則 11.3 天：IG 看 335、觸及 114、收藏 3；Threads 348 看、4 分享，和 12-21 幾乎持平。第 2 則 9.8 天：IG 128、Threads 153。第 3 則 2.8 天：IG 110、觸及 41、收藏 1；Threads 108 看。這份快照的 always-on-memory-anti-rot 還沒帶 `experiments`（套用紀錄是發布後才補），下次 pull 才會帶入 | 無；A5、A9 等第 3 則滿 7 天（12-28）再判讀 |
| 2026-12-21 | 2026-12-21（對照 2026-12-14 與基準 2026-11-21） | A3, A4, A5, A6, A9 | always-on 3 則：第 1 則 8.5 天、第 2 則 7.0 天、第 3 則剛發（不計）。滿 7 天的累計：A3 13、A4 10、A5 4（第 2 張真的放清單的只有 always-on 2 則）、A6 7、A9 2 | **追蹤數**：IG 1,680→1,679、Threads 586→582（7 天；期間沒有發新輪播，到 12-21 才發第 3 則）；比基準報告 IG 1,688、Threads 583 少 9 與 1。**第 1 則**：IG 看 323、觸及 109、收藏 3、點進個人檔案 2、追蹤 0；Threads 348 看、4 分享。前 11 則套用 action 的貼文在 6.5～10.5 天時中位數是 IG 看 160、觸及 51、收藏 0，Threads 159 看、0 分享，第 1 則約 2 倍；比基準中位數（IG 約 190、Threads 約 250，貼文較老）約 1.7 與 1.4 倍。12-14（1.5 天）到 12-21，IG 202→323 還在長，Threads 330→348 幾乎停了。**第 2 則**：IG 看 112、觸及 38、收藏 0；Threads 153 看、0 分享，低於基準，和前 11 則比 IG 較低、Threads 相當。**方向**：同一套寫法一高一低，A5、A9 還看不出穩定效果，未滿 3 則不判；差別可能在主題（第 1 則講成本與系統怎麼搭，第 2 則講核准與資安；推論）。A3：13 則 IG 追蹤全 0，點進個人檔案 > 0 有 5 則（基準 29 則有 14 則），看不到效果。A4：收藏中位數 0，和基準相同。A6：`replies` 含自己的連結回覆與回補回覆，扣掉後（估計）always-on 第 1 則 2、第 2 則 0，7 則中位數約 1。限制：這份快照抓取時表裡還沒有 always-on，所以它們的 `experiments` 是空的，下次 pull 才會帶入 | 新增 A9（trying）；A3～A6 維持 trying。第 3 則滿 7 天後再判讀 A5、A9 |
| 2026-12-01 | 2026-12-01 | A1, A3, A4 | A1：3（RAGU 1～3）；A4：4（RAGU 1～4）；A3：6（CER 2、3、RAGU 1～4）；RAGU 3、4 剛發 | 追蹤數 IG 1,685（持平）、Threads 582→583。RAGU 1（1.0 天）IG 看 108、收藏 2、追蹤 0；Threads 152 看、1 分享。RAGU 2（0.6 天）IG 看 64、點進個人檔案 1（A3 以來第一次 > 0）；Threads 223 看、4 分享（CER 三則 9～12 天 126～190 看、0～2 分享）。方向：Threads 看與分享起步明顯比 CER 好（A1 方向正面）；IG 追蹤仍 0。RAGU 系列完結，3～7 天後的快照再正式判讀 A1、A3、A4，並依 plan.md 再提 A7 | — |
| 2026-12-01 | 2026-11-30（UTC 23:35，覆寫同日稍早那份；稍早版本在 git 1a8e324） | A1, A3, A4 | A1、A4：2（RAGU 1 0.4 天、RAGU 2 剛發）；A3：4 | 追蹤數 IG 1,685、Threads 581→582。RAGU 1 0.4 天：IG 看 73、觸及 25、收藏 2、因這則追蹤 0、點進個人檔案 0；Threads 141 看、4 讚、1 分享（CER 三則 8～12 天才 125～189）。方向：Threads 起步比 CER 快，IG 追蹤仍 0；樣本太小，RAGU 前 3 則發完再判讀 A1、A4 | — |
| 2026-11-30 | 2026-11-30 | A1, A3, A4 | A3：3（CER 2、CER 3 各 8～9 天，RAGU 1 剛發）；A1、A4：1（剛發） | 追蹤數 IG 1,687→1,685、Threads 583→581（11-22 起 8 天，各 −2）。A3 兩則 CER 8～9 天：IG 因這則追蹤 0／0、點進個人檔案 0／0，Threads 189／139 看。方向：A3 在 IG 仍看不到效果；RAGU 1 剛發（IG 看 2），下次快照才有數字，A3 滿 3 則後下一份快照判讀 | — |
| 2026-11-22 | 2026-11-22 | A3 | 2（1 則 0.8 天、1 則剛發） | 追蹤數 IG 1,687、Threads 583，和前一份相同。A3 第 1 則（CER 2）0.8 天：IG 看 104、觸及 36、因這則追蹤 0、點進個人檔案 0；Threads 187（第 1 則 3.5 天才 123）。方向：IG 還沒有效果，Threads 略高；未滿 3 則、樣本太小，不判讀 | — |
| 2026-11-22 | 2026-11-21（UTC，覆寫基準那份；基準版本在 git afdfa40） | A3 | 1（剛發） | 追蹤數 IG 1,688→1,687、Threads 583→583（距基準約 1 天，無變化）；A3 第 1 則剛發，下次快照才有數字 | — |
| 2026-11-21 | 2026-11-21 | — | — | 建立基準（`reports/2026-11-21-baseline.md`），還沒有套用任何 action | — |

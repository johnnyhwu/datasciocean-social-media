# 發布包總覽（程式產生，不手改）

每則貼文一個資料夾，打開裡面的 `README.md`；IG 看 `ig/post.md`，Threads 看 `threads/post.md`。

## 待發布

- Agent 外殼優化：先修哪一題 第 1 則：[同樣練到 58.5%，題目隨機排要花 4.6 倍的錢](active-saddler/activesaddler-curriculum-overview-results/README.md)
- Agent 外殼優化：先修哪一題 第 2 則：[Agent 重跑過關，不代表弱點修好了](active-saddler/activesaddler-llm-arm-scoring/README.md)
- Agent 外殼優化：先修哪一題 第 3 則：[該回頭修舊 bug，還是去找新 bug？](active-saddler/activesaddler-explore-pull-draw/README.md)
- Agent Skill 實測 第 1 則：[SKILL.md 治得好粗心，治不好判斷力](agent-skill/agent-skill-fixes-slips-not-judgment/README.md)
- Agent Skill 實測 第 2 則：[只拿失敗案例寫 Skill，還不如不寫](agent-skill/agent-skill-distill-from-successes/README.md)
- Agent Skill 實測 第 3 則：[Skill 裝到 100 個，選準率掉到約九分之一](agent-skill/agent-skill-library-precision-vs-success/README.md)
- 讓模型自己改 Context 第 2 則：[改 context 越前面越貴；只獎勵便宜，模型會直接放棄](clm/context-edit-cost-by-position/README.md)
- 讓模型自己改 Context 第 3 則：[論文說高 11.4%，換成絕對值約 6 點](clm/clm-results-tight-budget-not-across-the-board/README.md)
- Coding Agent 外殼怎麼設計 第 1 則：[強模型只給一個 Bash，成本砍 53%、成功率不降反升](harness-design/toolset-vs-bash-capability-crossover/README.md)
- Coding Agent 外殼怎麼設計 第 2 則：[32k 視窗不做上下文管理，550B 強模型只剩 6.4%](harness-design/context-mgmt-survival-staged-elision/README.md)
- Coding Agent 外殼怎麼設計 第 3 則：[要不要叫 AI 先列計畫？弱模型救命、強模型省 30%](harness-design/planning-scaffold-vs-brake/README.md)
- Coding Agent 外殼怎麼設計 第 4 則：[跑了 176 組實驗，Agent 外殼沒有標準答案](harness-design/harness-design-conditional-system/README.md)
- Coding Agent 外殼實測 第 1 則：[同一個 AI 模型換個外殼，帳單差 5.1 倍](harness-tax/harness-tax-success-model-cost-harness/README.md)
- Coding Agent 外殼實測 第 2 則：[叫 AI 開 Subagent 分工，成本直接飆 3～24 倍](harness-tax/harness-component-ablations/README.md)
- Coding Agent 外殼實測 第 3 則：[提早壓縮上下文想省錢，反而更貴更慢？](harness-tax/compaction-threshold-escape-valve/README.md)
- Coding Agent 外殼實測 第 4 則：[AI 寫程式卡死 7.5 小時，問題不在模型](harness-tax/harness-system-failure-modes/README.md)
- 獨立貼文：[corpusmap-entity-map-method](standalone/corpusmap-entity-map-method/README.md)
- 獨立貼文：[decisionrag-tree-navigation-decision-model](standalone/decisionrag-tree-navigation-decision-model/README.md)
- 獨立貼文：[graph-vs-vector-clustering-modularity](standalone/graph-vs-vector-clustering-modularity/README.md)
- 獨立貼文：[multi-document-vs-multi-hop](standalone/multi-document-vs-multi-hop/README.md)

## Agent 外殼優化：先修哪一題（`active-saddler`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `activesaddler-curriculum-overview-results`＋`activesaddler-cost-per-patch-vs-accuracy` | 同樣練到 58.5%，題目隨機排要花 4.6 倍的錢 | 待發布 | 待發布 | [README](activesaddler-curriculum-overview-results/README.md) |
| 2 | `activesaddler-llm-arm-scoring`＋`activesaddler-failure-pattern-arms` | Agent 重跑過關，不代表弱點修好了 | 待發布 | 待發布 | [README](activesaddler-llm-arm-scoring/README.md) |
| 3 | `activesaddler-explore-pull-draw` | 該回頭修舊 bug，還是去找新 bug？ | 待發布 | 待發布 | [README](activesaddler-explore-pull-draw/README.md) |

## AI Coding Agent 帳單拆解（`agent-cost`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `agent-cost-cache-read-dominates` | AI 寫 code 的帳單，大頭不是寫 code | 已發布 | 已發布 | [README](agent-cost-cache-read-dominates/README.md) |
| 2 | `agent-cost-high-spend-failure-signal`＋`agent-cost-upfront-quote-unreliable` | 同一題重跑，AI 帳單可以差 30 倍 | 已發布 | 已發布 | [README](agent-cost-high-spend-failure-signal/README.md) |

## Agent Skill 實測（`agent-skill`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `agent-skill-fixes-slips-not-judgment`＋`agent-skill-procedural-anchor` | SKILL.md 治得好粗心，治不好判斷力 | 待發布 | 待發布 | [README](agent-skill-fixes-slips-not-judgment/README.md) |
| 2 | `agent-skill-distill-from-successes`＋`agent-skill-gain-vs-raw-uncertain` | 只拿失敗案例寫 Skill，還不如不寫 | 待發布 | 待發布 | [README](agent-skill-distill-from-successes/README.md) |
| 3 | `agent-skill-library-precision-vs-success` | Skill 裝到 100 個，選準率掉到約九分之一 | 待發布 | 待發布 | [README](agent-skill-library-precision-vs-success/README.md) |

## 24 小時 AI 助理怎麼做（`always-on`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `always-on-sleep-wake-event-inbox` | 24 小時幫你跑任務的 AI，為什麼不會整天燒錢？ | 已發布 | 已發布 | [README](always-on-sleep-wake-event-inbox/README.md) |
| 2 | `always-on-deferred-approval-toctou`＋`always-on-security-insider-threat` | 主管晚 3 天才按「同意」，AI 會不會多退一次款？ | 已發布 | 已發布 | [README](always-on-deferred-approval-toctou/README.md) |
| 3 | `always-on-discernment-start-quiet` | AI 助理太愛插嘴？讓它該閉嘴就閉嘴 | 已發布 | 已發布 | [README](always-on-discernment-start-quiet/README.md) |
| 4 | `always-on-memory-anti-rot`＋`persistent-agent-goal-engineering` | AI 助理越用越亂、記一堆過時資料？ | 已發布 | 已發布 | [README](always-on-memory-anti-rot/README.md) |

## 給 Agent 一個 Bash 就夠了？（`bash-agent`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `bash-vs-typed-tools-results` | 拿掉 60 個專用工具，只給 AI 一個 Bash | 已發布 | 已發布 | [README](bash-vs-typed-tools-results/README.md) |
| 2 | `intermediate-results-out-of-context`＋`ptc-batching-vs-reach` | 讓 500 筆資料進上下文，之後每一輪都在付錢 | 已發布 | 已發布 | [README](intermediate-results-out-of-context/README.md) |
| 3 | `bash-add-ons-no-detectable-gain`＋`baseline-who-built-it` | 在 Bash 上再加工具，看不出分數好處 | 已發布 | 已發布 | [README](bash-add-ons-no-detectable-gain/README.md) |

## 拆解 CER：不只數票，還要看 AI 有多大信心（`cer`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `cer-process-confidence-weighted-voting` | 不只數票，把每一票的信心加起來 | 已發布 | 已發布 | [README](cer-process-confidence-weighted-voting/README.md) |
| 2 | `cer-critical-token-confidence` | 整句平均會被廢話稀釋，只看關鍵字 | 已發布 | 已發布 | [README](cer-critical-token-confidence/README.md) |
| 3 | `cer-results-how-to-read` | 數學比問答穩，因為信心補不了沒學過的知識 | 已發布 | 已發布 | [README](cer-results-how-to-read/README.md) |

## 拆解 Cerebras 知識庫：資料怎麼進來，答案怎麼出去（`cerebras-rag`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `rag-narrow-waist`＋`slack-distillation-and-bursting` | Slack、Wiki、程式碼、Jira，怎麼塞進同一張表？ | 已發布 | 已發布 | [README](rag-narrow-waist/README.md) |
| 2 | `slack-vector-failure-orthogonal-signals`＋`rrf-rank-fusion` | 搜尋出三種毛病，Cerebras 不是多加幾招，是一種毛病配一帖藥 | 已發布 | 已發布 | [README](slack-vector-failure-orthogonal-signals/README.md) |
| 3 | `rag-planner-single-round-vs-agentic`＋`retrieval-reasoning-decoupling` | 搜尋每次都把所有工具叫一遍？又慢又貴 | 已發布 | 已發布 | [README](rag-planner-single-round-vs-agentic/README.md) |

## Claude Code：怎麼讓 AI 敢自己改你的程式（`claude-code`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `claude-code-agentic-loop-and-tools`＋`claude-code-permission-blast-radius` | 讓 Claude Code 自己改檔案、下指令，不會出事嗎？ | 已發布 | 已發布 | [README](claude-code-agentic-loop-and-tools/README.md) |
| 2 | `claude-code-extension-and-context` | Claude Code 靠六個機制，擴充能力又管住 context | 已發布 | 已發布 | [README](claude-code-extension-and-context/README.md) |

## 讓模型自己改 Context（`clm`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `clm-context-as-editable-file`＋`context-chunk-keep-offload-compress-delete` | 把 context 變成一個檔案，讓模型自己改 | 已發布 | 已發布 | [README](clm-context-as-editable-file/README.md) |
| 2 | `context-edit-cost-by-position`＋`success-gated-efficiency-advantage` | 改 context 越前面越貴；只獎勵便宜，模型會直接放棄 | 待發布 | 待發布 | [README](context-edit-cost-by-position/README.md) |
| 3 | `clm-results-tight-budget-not-across-the-board`＋`clm-text-steering-and-skill-evolution` | 論文說高 11.4%，換成絕對值約 6 點 | 待發布 | 待發布 | [README](clm-results-tight-budget-not-across-the-board/README.md) |

## Coding Agent 外殼怎麼設計（`harness-design`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `toolset-vs-bash-capability-crossover` | 強模型只給一個 Bash，成本砍 53%、成功率不降反升 | 待發布 | 待發布 | [README](toolset-vs-bash-capability-crossover/README.md) |
| 2 | `context-mgmt-survival-staged-elision` | 32k 視窗不做上下文管理，550B 強模型只剩 6.4% | 待發布 | 待發布 | [README](context-mgmt-survival-staged-elision/README.md) |
| 3 | `planning-scaffold-vs-brake` | 要不要叫 AI 先列計畫？弱模型救命、強模型省 30% | 待發布 | 待發布 | [README](planning-scaffold-vs-brake/README.md) |
| 4 | `harness-design-conditional-system` | 跑了 176 組實驗，Agent 外殼沒有標準答案 | 待發布 | 待發布 | [README](harness-design-conditional-system/README.md) |

## Coding Agent 外殼實測（`harness-tax`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `harness-tax-success-model-cost-harness`＋`harness-tax-three-cost-sinks` | 同一個 AI 模型換個外殼，帳單差 5.1 倍 | 待發布 | 待發布 | [README](harness-tax-success-model-cost-harness/README.md) |
| 2 | `harness-component-ablations` | 叫 AI 開 Subagent 分工，成本直接飆 3～24 倍 | 待發布 | 待發布 | [README](harness-component-ablations/README.md) |
| 3 | `compaction-threshold-escape-valve` | 提早壓縮上下文想省錢，反而更貴更慢？ | 待發布 | 待發布 | [README](compaction-threshold-escape-valve/README.md) |
| 4 | `harness-system-failure-modes` | AI 寫程式卡死 7.5 小時，問題不在模型 | 待發布 | 待發布 | [README](harness-system-failure-modes/README.md) |

## JEV 串接 Judge 系列（`jev-cascade`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `jev-cascade-overview` | 便宜的 Judge 先判，沒把握才轉給 GPT-6 | 已發布 | 已發布 | [README](jev-cascade-overview/README.md) |
| 2 | `judge-readable-vs-derive`＋`confidence-three-metrics` | Judge 能不能用，先問答案能不能讀出來或核對 | 已發布 | 已發布 | [README](judge-readable-vs-derive/README.md) |
| 3 | `cascade-complementary-errors`＋`cascade-threshold-and-failure-mode` | 串接為什麼成立，門檻選錯又會怎樣 | 已發布 | 已發布 | [README](cascade-complementary-errors/README.md) |

## 拆解 LLM-as-a-Verifier：AI 怎麼替 AI 打分數（`llm-as-a-verifier`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `verifier-expected-value-vs-argmax`＋`verifier-three-knobs-g-k-c` | 叫 AI 打 1 到 5 分，為什麼一堆平手？ | 已發布 | 已發布 | [README](verifier-expected-value-vs-argmax/README.md) |
| 2 | `ppt-pivot-tournament`＋`verifier-three-knobs-g-k-c` | 從 20 個答案挑最好的，AI 評審不必兩兩都比 | 已發布 | 已發布 | [README](ppt-pivot-tournament/README.md) |
| 3 | `verifier-results-how-to-read` | 論文說 LLM-as-a-Verifier 表現最好，功勞真的是它的嗎？ | 已發布 | 已發布 | [README](verifier-results-how-to-read/README.md) |

## Persona-Aware-D2S: 同一份文件，怎麼長出不同簡報（`persona-aware-d2s`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `persona-d2s-task-and-pipeline` | 同一份文件，怎麼長出四種簡報？ | 已發布 | 已發布 | [README](persona-d2s-task-and-pipeline/README.md) |
| 2 | `persona-d2s-training-design-flaws` | 80 筆資料訓出來的模型，能信嗎？ | 已發布 | 已發布 | [README](persona-d2s-training-design-flaws/README.md) |
| 3 | `persona-d2s-what-to-borrow` | 不用訓練就能抄的兩招，各有什麼代價？ | 已發布 | 已發布 | [README](persona-d2s-what-to-borrow/README.md) |

## 拆解 Prompt Repetition：提示詞為什麼要貼兩次（`prompt-repetition`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `prompt-repetition-causal-bottleneck-and-fix` | 把提示詞貼兩次，第二遍就看得到全文 | 已發布 | 已發布 | [README](prompt-repetition-causal-bottleneck-and-fix/README.md) |
| 2 | `prompt-repetition-free-lunch-latency` | 輸入變兩倍長，為什麼幾乎沒變慢？ | 已發布 | 已發布 | [README](prompt-repetition-free-lunch-latency/README.md) |
| 3 | `prompt-repetition-results-and-boundary` | 70 組裡 47 勝 0 敗，叫 AI 先推理就變中性 | 已發布 | 已發布 | [README](prompt-repetition-results-and-boundary/README.md) |

## GraphRAG 值不值得做（`ragu`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `ragu-results-peeling-confounds` | 換一句提示詞 +16.9%，加一整張知識圖 +1.2% | 已發布 | 已發布 | [README](ragu-results-peeling-confounds/README.md) |
| 2 | `retrieval-recall-not-answer-quality` | 資料撈得越多，AI 答得越好？ | 已發布 | 已發布 | [README](retrieval-recall-not-answer-quality/README.md) |
| 3 | `ragu-pipeline-two-stage-extraction-consolidation` | AI 會把同一個東西寫成兩個名字 | 已發布 | 已發布 | [README](ragu-pipeline-two-stage-extraction-consolidation/README.md) |
| 4 | `small-extractor-saturation-not-scale` | 小模型夠用，是因為題目太簡單 | 已發布 | 已發布 | [README](small-extractor-saturation-not-scale/README.md) |

## SAG：不先建圖，查詢時才連（`sag`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `sag-latent-hyperedge-one-hop`＋`multihop-vector-vs-graphrag-pain-points` | Multi-Hop 推理，一定要先建知識圖譜嗎？ | 已發布 | 已發布 | [README](sag-latent-hyperedge-one-hop/README.md) |
| 2 | `sag-sql-vector-llm-division-and-funnel` | SQL、向量、LLM 怎麼分工？ | 已發布 | 已發布 | [README](sag-sql-vector-llm-division-and-funnel/README.md) |
| 3 | `sag-results-and-gain-source` | SAG 的成績從哪來？ | 已發布 | 已發布 | [README](sag-results-and-gain-source/README.md) |
| 4 | `sag-tradeoffs-price-paid` | SAG 付出了什麼代價？ | 已發布 | 已發布 | [README](sag-tradeoffs-price-paid/README.md) |

## SkillOpt: 自動優化你的 Agent Skill（`skillopt`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `skillopt-overview` | Skill 怎麼調才有效？讓 AI 照紀律自己調 | 已發布 | 已發布 | [README](skillopt-overview/README.md) |
| 2 | `skillopt-batch-evidence-minibatch`＋`skillopt-bounded-edit-budget` | 該改哪裡、改多少？別被一次失敗牽著走 | 已發布 | 已發布 | [README](skillopt-batch-evidence-minibatch/README.md) |
| 3 | `skillopt-blind-acceptance-gate`＋`skillopt-epoch-level-control` | 改完真的有變好嗎？拿沒看過的題目測試它 | 已發布 | 已發布 | [README](skillopt-blind-acceptance-gate/README.md) |

## 該不該拆 Subagent？（`subagent-fold`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `subagent-boundary-lossy-handoff`＋`single-loop-progressive-disclosure` | 每拆一個 subagent，就多一次會掉細節的傳話 | 已發布 | 已發布 | [README](subagent-boundary-lossy-handoff/README.md) |
| 2 | `conway-law-agent-org-chart`＋`subagent-fold-eval-gated-migration` | 多切一個 agent 之前，先問它是不是組織圖 | 已發布 | 已發布 | [README](conway-law-agent-org-chart/README.md) |
| 3 | `judgment-skill-hard-rules-tool-code` | 規則寫在 prompt 是拜託，寫進 tool 才擋得住 | 已發布 | 已發布 | [README](judgment-skill-hard-rules-tool-code/README.md) |

## AI 的決策品味（`tasteful-agent`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `pairwise-eval-swap-order-twice` | 永遠只選 A 的 AI，憑什麼二選一拿 50%？ | 未做 | 未做 | [README](pairwise-eval-swap-order-twice/README.md) |
| 2 | `taste-bench-frontier-results`＋`taste-fork-outcome-labels` | 最強的 AI，選對方向只有 59.7% | 未做 | 未做 | [README](taste-bench-frontier-results/README.md) |
| 3 | `taste-privileged-teacher-distillation`＋`taste-advice-deployment-gap`＋`forward-kl-truncation-teacher-topk` | AI 的品味能訓練嗎？先問岔路口是誰找的 | 未做 | 未做 | [README](taste-privileged-teacher-distillation/README.md) |

## 拆解 UniversalRAG：先問這題該去哪裡查（`universal-rag`）

| 發文順序 | 觀念 | 標題（planned_title） | IG | Threads | 打開 |
|---|---|---|---|---|---|
| 1 | `universalrag-routing-over-unified-embedding` | 答案明明在圖片裡，AI 搜尋卻先去翻文字 | 已發布 | 已發布 | [README](universalrag-routing-over-unified-embedding/README.md) |
| 2 | `universalrag-router-design-and-rollout` | AI 怎麼決定這題去哪裡查？ | 已發布 | 已發布 | [README](universalrag-router-design-and-rollout/README.md) |

## 獨立貼文（沒有系列）

| 觀念 | IG | Threads | 打開 |
|---|---|---|---|
| `bradley-terry-pairwise-preference` | 已發布 | 已發布 | [README](standalone/bradley-terry-pairwise-preference/README.md) |
| `corpusmap-entity-map-method` | 待發布 | 待發布 | [README](standalone/corpusmap-entity-map-method/README.md) |
| `decision-transformer-reward-conditioning` | 已發布 | 已發布 | [README](standalone/decision-transformer-reward-conditioning/README.md) |
| `decisionrag-tree-navigation-decision-model` | 待發布 | 待發布 | [README](standalone/decisionrag-tree-navigation-decision-model/README.md) |
| `discard-history-relevance-at-the-time` | 未做 | 未做 | [README](standalone/discard-history-relevance-at-the-time/README.md) |
| `graph-vs-vector-clustering-modularity` | 待發布 | 待發布 | [README](standalone/graph-vs-vector-clustering-modularity/README.md) |
| `multi-document-vs-multi-hop` | 待發布 | 待發布 | [README](standalone/multi-document-vs-multi-hop/README.md) |


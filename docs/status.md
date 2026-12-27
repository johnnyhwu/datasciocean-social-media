# Stage 2 目前狀態

各系列進度、跨系列的決定與待決事項。**每則的狀態與發布網址不寫在這裡**：看 `state.py status`、`state/<觀念 id>.yaml` 的 `posts[].url` 與 `out/README.md`；發文日期看 `state.py schedule list`；Reels／Threads Video 看 `state/*-publish-log.jsonl`（`kind: reel`／`short_video`）。單一系列的規劃理由、用語、人的決定在 `series/<系列 id>/series.md`，逐則歷史在該貼文的 `_build/progress.md`。

更新時機：開新系列、人 review 結果、系列發完。不記逐則流水帳。

## 進行中

| 系列 | 則數 | 進度 | 下一步 |
|---|---|---|---|
| `clm` | 3 | 已鎖定、`ready`、已排程 | 照排程發 |
| `harness-tax` | 4 | 人已接受並鎖定、`ready`、已排程 | 照排程發 |
| `harness-design` | 4 | 人已接受並鎖定、`ready`、已排程 | 照排程發 |
| `active-saddler` | 3 | 人已接受並鎖定、`ready`、已排程 | 照排程發 |
| `tasteful-agent` | 3 | 審查全過；**待人 review**，未標 `ready`、未排程 | 人接受後 `state.py ready`、鎖定、排程 |
| `decisionrag-tree-navigation-decision-model`（獨立貼文，E2 的 RAG 第 1 則） | 1 | 人已接受（2026-12-27）、`ready`、已排程 2026-12-31 | 照排程發 |
| `corpusmap-entity-map-method`（獨立貼文，E2 的 RAG 第 2 則） | 1 | 審查全過；**待人 review**，未標 `ready`；已用 `--pending-review` 佔 2027-01-03 | 人接受後 `state.py ready`；2027-01-03 前沒接受就不發 |
| `graph-vs-vector-clustering-modularity`（獨立貼文，E2 的 RAG 第 3 則） | 1 | 審查全過；**待人 review**，未標 `ready`；已用 `--pending-review` 佔 2027-01-06 | 人接受後 `state.py ready`；2027-01-06 前沒接受就不發 |
| `multi-document-vs-multi-hop`（獨立貼文，E2 的 RAG 第 4 則） | 1 | 審查全過；**待人 review**，未標 `ready`；已用 `--pending-review` 佔 2027-01-09 | 人接受後 `state.py ready`；2027-01-09 前沒接受就不發 |
| `discard-history-relevance-at-the-time`（獨立貼文，跨卡綜述） | 1 | 審查全過；**待人 review**，未標 `ready`、未排程 | 人接受後 `state.py ready`、排程 |

## 已發完

| 系列或獨立貼文 | 則數 | 視覺風格 | 發布期間 |
|---|---|---|---|
| `jev-cascade` | 3 | 潮線（寫法已過時，不當範例） | 2026-10-07～10-10 |
| `skillopt` | 3 | 等深線 `contour` | 2026-10-12～10-14 |
| `persona-aware-d2s` | 3 | 一式四份 `cards` | 2026-10-15～10-17 |
| `decision-transformer-reward-conditioning`（獨立） | 1 | 地平線 `horizon` | 2026-10-21 |
| `bradley-terry-pairwise-preference`（獨立） | 1 | 蹺蹺板 `seesaw` | 2026-10-23 |
| `sag` | 4 | 探照燈 `spotlight` | 2026-10-25～10-28 |
| `claude-code` | 2 | 視窗 `window` | 2026-10-29～10-31 |
| `cerebras-rag` | 3 | 沙漏 `hourglass` | 2026-11-01～11-04 |
| `llm-as-a-verifier` | 3 | 濃淡帶 `band` | 2026-11-06～11-08 |
| `universal-rag` | 2 | 分岔軌道 `junction` | 2026-11-10～11-11 |
| `prompt-repetition` | 3 | 複寫 `echo` | 2026-11-15～11-17 |
| `cer` | 3 | 籌碼 `chips` | 2026-11-19～11-22 |
| `ragu` | 4 | 低天花板 `ceiling` | 2026-11-30～12-01 |
| `bash-agent` | 3 | Dark Terminal × Bento | 2026-12-02～12-06 |
| `agent-cost` | 2 | Dark Ledger × Bento | 2026-12-11～12-12 |
| `always-on` | 4 | Dark Nightshift × Bento | 2026-12-13～12-24 |
| `subagent-fold` | 3 | Dark Org-Chart Editorial × Bento | 2026-12-25～12-27 |

## 已發布、和現在的規則不同（不重渲，不用修）

- `jev-cascade` 第 1、2 則的系列地圖列 4 則（實際 3 則），模板 hash 也是舊的；Threads 是舊的逐張串文。
- `sag` 第 1、2 則的系列地圖寫舊的「找回率」（現在一律 Recall）；第 4 則封面「相較 GraphRAG…三筆帳」忠實者曾擋「範圍被放大」，人接受爭議、維持原樣。
- `claude-code` 第 2 則第 13 張的 MCP 列和卡有張力（忠實者判定不矛盾），人決定照原樣發。

## 待人決定

- RAG 穿插（E2）：第 1 則 `decisionrag-tree-navigation-decision-model` 人已接受、排 2026-12-31；第 2 則 `corpusmap-entity-map-method` 做完、待人 review，已排 2027-01-03；第 3 則 `graph-vs-vector-clustering-modularity` 做完、待人 review，已排 2027-01-06；第 4 則 `multi-document-vs-multi-hop` 做完、待人 review，已排 2027-01-09。4 則都已插入。
- `config/params.yaml` 的 `structure_text_max_chars` 與 `ai_tone_blacklist` 仍是初稿。
- Threads token 是否補 `threads_delete` 權限（沒有則刪除只能由人在 app 手動做）。
- 非 `junction` 系列的主標 `\n` 要不要也改成照換行（`spec-json.md`「頂層」）。

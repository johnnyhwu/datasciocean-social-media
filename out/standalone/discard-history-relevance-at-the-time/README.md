# 要不要丟掉歷史，關鍵問題不是模型夠不夠強，而是相關性能不能在資訊出現的當下就被正確判斷；拿掉「回頭核對原始資料」這條路，就等於把賭注全押在當下的判斷上

| 項目 | 內容 |
|---|---|
| 系列 | （獨立貼文） |
| 觀念 | `discard-history-relevance-at-the-time`（卡：`concept-wiki/wiki/concepts/discard-history-relevance-at-the-time.md`）；引用 `context-chunk-keep-offload-compress-delete`；引用 `intermediate-results-out-of-context`；引用 `skillstate-state-replaces-history`；引用 `subagent-boundary-lossy-handoff`；引用 `relevance-vs-redundancy-compression`；引用 `context-edit-cost-by-position` |
| hook 樣態 | 讀者心中的疑問 |
| IG 輪播 | 未做（9 張） |
| Threads 串文 | 未做（2 則） |

## 要看／要發的檔案

| 要做什麼 | 打開哪個檔案 |
|---|---|
| 看 IG 每一頁的圖與文字、複製 caption | [`ig/post.md`](ig/post.md)（圖在 `ig/01.png` …） |
| 看 Threads（正文與附圖、最後一則回覆；舊格式是逐張串文） | [`threads/post.md`](threads/post.md) |
| 一眼看全部縮圖 | 下方縮圖，或 [`_build/contact-sheet.png`](_build/contact-sheet.png) |

![縮圖總覽](_build/contact-sheet.png)

## 檢查結果（程式產生）

- 程式 B：9/9 張通過（模板版本 `d3bc67f7a4a21812`）
- 程式 A、批次檢查、忠實者與讀者審查的結果不存在發布包裡（審查產出放暫存，不進 repo）；最後確認時由 Claude 在報告中說明

## 發布前

- [ ] 人最後確認圖、文字、caption
- [ ] IG（API）：`ig_publish.py prepare` → push `ig/jpg/` → `preflight` → `publish`（dry-run）→ 人說「發」後 `--confirm`（見 references/publish-flow.md）
- [ ] Threads（API）：`threads_publish.py publish`（dry-run）→ 人說「發」後 `--confirm`（見 references/publish-flow.md）

## 發布後

- 網址與時間由 `--confirm` 自動寫回 `state/`，不用另外記錄
- [ ] 系列其他則發布後，Threads 回補由 Claude 做：`threads_publish.py backfill`（見 `state/backfill.md`）；IG 回補、限時動態、精選集、置頂都不做

## `_build/`（機器用，不用看）

`spec.json`（內容規格，唯一的真相來源）、`checks-b.json`、`alt-text.json`、`html/`、`post-with-refs.md`、`post-reader.md`、`contact-sheet.png`。
改內容請改 `spec.json` 後重跑 `check_a.py` → `render.py` → `build_package.py`。

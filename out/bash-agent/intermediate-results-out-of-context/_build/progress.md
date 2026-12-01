# 進度：intermediate-results-out-of-context（系列 bash-agent）

## 現況（覆寫）
- 做到：審查全過（忠實者 r3、讀者 r3、重製圖 r2 通過（編輯 r1 已處理）），`spec_diff.py --mark` 已記；batch_check PASS（WARN 存量）；系列讀者測試見 out/bash-agent/_series-reader-test.json。
- 等人決定：人 review 成品後才 `state.py ready … --hook-accepted`，系列加 `members_locked`。
- 成長實驗：A1、A3、A4、A6（Threads 結尾提問），見 growth/experiments.md。

## 歷史
- 2026-12-01 系列規劃與合併理由見 series/bash-agent/series.md；版型在 series/bash-agent/render_slides.py（共用核心 bento.py，圖上所有字讀 spec rows、file:// 字型、內建程式 B）。
- 2026-12-01 審查修改：r1：PTC − Tool-only 的 +3.5 是持平例外（重製圖＋忠實者）；「主要不是呼叫次數」；97.6k 補 TheAgentCompany 與比較對象；Threads 開場改成卡上的機制；帶走句不再說 Bash 實測省 token。r2：補「PTC 受限 Python 環境是作者自己實作」；選介面標為論文作者建議；封面補 PTC 定義。
- 未採用：讀者「第 5 張表上看不到 2.0」：2.0 在補充，表維持 token 拆解；讀者「TheAgentCompany／APEX-Agents 沒介紹」：本則版面放不下，系列第 1 則已介紹。

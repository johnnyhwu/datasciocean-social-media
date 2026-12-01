# 進度：bash-vs-typed-tools-results（系列 bash-agent）

## 現況（覆寫）
- 做到：審查全過（忠實者 r3、讀者 r2、重製圖 r3 通過（編輯 r1 已處理）），`spec_diff.py --mark` 已記；batch_check PASS（WARN 存量）；系列讀者測試見 out/bash-agent/_series-reader-test.json。
- 等人決定：人 review 成品後才 `state.py ready … --hook-accepted`，系列加 `members_locked`。
- 成長實驗：A1、A3、A4、A6（Threads 結尾提問），見 growth/experiments.md。

## 歷史
- 2026-12-01 系列規劃與合併理由見 series/bash-agent/series.md；版型在 series/bash-agent/render_slides.py（共用核心 bento.py，圖上所有字讀 spec rows、file:// 字型、內建程式 B）。
- 2026-12-01 審查修改：r1：封面主標比卡說得滿→改；16.2%/0.3% 補 TheAgentCompany 與「完全相同的」；Opus-4.8 標到 token／成本列；pp 定義放圖註。r2：補「公司法務幾乎不受介面影響」；Threads 把 c10 部落格推論改成「我的解讀」；帶走三補完整合規條件。拿掉 c3（prompt 相同）避免 c3#1 限定。
- 未採用：讀者「+24.6 與表上相減 24.5 對不上」：圖註已寫是配對平均差，卡上沒有更多解釋，不再加；編輯「第 2 張太滿」：保留兩個考場對照。

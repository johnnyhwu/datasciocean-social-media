# 進度：taste-bench-frontier-results（系列 tasteful-agent）

## 現況（覆寫）
- 做到：審查全過（忠實者 r3、讀者 r2、重製圖 r2 通過（編輯 r1 已處理）），`spec_diff.py --mark` 已記；batch_check PASS（WARN 存量）；系列讀者測試見 out/tasteful-agent/_series-reader-test.json。
- 等人決定：人 review 成品後才 `state.py ready … --hook-accepted`，系列加 `members_locked`。
- 成長實驗：A1、A3、A4、A6（Threads 結尾提問），見 growth/experiments.md。

## 歷史
- 2026-12-01 系列規劃與合併理由見 series/tasteful-agent/series.md；版型在 series/tasteful-agent/render_slides.py（共用核心 bento.py，圖上所有字讀 spec rows、file:// 字型、內建程式 B）。
- 2026-12-01 審查修改：r1：1,004 次改成 459／112／93（數字錯）；「最難的是繞路」限定在工程題；172 次補「有明確 A/B 判斷」；前綴定義；generator 改「出題模型」；書目標非卡上資訊。r2：例子不標「平行」；時間跨度標註者看過答案；第 6 張所以呢改用卡上原意。
- 未採用：編輯「caption 第一句缺搜尋詞」「第 4 張所以呢是計分說明」：保留（計分說明是讀懂 59.7% 的必要限定）。

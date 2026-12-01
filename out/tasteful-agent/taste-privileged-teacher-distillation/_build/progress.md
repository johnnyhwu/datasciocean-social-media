# 進度：taste-privileged-teacher-distillation（系列 tasteful-agent）

## 現況（覆寫）
- 做到：審查全過（忠實者 r3、讀者 r3、重製圖 r2 通過（編輯 r1 已處理）），`spec_diff.py --mark` 已記；batch_check PASS（WARN 存量）；系列讀者測試見 out/tasteful-agent/_series-reader-test.json。
- 等人決定：人 review 成品後才 `state.py ready … --hook-accepted`，系列加 `members_locked`。
- 成長實驗：A1、A3、A4、A6（Threads 結尾提問），見 growth/experiments.md。

## 歷史
- 2026-12-01 系列規劃與合併理由見 series/tasteful-agent/series.md；版型在 series/tasteful-agent/render_slides.py（共用核心 bento.py，圖上所有字讀 spec rows、file:// 字型、內建程式 B）。
- 2026-12-01 審查修改：r1：第 4 張圖例的 Qwen3.6-27B 補引用 c3；補 c7 on-policy 限定、forward-kl blog 判斷限定；第 8、9 張主標改「看這些數字」「還沒證明能部署」。r2：封面不再定義岔路口（多次嘗試的對照只適用 parallel）；on-policy 方法名補回。r3 後：版型漏畫第 3 張圖註（bento 新增檢查抓到）已補。
- 未採用：讀者「第 7 張甲乙丁沒有丙、K 不同」：例子照卡上自編例子，不改；編輯「工程彩蛋移到最後」：保留在冷靜濾鏡前，避免結尾落在技術細節。

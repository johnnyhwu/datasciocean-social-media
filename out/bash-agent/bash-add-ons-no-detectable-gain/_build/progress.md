# 進度：bash-add-ons-no-detectable-gain（系列 bash-agent）

## 現況（覆寫）
- 做到：審查全過（忠實者 r5、讀者 r4、重製圖 r3；系列讀者重測封面 3 分），`spec_diff.py --mark` 已記；batch_check PASS（WARN 存量）。
- 等人決定：人 review 成品後才 `state.py ready … --hook-accepted`，系列加 `members_locked`。
- 成長實驗：A1、A3、A4、A6（Threads 結尾提問），見 growth/experiments.md。

## 歷史
- 2026-12-06 發布（IG Dgllr6jEwFB／Threads Dgll80TE5_J）。發布前 series_links 補兩個網址後 Threads 最後一則 538 字超過 500：只刪不加（刪論文行與「帶走一句：」），程式 A 通過，免重審。
- 2026-12-01 系列規劃與合併理由見 series/bash-agent/series.md；版型在 series/bash-agent/render_slides.py（共用核心 bento.py，圖上所有字讀 spec rows、file:// 字型、內建程式 B）。
- 2026-12-01 審查修改：r1：「沒幫上忙」→「分數沒看到好處」；「就不是權限邊界」→「不能單獨當」；卡三補 benchmark 與比較對象；pp 改百分點並定義信賴區間。r2：+24.6 標明是 Bash 對 Tool-only、作者自製工具；圖上拿掉卡上沒有的 95%；Bash+Synthesis 改成「加自造腳本那一格」。
- 未採用：讀者「348＝174×2 沒鋪墊」「八格沒說哪八格」：小問題、保留；編輯「標題句型太像模板」：部分保留（系列一致）。
- 2026-12-01 系列讀者測試：封面 2 分（信賴區間圖看不懂）、基準線段落與第 1 則冷靜濾鏡重複 → 封面改成兩個大數字（−0.6／−0.2）＋token 對照，刪掉基準線頁（9→8 張），三問檢查法保留；token 標籤改「Bash＋typed tools」。重測封面 3 分。
- 未採用：系列讀者建議把主軸改成「有 exec 時權限邊界會被繞過」（要重做整則規劃，交人決定）；讀者「三問檢查法缺鋪墊」「自造工具／自造腳本用語不一」。

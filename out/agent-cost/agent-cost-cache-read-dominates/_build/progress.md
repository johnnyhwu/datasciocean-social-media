# 進度：agent-cost-cache-read-dominates（系列 agent-cost 第 1 則「AI 寫 code 的帳單，大頭不是寫 code」）

## 現況（覆寫）
- 2026-12-07：審查全過（忠實者 r1→r3、讀者 r2、編輯 r1 已處理），spec_diff --mark 完成，batch_check PASS（WARN 存量 6＜7），系列讀者測試存 out/agent-cost/_series-reader-test.json（封面 4／5）。
- 等人決定：review 成品後 state.py ready --hook-accepted、系列加 members_locked；發布。
- 下一步：人 review。

## 歷史
- 2026-12-07 第 2～3 輪：第 6 張濾鏡三改回卡上原文用詞（「工具回饋的時間與 error log 的體積」「成本動態…呈現」）。
- 2026-12-06 第 1 輪後修改：Threads 正文補「拿其中一條軌跡」（忠實者 blocker）；第 2 張主標改為 153.85 倍、與格子圖一致；150k／15k 補「約剩一成」；統一 context 用語；白話化軌跡、階段、四類 token；caption 首句加中文搜尋詞。
- 2026-12-06 規劃：3 張卡 → 2 則（理由見 series/agent-cost/series.md）。本則單卡，7 張：封面對照 → 量級（3500 倍、153.85 比 1 格子圖）→ 為什麼（1 元／80 元假設例子）→ 逐回合尖峰示意 → Context 垃圾回收（150k → 15k 示意）→ 冷靜濾鏡 → 帶走。
- growth 實驗：A2（Threads 首句「大頭不是它寫的 code，而是每一輪重讀的歷史」）、A6（Threads 結尾問會不會清 context）；A3、A4 照預設（帶走張追蹤 CTA、7 張）。
- 不用的主張：c8（五階段回合占比，留給篇幅）、c8b（pending）。卡上參考圖（c5 fig1）看過，不重製：量級用大數字卡比原圖的對數座標好懂。

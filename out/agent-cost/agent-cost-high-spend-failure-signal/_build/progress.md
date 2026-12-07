# 進度：agent-cost-high-spend-failure-signal ＋ agent-cost-upfront-quote-unreliable（系列 agent-cost 第 2 則「同一題重跑，AI 帳單可以差 30 倍」）

## 現況（覆寫）
- 2026-12-07：審查全過（忠實者 r1→r3、讀者 r2、編輯 r1 已處理），spec_diff --mark 完成，batch_check PASS（WARN 存量 6＜7），系列讀者測試存 out/agent-cost/_series-reader-test.json（封面 4／5）。
- 等人決定：review 成品後 state.py ready --hook-accepted、系列加 members_locked；發布。
- 下一步：人 review。

## 歷史
- 2026-12-07 第 2～3 輪：第 3 張圖註補混合效應迴歸限定；第 6 張皮爾森改為「只看趨勢、不看絕對值」。沒採用：系列讀者建議合併兩張估價頁、縮短濾鏡（不擋，留給人 review 時決定）。
- 2026-12-06 第 1 輪後修改：第 3 張改畫成功率走勢示意線（原本遞增柱與主標方向相反）；Kendall τb 與皮爾森相關補白話定義（讀者 blocks_core）；止損→停損；封面副標縮短；英文組名附中文；caption 首句加中文搜尋詞。
- 2026-12-06 規劃：雙卡（主卡 high-spend、併入 upfront-quote），10 張：封面 30 倍橫條 → 前情提要 → 四組成功率 → 鬼打牆 → 人類難度標籤 τb 0.32 → 模型自我估價（理想路徑 vs 實際）→ 估價成本 5%～229% → 熔斷器＋兩階段分級 → 冷靜濾鏡 → 帶走。
- growth 實驗：A2（Threads 首句「同一題、同一個模型，重跑 4 次…差到 30 倍」）、A6（結尾問有沒有設預算上限）；A3 照預設。張數 10（A4 目標 7～9，兩張卡內容撐得起，記錄超出 1 張）。
- 不用的主張：high-spend c7、c9、c9b、c11（pending）；c8（150 萬 token，篇幅）；c12（自覺，改由 upfront c12 撐）；upfront c7（各模型細部）、c8、c14（30 倍已由 high-spend c3 講）、c17（剩餘預算比例，篇幅）。
- 卡上參考圖（fig3、fig5、fig11）看過，不重製：第 3 張只畫花費順序與卡上文字，不畫原圖的係數與誤差線。

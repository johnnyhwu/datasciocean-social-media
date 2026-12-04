# 進度：discard-history-relevance-at-the-time（跨卡綜述獨立貼文「Context 一爆，你的 Agent 先丟掉什麼？」）

## 現況（覆寫）
- 2026-12-04：審查全過（第 2 輪：忠實者 0 blocker、讀者 0 退回、重製圖 0 blocker），已 spec_diff --mark；batch_check PASS。
- 等人決定：review 成品；通過後 `state.py ready --hook-accepted`（未執行）。發布與 commit 不在授權內。
- 下一步：人 review。

## 歷史
- 2026-12-04 規劃：主卡 discard（not_tried），cite_concepts 借 6 張卡（其中 4 張已隨 clm、bash-agent、subagent-fold 系列 ready）。為此新增 spec 欄位 `cite_concepts`（cardlib.spec_claims、build_package README、tests/test_multicard.py、spec-json.md）。
- growth 實驗：A5（第 2 張放可收藏的五格決策表）、A2（Threads 首句「不是全部壓成摘要，而是每一塊各自決定」系統取捨句）；A3/A4/A6 照預設做法（帶走張追蹤 CTA、9 張、Threads 結尾提問）。
- 不用的卡上主張：context-chunk c4（判斷順序，pending）；context-edit c1（「幾乎」的 86% 限定條件太細，改用 c3/c4/c7/c13 撐同一個結論）；subagent c13「快 2 倍」（單一案例）。
- 參考圖：只重製 context-language-models/figure14.png（第 7 張，fig_refs），只畫主張 c7 的三個總量，不畫原圖的 MLP／attention 分段與「87% avoided」。
- 第 1 輪：忠實者 1 blocker（第 8 張 0.90/0.74、0.94 對 0.88 缺「準確率」與比較對象）→ 濾鏡二改寫只留 0.94 對 0.88 並寫明；讀者通過；編輯 32 條，採納：harness/grep 白話、第 3 張圖例與「留在模型外」對上存檔、第 4 張主標改「步數加倍，成本只加倍」＋所以呢列、第 5 張定義上移與去升華句、第 6 張右卡銜接、第 7 張銜接句與 SCR／FLOPs 白話、第 8 張刪補充、帶走二補「會跑很久的 agent」、Threads 去 SKILL.state 無說明與括號、caption 首句換搜尋詞。未採納：封面加數字（封面已夠清楚，數字留內文）、主標句型全換（只改第 7 張）。
- 第 2 輪：全篇忠實者、讀者第 3～8 張、重製圖，全部通過。

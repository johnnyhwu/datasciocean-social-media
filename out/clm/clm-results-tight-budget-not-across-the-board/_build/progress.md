# 進度：clm 第 3 則（clm-results-tight-budget-not-across-the-board ＋ clm-text-steering-and-skill-evolution）

## 現況（每次覆寫）
- 2026-12-30：已發布到 IG（10:35）與 Threads（10:37，台北時間）；E1 有標籤組，回讀「Context Engineering」`kept`。clm 第 1、2 則已回補這則的連結。
- 2026-12-04：人 review 接受，state ready（--hook-accepted），系列 members_locked。
- 做到：全部審查通過（忠實者 r3、讀者 r2、編輯 r1 已處理），spec_diff --mark 完成；batch_check PASS（3 則）。
- 等人決定：無。
- 下一步：E3 第 4 組連結卡，12-31 10:37 之後、2027-01-01 10:37 之前發；spec 還沒有 `threads.link_post`，要先寫、先審，人說「發」才 `--confirm`。

## 歷史
- 2026-12-03：r1 修正：封面刪 Software World 列、BCP 寫全名、副標點出 CLM；第 3 張定義 harness、所以呢改為真正結論；第 4 張接回封面「高 5%」；第 5 張加橋接；第 6 張主標改「挑 skill 用的 dev」；第 7 張補「當 proposer」範圍修正；第 8 張改問句主標、補三條件是 blog 組合；Threads 與 caption 改寫。r2 修正：第 5 張刪「論文想證明」、第 7 張「沒有任何一個模型從頭走到尾」、第 8 張刪行動建議。
- 不採用：編輯「第 3～8 張結論框刪一半」（結論框是讀者 D2 要求的每頁所以呢）；讀者「32K 的 2.3 點與 2 點門檻矛盾」（卡上把 32K 列為直接、最強證據，且優勢含算力省 59%，第 8 張已寫「較準又省」）。
- 2026-12-03：忠實者 r3 引用帶 claim id 前綴，verify 判 minor；人工去前綴比對 39 段全部逐字出自卡。
- 2026-12-03：hook 選 R4（數字落差），候選見 hook-candidates.md。
- 2026-12-03：新增版型（series/clm/render_slides.py，第 3 則）：封面「論文摘要說 → 換算之後」翻譯表、成對橫條（BCP／TBLite、32K／128K、dev／test）、指令引導三卡（門檻 chip＋無指令／有指令比例橫條）、條件與證據強度表。
- 不重製卡上的圖：figure5／6／7／8 的數字都取自主張文字，用成對橫條重排；figure8 的 Pareto 散點沒放（卡上沒有逐點數字）。濾鏡三的模型名用不換行空白，避免「Opus／5」被拆行（程式 B）。

# 進度：clm 第 1 則（clm-context-as-editable-file ＋ context-chunk-keep-offload-compress-delete）

## 現況（每次覆寫）
- 2026-12-28：已發布到 IG（10:05）與 Threads（10:06，台北時間），`topic_tag` 回讀 `kept`。下一步：12-29 10:06 之後、12-30 10:06 之前跑 E3 連結卡 `threads_publish.py link-post` dry-run，人說「發」才 `--confirm`。
- 2026-12-28：E3 第 2 組連結卡的文字已寫進 `threads.link_post`（角度：模型估不準自己用了多少 context，用量要由環境回報），程式 A PASS、忠實者 r1 blocker 0（`reviews/faithful-linkpost-r1.json`），還沒發。
- 2026-12-27：E1「有」組，已加 `threads.topic_tag`＝Context Engineering，程式 A PASS、已重組發布包。
- 2026-12-04：人 review 接受，state ready（--hook-accepted），系列 members_locked；下一步發布。
- 做到：spec 8 張寫完；程式 A PASS、程式 B 8/8、contact sheet、build_package 完成；自檢已改 4 處。
- 審查：全過（忠實者第 4 輪＝人同意的第 7 張重審通過；讀者第 2 輪通過；編輯第 1 輪已處理）。spec_diff --mark 已記通過版本；batch_check PASS。
- growth 實驗：A1、A2（Threads 開場系統取捨句）、A3、A4（8 張）、A6（Threads 結尾提問）。
- 等人決定：人 review 成品；接受後才 state.py ready --hook-accepted。
- 下一步：做第 2、3 則（系列做完才 members_locked、才發第 1 則）。

## 歷史
- 2026-12-02：系列規劃（series/clm/series.md 規劃備忘）、視覺哲學、render_slides.py（Dark Editor Bento）。hook 選 H4（候選見 hook-candidates.md）。
- 2026-12-02：程式 A 新規則：數字只出現在 `source: figure_caption` 限定條件（範圍）時，不要求 comparison_target（第 6 張「GPT-5.4、32K」）；tests/test_figures.py 補正案與壞案。
- 2026-12-02 自檢：第 5 張補充改成卡 c1 原意（「要決定對哪一塊做什麼」）；第 6 張 refs 補 c14（主標來自它）；第 7 張濾鏡一改成「harness 給的用量讀數」；帶走一改成「摘要有損，存檔無損」（原本「連要保留的原文也會被改寫」是把例子講成通則）；第 7 張主標改「小考接近滿分？」（caption 摘要原本沒主詞）。
- 不用卡上的圖：figure2／3／table3 的內容都用主張文字重新排成卡片，沒有重製原圖（無 fig_refs，不派重製圖審查者）。
- 2026-12-02 第 1 輪後修改：
  - 忠實者：第 4 張補充改卡上說法「自己發明新做法」；第 5 張（原第 6 張）失手原因改「論文歸納」；第 7 張濾鏡一拿掉「理由是模型估不準」（一併消掉 50 個輸入的 gap）。
  - 讀者／編輯：小考頁重做（任務縮小＋綠色結果條＋三張失手原因卡，原因一二對到任務，卡上只寫到 Needle、Sudoku）；決策表與小考頁對調（決策表依據的三個失敗原因先出現）；第 2 張刪 2,048 但書（留在第 7 張與 Threads）、去 ACM 縮寫、卸載→存檔、主標改「context 怎麼改一直是人說了算」；第 3 張主標去「CLM 的做法：」（caption 前綴重複）、LM→一般語言模型、任意函數白話；第 4 張 notes 補「user、assistant 之外」；第 7 張去先褒後轉句、持久化通道／面積白話、skill 補說明；帶走二三改成可執行動作（不再和決策表結論逐字相同）；Threads 刪封面重述與五格表念稿、冷靜看拆短行；caption 第一句加 agent、導流改網址（照 bash-agent）。
  - 不採用：第 6 張無分數改橫條圖（卡上沒有各方法分數）；01/02/03 編號改圖示（數字對應「三個前提」「3 題」的數量，不暗示順序）；第 7 張「評價」條刪除（c18 的評價，視覺上是灰色註腳，不是第四個前提）；Threads「（尚未發布）」拿掉（series_links.py 發布時會補成網址，dry-run 會擋沒補的）；多 agent 卡移走（c10 是系統架構，符合 A1）；每張底部結論條減量（是「所以呢」要求的產物）；「Codex 風格摘要」保留（後半句已說明做法）。
- 2026-12-02 第 2 輪後：第 5 張主標加主詞「現有方法」；第 6 張結論改用 c5 原意（拿表檢查 harness 缺哪一格），原「只能一律壓掉」把自編例子講成通則；帶走三補「比一次性的注入」；第 7 張 skill 補「給模型看的」。
- 2026-12-02 第 3 輪：忠實者第 5、6、8 張通過，第 7 張「範圍被放大」。提案：主標改「讀 CLM 的結果前，先看三個前提」；補充改「看 CLM 的結果之前，先知道這三件事」；濾鏡一改成「論文實驗裡，離預算上限剩 2,048 tokens 時 harness 會提醒…；對手有沒有同樣待遇，論文沒說明。ContextBench 上，CLM 也帶著一份給模型看的 skill 說明，上面有 harness 給的 token 用量。」（先講實驗的提醒與對手，再另起一句講小考的 skill，不再互相連結）
- 2026-12-02 第 4 輪（人同意加審）：第 7 張照提案改，忠實者 19 個原子主張全部完全支持，通過。

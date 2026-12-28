# 進度：corpusmap-entity-map-method

**現況（2026-12-27）**：成品完成，程式 A／B、忠實者、讀者、重製圖審查全過（blocker 0），2026-12-28 人 review 接受，已 `state.py ready --hook-accepted`（兩格式）。
排程 2027-01-03（E2 的 RAG 第 2 則，`--pending-review`）。
**下一步**：01-03 照 `publish-flow.md` 準備 JPEG、dry-run、等人說「發」。不加 topic_tag、不發連結卡（E2 規則）。

## 審查紀錄
- r1：忠實者 blocker 2（第 3 張例子的來源對不上、第 8 張「關鍵字搜得到就先別畫」卡上沒有且與實測方向相反）；重製圖 blocker 2（第 5、6 張的分數只在卡的 `comparison_target`，審查材料沒印出來）；讀者通過，指出「綜合品質分」沒定義；編輯 43 條。
- r2（全篇）：讀者、重製圖通過；忠實者 blocker 3（Threads「只先畫地圖」漏了預設候選清單、第 6 張 1.6% 與 caption 缺比較對象）。重製圖審查者的說明附上 `comparison_target` 逐字內容。
- r3（第 2、5～8 張、Threads、caption）：三者全過。

## 沒採用的建議
- 「成本上限」為何是上限：卡上沒寫估法，不補。
- 「領先是穩定而非碾壓」、輸入 token 減幅是幾何平均：不影響主張，篇幅有限，不寫。
- 圖註的顯著性檢定用語照卡上原句，不再改寫，避免說得比卡強。

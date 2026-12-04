# 重製圖審查材料：discard-history-relevance-at-the-time

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 7 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/post-context-management/out/standalone/discard-history-relevance-at-the-time/ig/07.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：改的位置
  - 主標：要刪要改，盡量改在後面
  - 補充：決定要刪要改之後，位置也影響成本：伺服器只能沿用開頭完全相同的那段快取，從第一個改動的 token 開始，後面全部要重算。
  - 表列：圖標題｜論文附錄的示範例子（Qwen3.6-27B）：單輪計算量
  - 表列：橫條一｜只追加：沿用 18,000 tokens 的快取｜1.41
  - 表列：橫條二｜改中間：沿用 10,000 tokens｜5.74
  - 表列：橫條三｜改開頭：沿用 0，等於沒有快取｜10.81
  - 表列：單位｜單位：10^14 FLOPs（計算量）
  - 表列：倍數｜改開頭是只追加的 7.7 倍
  - 表列：規則｜context 依變動頻率排：穩定的放前面，常變動的放最後。
  - 表列：但書｜這是標準服務的情況；論文另在服務端提出一種做法（SCR），改中間後仍能重用留下來的快取。
  - 圖註：長度為說明而選、非實測；數字是理論計算量，不是延遲或帳單

### 原圖 context-language-models/figure14.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/post-context-management/concept-wiki/wiki/figures/context-language-models/figure14.png
- blog 圖說原文（不是主張）：圖 5 — 在假設的長度（輸入 20,000、生成 500 tokens）下，三種可重用前綴長度對應的單輪計算量。（來源：原始論文 Figure 14。）
- 附這張圖的主張：context-edit-cost-by-position:c7

### 這張引用的主張（圖要以它們為準）
- **context-edit-cost-by-position:c3**（背景說明）：要看懂成本，先認識伺服器怎麼處理一份 prompt：prefill 是模型一次讀完輸入的 prompt，算出每個 token 的中間狀態（KV cache，鍵值快取）；decode 是模型一個一個生成新 token。prefix cache 重用是伺服器記住上一輪算過的 KV cache，新 prompt 若開頭一段完全相同，這段就直接沿用；從第一個不同的 token 開始，後面全部都要重算（re-prefill）
- **context-edit-cost-by-position:c4**（背景說明）：blog 解釋這背後的原理（一般知識）：每個 token 的 KV 快取取決於它前面所有 token，所以伺服器只能沿用「開頭完全相同」的那一段，第一個不同的 token 之後全部重算
  - 限定條件 context-edit-cost-by-position:c4#1：這是標準服務（prefix cache 重用）下的情況；論文另在服務端提出 SCR（Suffix Cache Reuse），改動中間內容之後仍然重用所有留下來的 token 的快取，減少重新 prefill
- **context-edit-cost-by-position:c7**（數學推導）：論文附錄 C 用 Qwen3.6-27B 做的數字例子：只追加時可沿用 18,000 tokens 的前綴，該輪計算量 1.41×10^14 FLOPs；改中間時可沿用 10,000 tokens，5.74×10^14 FLOPs；改開頭（等於沒有快取）可沿用 0，10.81×10^14 FLOPs，是只追加的 7.7 倍
  - 限定條件 context-edit-cost-by-position:c7#1：論文註明這些長度是為說明而選，不是實測
  - 限定條件 context-edit-cost-by-position:c7#2：這些是論文公式算出來的理論計算量，不是實測延遲或帳單
- **context-edit-cost-by-position:c10**（部落格推論）：blog 由上面的算式推出可遷移的設計規則：context 由前到後，依變動頻率排列，穩定的放前面（system prompt、長期有效的筆記），較少變動的居中（已定案的摘要），常變動的放最後（最近幾輪）。blog 認為這個規則對任何會改歷史的 harness 都成立，不限於 CLM
  - 限定條件 context-edit-cost-by-position:c10#1：這是標準服務（prefix cache 重用）下的情況；論文另在服務端提出 SCR（Suffix Cache Reuse），改動中間內容之後仍然重用所有留下來的 token 的快取，減少重新 prefill
  - 限定條件 context-edit-cost-by-position:c10#2：這裡的成本是理論 FLOPs，有前述的限制
- **context-edit-cost-by-position:c13**（部落格判斷）：blog 給自己做 agent 的建議：改 context 盡量改在後面
  - 限定條件 context-edit-cost-by-position:c13#1：這是標準服務（prefix cache 重用）下的情況；論文另在服務端提出 SCR（Suffix Cache Reuse），改動中間內容之後仍然重用所有留下來的 token 的快取，減少重新 prefill
  - 限定條件 context-edit-cost-by-position:c13#2：依據是論文附錄的例子（改開頭的成本是只追加的 7.7 倍），那個例子的長度是為說明而選，不是實測

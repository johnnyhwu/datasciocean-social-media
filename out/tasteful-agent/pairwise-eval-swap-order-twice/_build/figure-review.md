# 重製圖審查材料：pairwise-eval-swap-order-twice

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 4 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/pairwise-eval-swap-order-twice/ig/04.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：真實數據
  - 主標：GPT-5.6 Sol 有 54 題答案跟著順序翻
  - 補充：The Tasteful Agent 論文的 Taste-Bench 有 502 題，每題從兩個候選方向選一個。第一次的 A、B 順序每題固定、所有模型都一樣，第二次整個反過來。
  - 表列：格子標題｜GPT-5.6 Sol 在 Taste-Bench 的 502 題
  - 表列：列軸｜第一次
  - 表列：欄軸｜第二次
  - 表列：兩次都對｜292 題｜算對
  - 表列：只有第一次對｜25 題｜答案跟著順序翻
  - 表列：只有第二次對｜29 題｜答案跟著順序翻
  - 表列：兩次都錯｜156 題｜算錯
  - 表列：嚴格準確率｜292 / 502 = 58.2%
  - 表列：所以呢｜58.2% 高於亂猜的 25%，但只考一次的話，這 25 + 29 = 54 題（10.8%）會有一半被算成答對；嚴格計分把它們全部排除。
  - 表列：基準線對照｜亂猜基準線 25%

### 原圖 tasteful-agent/table4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/table4.png
- blog 圖說原文（不是主張）：表 3 — 14 個模型的完整結果。P 與 D 代表平行與繞路，Eng 與 Res 代表工程與研究；Unparsed 是 1,004 次作答中無法解析出答案的次數。（來源：原始論文 Table 4。）
- 附這張圖的主張：c7

### 這張引用的主張（圖要以它們為準）
- **c1**（部落格判斷）：LLM 做二選一時有 position bias；二選一的評測要每題考兩次，第二次把兩個選項的順序完全對調，兩次都答對才算對
- **c3**（設計參數）：The Tasteful Agent 論文的 Taste-Bench（502 題、每題從兩個候選方向中選一個的評測集）就用這個計分：第一次用每題固定的種子順序呈現 A、B（所有模型共用同一個順序），第二次完全反過來，兩次都答對這題才算對，無法解析出答案的回應算錯
- **c5**（數學推導）：兩次都對才算對的計分下，每次各 1/2 機率亂猜得 25%，永遠選同一個位置得 0%（兩次中必有一次錯）；所以這個指標的隨機基準線是 25%，不是 50%
- **c6**（部落格判斷）：答案會隨順序翻轉的題，不算作有品味
- **c7**（部落格考證）：用論文的數字看效果：GPT-5.6 Sol 兩次都對 292 題、只有第一次對 25 題、只有第二次對 29 題、兩次都錯 156 題，共 502 題，502 題直接合併的嚴格準確率是 292/502 = 58.2%；只對一次的 25 + 29 = 54 題（10.8%）答案會隨順序改變，單考一次這些題會有一半被算成答對，嚴格計分把它們全部排除
  - 限定條件 c7#1：58.2% 是 502 題直接合併的嚴格準確率；論文開頭的 59.7% 是 Average（工程 56.9%、研究 62.5% 取 1:1 平均），兩者不同

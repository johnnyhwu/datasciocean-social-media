# 重製圖審查材料：bash-vs-typed-tools-results

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 2 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/bash-agent/bash-vs-typed-tools-results/ig/02.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：context
  - 小標籤：受控實驗成績單
  - 主標：同模型、同任務，
只換 AI 的「雙手」
  - 補充：Microsoft 與 CMU 用 Opus-4.8 和 GPT-5.5，只改變 agent 能怎麼動手：typed tools 一次呼叫一個，shell 讓模型自己寫指令。
  - 表列：考場一｜TheAgentCompany｜軟體公司模擬 · 174 題｜+24.6 pp
  - 表列：考場一列一｜分數（Opus-4.8）｜44.9%｜69.4%
  - 表列：考場一列二｜每題 token（Opus-4.8）｜945k｜264k
  - 表列：考場一列三｜每題成本（Opus-4.8）｜1.20 美元｜0.37 美元
  - 表列：圖例｜Tool-only（60 個論文作者自製的工具）｜Bash
  - 表列：考場二｜APEX-Agents｜投行、顧問、法務 · 480 題｜+6.2 pp
  - 表列：考場二說明｜用 benchmark 原有的 20 個工具，Bash 一樣領先 4.8 到 7.4 個百分點；兩個考場每題總 token 少 19% 到 72%。
  - 表列：所以呢｜四組設定（2 模型 × 2 考場）全部同向：分數變高，token 和成本變低。各領域裡軟體工程差距最大，公司法務幾乎不受介面影響。
  - 圖註：pp＝百分點：同一題、同一模型的配對平均分數差

### 原圖 is-bash-all-you-need/table1.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/is-bash-all-you-need/table1.png
- blog 圖說原文（不是主張）：表 1 — 五種介面的完整結果。分數與通過率附 95% bootstrap 信賴區間，token 欄位為每題平均（單位千），輸入含快取讀取，總量為輸入加輸出（來源：原始論文 Table 1。）
- 附這張圖的主張：c7

### 這張引用的主張（圖要以它們為準）
- **c1**（部落格判斷）：只給 agent 一個 bash shell，比只給 typed tools，在兩個企業工作 benchmark 上分數反而更高，而且用更少 token；方向可信，幅度不能直接搬
  - 限定條件 c1#1：TheAgentCompany 的 60 個 typed tools 是論文作者自己設計的，所以 Bash 的優勢混著「這組工具做得好不好」
  - 限定條件 c1#2：Bash 的高分是在額外防護（封鎖評分腳本、加密同事資料）之下測出來的
  - 限定條件 c1#3：幅度（尤其 TheAgentCompany 的 +24.6 pp）不能直接搬到別的系統
  - 限定條件 c1#4：這篇沒有量測 typed tool 的輸出整理、權限控管、稽核，這些好處不在分數裡，不能視為被否定
  - 限定條件 c1#5：各領域上，每個領域都是 Bash ≥ Bash+Tool ≥ Tool-only，但軟體工程差距最大，公司法務幾乎不受介面影響
- **c2**（設計參數）：論文〈Is Bash All You Need? An Empirical Study of Tool Interfaces for Enterprise Digital Worker Agents〉（Microsoft、CMU）比的是企業 agent 的工具介面（tool interface），也就是 agent 用什麼方式對環境下動作：一端是 typed tool，預先定義好名稱與參數格式的函式，例如 gitlab_create_issue，模型一次呼叫一個；另一端是直接給一個 bash shell（命令列），讓模型自己寫指令。論文沒有提出新方法，價值在於把五種介面放進同一個受控設定裡比較
- **c5**（設計參數）：兩個 benchmark：TheAgentCompany 模擬軟體公司，174 題，benchmark 沒有現成的 typed tools，論文作者自己設計 60 個；APEX-Agents 模擬投資銀行、管理顧問、公司法務的專業分析，480 題，用 benchmark 原有的 20 個 typed tools
- **c6**（實驗結果）：Bash 對比只有 typed tools（Tool-only），分數在 TheAgentCompany 高 21.8 到 24.5 個百分點，在 APEX-Agents 高 4.8 到 7.4 個百分點，每題總 token 少 19% 到 72%；這些範圍是從論文的完整結果表逐格相減得到的
  - 限定條件 c6#1：TheAgentCompany 的 typed tools 是論文作者自己設計的，所以 Bash 的優勢混著「這組工具做得好不好」
  - 限定條件 c6#2：Bash 的高分是在額外防護（封鎖評分腳本、加密同事資料）之下測出來的
- **c7**（實驗結果）：Tool-only 換成 Bash 的四組結果（兩個 benchmark 乘兩個模型）全部同向：分數變高，token 和成本變低；例如 TheAgentCompany／Opus-4.8 的分數 44.9% → 69.4%、每題總 token 945k → 264k、每題成本 1.20 → 0.37 美元
  - 限定條件 c7#1：TheAgentCompany 的 typed tools 是論文作者自己設計的，所以 Bash 的優勢混著「這組工具做得好不好」
  - 限定條件 c7#2：Bash 的高分是在額外防護（封鎖評分腳本、加密同事資料）之下測出來的
  - 限定條件 c7#3：這裡的絕對分數不能和公開排行榜比：APEX-Agents 官方排行榜用最大推理強度與較新的伺服器快照，這裡用預設推理強度與舊快照
- **c8**（實驗結果）：以配對任務算的平均分數差（同一題、同一模型、兩種介面的分數相減，再對所有題取平均），Bash − Tool-only 在 TheAgentCompany 是 +24.6 pp（95% 信賴區間 [+20.6, +29.0]），在 APEX-Agents 是 +6.2 pp（[+3.6, +8.7]）；兩個區間都不含 0，代表在這批資料裡，Bash 較好的方向相當穩定
  - 限定條件 c8#1：TheAgentCompany 的 typed tools 是論文作者自己設計的，所以 Bash 的優勢混著「這組工具做得好不好」
  - 限定條件 c8#2：Bash 的高分是在額外防護（封鎖評分腳本、加密同事資料）之下測出來的
  - 限定條件 c8#3：TheAgentCompany 的 +24.6 pp 比逐格相減的範圍（最高 24.5）略高一點，兩邊的算法不同，論文沒有說明這個小出入的來源
  - 限定條件 c8#4：APEX-Agents 有 144 個配對是 Bash 反而輸，整體只是 Bash 贏的題數多於輸的題數

## 第 3 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/bash-agent/bash-vs-typed-tools-results/ig/03.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：關鍵機制
  - 主標：為什麼 Bash 會贏？
AI 拿它寫小程式
  - 補充：拿到 shell 之後，agent 不是一次跑一個指令，而是寫小程式，把多個動作串成一次呼叫。
  - 表列：左標題｜Tool-only：一次呼叫一個
  - 表列：左標籤｜完全相同的重複呼叫 16.2%（TheAgentCompany）
  - 表列：左流程｜讀檔 A｜讀檔 B｜讀檔 A，又一次
  - 表列：左數字｜呼叫內容 token 19.6k（TheAgentCompany）｜呼叫次數中位數 13.0（APEX-Agents）
  - 表列：右標題｜Bash：pipe 加迴圈，一次跑完
  - 表列：右標籤｜完全相同的只剩 0.3%
  - 表列：右大字｜94%+｜shell 呼叫是組合式
  - 表列：右數字｜呼叫內容 token 9.0k（TheAgentCompany）｜呼叫次數中位數 7.5（APEX-Agents）
  - 表列：所以呢｜論文作者的解釋：shell 能把重複動作合併成一次呼叫。呼叫內容 token 是名稱、參數與結果的中位數，不是計費用量，也不含上下文與快取效應。
  - 圖註：流程格子是示意，不是論文裡的實際呼叫

### 原圖 is-bash-all-you-need/table2.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/is-bash-all-you-need/table2.png
- blog 圖說原文（不是主張）：表 2 — 各介面的工具使用統計。「工具 token」是呼叫名稱、參數與結果的 token 中位數，不是計費用量，也不含上下文與快取效應（來源：原始論文 Table 2。）
- 附這張圖的主張：c12

### 這張引用的主張（圖要以它們為準）
- **c10**（部落格推論）：blog 歸納工具使用與 shell 用法兩組實驗，指向同一個方向：agent 拿到 shell 之後，不是一次跑一個指令，而是拿它寫小程式，把多個動作串成一次呼叫
- **c11**（實驗結果）：94% 以上的 shell 呼叫是組合式（含 pipe、迴圈、多行等）；TheAgentCompany 上，完全相同的重複呼叫在 Tool-only 占 16.2%，在 Bash 只有 0.3%
- **c12**（實驗結果）：TheAgentCompany 上，呼叫內容的 token 是 Bash 9.0k 對 Tool-only 19.6k；APEX-Agents 上，呼叫次數中位數 Bash 7.5 對 Tool-only 13.0
  - 限定條件 c12#1：論文作者對這組數字的解釋是 shell 能把重複動作合併成一次呼叫
  - 限定條件 c12#2：這裡的呼叫內容 token 是呼叫名稱、參數與結果的 token 中位數，不是計費用量，也不含上下文與快取效應（來源：圖說）

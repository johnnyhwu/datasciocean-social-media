# 重製圖審查材料：intermediate-results-out-of-context

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 6 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/bash-agent/intermediate-results-out-of-context/ig/06.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：PTC 對 Bash
  - 主標：都能批次，
差在能碰到什麼
  - 補充：PTC 是模型寫一小段 Python，程式裡只能呼叫預先定義的 typed tools；Bash 能碰到檔案系統、任意指令、網路。
  - 表列：左標題｜PTC
  - 表列：左碰得到｜只有固定工具目錄裡的函式
  - 表列：左安全｜安全控管靠固定的工具目錄
  - 表列：右標題｜Bash
  - 表列：右碰得到｜shell 能碰到的一切
  - 表列：右安全｜安全控管靠隔離環境、檔案系統限制、執行上限
  - 表列：分數一｜Bash − PTC｜分數差 +21.2 個百分點（TheAgentCompany）、+7.7 個百分點（APEX-Agents），區間都不含 0
  - 表列：分數二｜PTC − Tool-only｜TheAgentCompany +3.5 個百分點 [+0.8, +6.2]，是持平的例外；APEX-Agents −1.5 個百分點 [−3.9, +0.9]
  - 表列：所以呢｜PTC 輸給 Bash，可能有一部分只是目錄覆蓋不夠：TheAgentCompany 的目錄是自製的，論文沒拆開。PTC 的受限 Python 環境是作者自己實作，也額外加了專屬的 prompt 指示。
  - 圖註：跟 Bash 比，PTC 只在 TheAgentCompany／GPT-5.5 這一格比較省 token

### 原圖 is-bash-all-you-need/table9.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/is-bash-all-you-need/table9.png
- blog 圖說原文（不是主張）：表 9 — 各介面兩兩比較的配對分數差，正數代表前者較好，括號內為 95% bootstrap 信賴區間（來源：原始論文 Table 9。）
- 附這張圖的主張：ptc-batching-vs-reach:c7, ptc-batching-vs-reach:c8

### 這張引用的主張（圖要以它們為準）
- **ptc-batching-vs-reach:c1**（部落格判斷）：Bash 與 PTC 都能把多個動作合成一次模型呼叫，它們的真正差別是能碰到什麼環境；PTC 是折衷：比只給 typed tools 省 token，分數大致持平，整體輸給 Bash，其中有一部分可能只是目錄覆蓋不夠
  - 限定條件 ptc-batching-vs-reach:c1#1：「分數持平」有例外：PTC − Tool-only 的配對分數差在 TheAgentCompany 是 +3.5 pp [+0.8, +6.2]
  - 限定條件 ptc-batching-vs-reach:c1#2：論文沒有把「做法」與「目錄覆蓋」拆開
  - 限定條件 ptc-batching-vs-reach:c1#3：「目錄覆蓋不夠」這個混淆主要在目錄自製的 TheAgentCompany
  - 限定條件 ptc-batching-vs-reach:c1#4：跟 Bash 比，PTC 只在 TheAgentCompany／GPT-5.5 這一格比 Bash 省 token
- **ptc-batching-vs-reach:c3**（設計參數）：PTC（Programmatic Tool Calling，程式化工具呼叫）是模型寫一小段 Python，程式裡只能呼叫預先定義的 typed tools；它介於兩者之間：保留固定工具目錄，又能 loop、串接、平行批次處理，但沒有 shell，也沒有其他能碰到環境的管道
  - 限定條件 ptc-batching-vs-reach:c3#1：PTC 額外加了介面專屬的 prompt 指示
- **ptc-batching-vs-reach:c7**（實驗結果）：配對分數差（同一題、同一模型、兩種介面的分數相減再平均，pp 是百分點）：PTC − Tool-only 在 TheAgentCompany 是 +3.5 pp [+0.8, +6.2]，APEX-Agents 是 −1.5 pp [−3.9, +0.9]
  - 限定條件 ptc-batching-vs-reach:c7#1：PTC 的受限 Python 執行環境是論文作者自己實作
- **ptc-batching-vs-reach:c8**（實驗結果）：Bash − PTC 的配對分數差是 +21.2 pp [+17.0, +25.5]（TheAgentCompany）與 +7.7 pp [+5.2, +10.2]（APEX-Agents），區間都不含 0，Bash 明顯較好
  - 限定條件 ptc-batching-vs-reach:c8#1：PTC 的受限 Python 執行環境是論文作者自己實作
  - 限定條件 ptc-batching-vs-reach:c8#2：PTC 輸給 Bash 的 +21.2 pp 與 +7.7 pp，有一部分可能只是目錄覆蓋不夠，這個混淆主要在目錄自製的 TheAgentCompany；論文沒有把「做法」與「目錄覆蓋」拆開
- **ptc-batching-vs-reach:c13**（部落格推論）：PTC 輸給 Bash，有一部分可能是目錄覆蓋不夠：PTC 只能呼叫固定工具目錄裡的函式，而 TheAgentCompany 的自製目錄只涵蓋任務相關 API，所以 Bash − PTC 的差距混著「PTC 的做法」與「目錄能碰到的範圍」，論文沒有拆開
  - 限定條件 ptc-batching-vs-reach:c13#1：PTC 的受限 Python 執行環境也是論文作者自己實作
- **ptc-batching-vs-reach:c14**（部落格判斷）：能碰到的範圍：PTC 只有固定工具目錄裡的函式，安全控管靠固定的工具目錄（沒有 shell）；Bash 能碰到檔案系統、任意指令、網路，任何 shell 能碰到的東西，安全控管靠隔離環境、檔案系統限制、執行上限
- **ptc-batching-vs-reach:c9**（實驗結果）：每題總 token 上，PTC 只在 TheAgentCompany／GPT-5.5 比 Bash 省（242k 對 377k）

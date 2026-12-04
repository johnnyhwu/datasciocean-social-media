# 貼文：intermediate-results-out-of-context（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：讓 500 筆資料進上下文，
之後每一輪都在付錢
補充：模型每一輪都把前面的全部內容重讀一遍。讓大量中間資料留在模型之外，之後每一輪就少讀很多。
表列：例子｜找出標題含「bug」的 open issue：500 個裡有 20 個符合
表列：左標題｜Tool-only
表列：左內文｜每次呼叫一個工具，500 筆完整內容回到上下文
表列：左數字｜之後 9 輪約 945,000 token
表列：右標題｜Bash 或 PTC
表列：右內文｜寫程式先篩選，只有 20 個標題回到上下文
表列：右數字｜之後 9 輪約 48,600 token
表列：註｜PTC 是讓模型寫一小段 Python 呼叫工具；試算數字都是假設
引用：c1, c3, c4, c6, ptc-batching-vs-reach:c3

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：拿掉 60 個專用工具，只給 AI 一個 Bash｜細節：同模型、同考題，只給 Bash 分數更高、token 更少；方向可信，幅度別照搬
系列第 2 則：讓 500 筆資料進上下文，之後每一輪都在付錢｜細節：Bash 與 PTC 省 token，關鍵是讓中間資料留在模型外；兩者差在能碰到什麼（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：機制
主標：模型沒有跨呼叫的記憶，
每一輪都重讀整份上下文
補充：上下文是模型每次被呼叫時讀入的全部文字：system prompt、任務描述、過去每一輪的動作，以及每個工具回傳的結果。
表列：圖標題｜同一筆工具結果，之後每一輪都被重讀
表列：圖例一｜起始上下文
表列：圖例二｜這筆工具結果
表列：圖例三｜之後每輪新增的內容
表列：公式｜成本 ＝ 大小 × 剩餘輪數
表列：所以呢｜有快取時，相同前綴以較低單價重讀，但 token 數沒有減少；這個省法仍成立，只是金額差距變小。
圖註：這個機制屬一般知識，不是論文內容；論文只提供 PTC 的 token 拆解表作為旁證
引用：c1, c2, c5｜帶出限定條件：c1#1, c1#2

### 第 4 張
版型：table
小標籤：試算
主標：同一個任務試算，
差了約 19 倍
補充：假設每筆完整 issue 約 200 token、每個標題約 20 token、起始上下文 5,000 token，取得結果之後還要 9 輪。
表列：圖例｜之後 9 輪合計讀入的 token
表列：橫條一｜Tool-only：首輪後 100,000 token 進上下文｜945,000
表列：橫條二｜Bash 或 PTC：只有 400 token 進上下文｜48,600
表列：所以呢｜試算假設兩種做法模型自己的輸出相同；首輪的 5,000 兩邊一樣，比較的是之後 9 輪。
圖註：自編例子，數字都是假設，不是論文的實驗結果
引用：c4, c5, c6｜帶出限定條件：c6#1, c6#2

### 第 5 張
版型：table
小標籤：論文旁證
主標：PTC 省下的，
主要不是「呼叫次數」
補充：PTC 是讓模型寫一小段 Python 來呼叫工具。相對 Tool-only，它平均每次執行只包 2.0 個工具呼叫；未快取輸入與快取讀取卻大幅減少，輸出幾乎不變。
表列：欄一｜未快取輸入
表列：欄二｜快取讀取
表列：欄三｜輸出
表列：列一｜TheAgentCompany｜−97.6k｜−86.8k｜+0.2k
表列：列二｜APEX-Agents｜−45.4k｜−44.0k｜−0.4k
表列：表標題｜PTC 相對 Tool-only 的 token 差，依任務與模型配對
表列：所以呢｜論文作者的解釋：中間結果在程式裡處理、只回傳選出的輸出，後續各輪的上下文就變短。原文措辭是「可能」，沒有直接驗證。
引用：c7, c8, c9

### 第 6 張
版型：table
小標籤：PTC 對 Bash
主標：都能批次，
差在能碰到什麼
補充：PTC 是模型寫一小段 Python，程式裡只能呼叫預先定義的 typed tools；Bash 能碰到檔案系統、任意指令、網路。
表列：左標題｜PTC
表列：左碰得到｜只有固定工具目錄裡的函式
表列：左安全｜安全控管靠固定的工具目錄
表列：右標題｜Bash
表列：右碰得到｜shell 能碰到的一切
表列：右安全｜安全控管靠隔離環境、檔案系統限制、執行上限
表列：分數一｜Bash − PTC｜分數差 +21.2 個百分點（TheAgentCompany）、+7.7 個百分點（APEX-Agents），區間都不含 0
表列：分數二｜PTC − Tool-only｜TheAgentCompany +3.5 個百分點 [+0.8, +6.2]，是持平的例外；APEX-Agents −1.5 個百分點 [−3.9, +0.9]
表列：所以呢｜PTC 輸給 Bash，可能有一部分只是目錄覆蓋不夠：TheAgentCompany 的目錄是自製的，論文沒拆開。PTC 的受限 Python 環境是作者自己實作，也額外加了專屬的 prompt 指示。
圖註：跟 Bash 比，PTC 只在 TheAgentCompany／GPT-5.5 這一格比較省 token
引用：ptc-batching-vs-reach:c1, ptc-batching-vs-reach:c3, ptc-batching-vs-reach:c7, ptc-batching-vs-reach:c8, ptc-batching-vs-reach:c13, ptc-batching-vs-reach:c14, ptc-batching-vs-reach:c9｜帶出限定條件：ptc-batching-vs-reach:c1#1, ptc-batching-vs-reach:c1#2, ptc-batching-vs-reach:c1#3, ptc-batching-vs-reach:c1#4, ptc-batching-vs-reach:c3#1, ptc-batching-vs-reach:c7#1, ptc-batching-vs-reach:c8#1, ptc-batching-vs-reach:c8#2, ptc-batching-vs-reach:c13#1

### 第 7 張
版型：table
小標籤：存起來 · 判斷規則
主標：資料該不該進上下文？
先問 2 個問題
表列：問題｜這筆結果大不大？之後會不會再用到原文？
表列：分支一｜大，而且之後只需要其中一小部分｜別讓它整份進上下文，三選一：
表列：做法一｜工具端先整理輸出｜篩選、挑欄位、截斷、分頁再回傳；代價是每個工具都要設計，整理不當會丟掉需要的資訊
表列：做法二｜讓 agent 寫程式處理｜Bash 的 pipe 或 PTC 的 Python；代價是需要執行環境與安全控管
表列：做法三｜上下文壓縮｜用摘要取代舊內容；摘要可能遺失細節
表列：分支二｜結果小，或之後每輪都要參考原文｜直接放進上下文
表列：選介面｜論文作者的建議：合規要求只能用固定工具目錄 → PTC；能把任意程式碼執行隔離起來 → Bash
引用：c1, c10, c11, c12, ptc-batching-vs-reach:c17｜帶出限定條件：c1#3

### 第 8 張
版型：takeaway
先問的問題：agent 的 token 都花到哪裡去了？
主標：大量的中間資料，留在模型外
表列：帶走一｜進了上下文，每一輪都要再付一次｜一筆結果的成本＝大小 × 剩餘輪數
表列：帶走二｜PTC 省的主要不是呼叫次數｜TheAgentCompany 上每次執行只包 2.0 個呼叫，未快取輸入卻比 Tool-only 少 97.6k
表列：帶走三｜Bash 和 PTC 差在能碰到什麼｜分數差 Bash − PTC：TheAgentCompany +21.2、APEX-Agents +7.7 個百分點
表列：來源｜論文：Is Bash All You Need?（Microsoft、CMU）
表列：連結｜完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
表列：收藏標題｜設計 agent 工具輸出前，先收藏這篇
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 論文
引用：c1, c3, c5, c8, ptc-batching-vs-reach:c1, ptc-batching-vs-reach:c8

## Threads 串文

### 正文
agent 每呼叫一次模型，系統都要把整份上下文重新送進去。

模型沒有跨呼叫的記憶。
所以一筆工具結果在第 s 輪進來，之後每一輪都要再讀一次：成本是大小乘以剩餘輪數。

自編試算：找出標題含 bug 的 open issue，500 個裡有 20 個符合。
Tool-only 讓 500 筆完整內容進上下文，之後 9 輪合計約 945,000 token；
Bash 或 PTC 只讓 20 個標題進來，約 48,600，差約 19 倍（數字都是假設）。

論文的旁證：PTC 平均每次執行只包 2.0 個呼叫；TheAgentCompany 上未快取輸入卻比 Tool-only 少了 97.6k，輸出幾乎不變。

但 PTC 整體還是輸給 Bash（TheAgentCompany +21.2、APEX-Agents +7.7 個百分點；PTC 的受限 Python 環境是作者自己實作）。兩者都能批次，差在能碰到什麼：PTC 只能呼叫固定工具目錄，Bash 能碰到 shell 碰得到的一切。

你們的 agent，工具結果是整份丟回上下文，還是先整理過？
引用：c1, c2, c4, c5, c6, c8, ptc-batching-vs-reach:c1, ptc-batching-vs-reach:c8, ptc-batching-vs-reach:c14, c7｜帶出限定條件：c6#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：大量中間資料進了上下文，之後每一輪都要再讀一次；Is Bash All You Need? 的作者認為 PTC 省 token 可能就是因為中間結果留在程式裡。Bash 和 PTC 差在能碰到什麼。

要注意三件事：
1. 每輪重讀的機制屬一般知識，不是論文內容；有快取時單價較低，但 token 數沒有減少。
2. 論文作者對 PTC 省 token 的解釋用的是「可能」，沒有直接驗證。
3. PTC 輸給 Bash 有一部分可能只是目錄覆蓋不夠，論文沒有拆開。

論文：Is Bash All You Need?（Microsoft、CMU）
完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
同系列：拿掉 60 個專用工具，只給 AI 一個 Bash
https://www.threads.com/@datasciocean/post/Dgco7SYgYCS
同系列：在 Bash 上再加工具，看不出分數好處（尚未發布）
引用：c1, c9, ptc-batching-vs-reach:c1, ptc-batching-vs-reach:c11, ptc-batching-vs-reach:c8

## IG caption

agent 的 token 花在哪？500 筆資料進上下文，之後每一輪都要重讀一次

・試算：同一個任務試算，差了約 19 倍
・論文旁證：PTC 省下的，主要不是「呼叫次數」
・PTC 對 Bash：都能批次，差在能碰到什麼
・存起來 · 判斷規則：資料該不該進上下文？先問 2 個問題

圖片來源：第 6 張（表 9）改繪自原始論文的圖表

先收藏，下次設計工具輸出時拿出來對一下 📌
你們的 agent，工具結果是整份丟回上下文，還是先整理過？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/is-bash-all-you-need

#BashAgent #AIAgent #ContextEngineering #AI工程師 #論文拆解

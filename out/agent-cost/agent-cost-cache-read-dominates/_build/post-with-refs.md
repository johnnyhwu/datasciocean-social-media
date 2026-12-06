# 貼文：agent-cost-cache-read-dominates（zh-TW）

## IG 輪播（共 7 張）

### 第 1 張
版型：cover
小標籤：Token 帳單拆解
主標：AI 幫你寫 code，
最貴的卻不是寫 code
補充：研究拆了 16,000 次 AI agent 解 GitHub 任務的帳單：最大塊是每一輪都重讀一次的歷史，而且它是單價最便宜的那種 token。
表列：左卡標題｜直覺以為的大頭
表列：左卡項目｜它寫出來的 code（output）
表列：左卡說明｜單價高：約是 cache read 的 80 倍
表列：右卡標題｜實際的帳單主角
表列：右卡項目｜每一輪重讀的歷史（cache read）
表列：右卡說明｜單價最便宜，卻被重讀太多次
引用：c1, c2, c3, c4, c7

### 第 2 張
版型：context
小標籤：量級
主標：AI 讀進去的 token，
是它寫出來的 153.85 倍
補充：研究讓 8 款主流模型在 OpenHands 框架上，跑 SWE-bench Verified 的 500 個 GitHub 任務，每題 4 次，共 16,000 條軌跡；一條軌跡就是 agent 解一題的完整紀錄。
表列：倍數一｜約 3500 倍｜token 用量對比單輪程式推理：丟一題、回一個答案
表列：倍數二｜約 1200 倍｜token 用量對比多輪程式對話：來回討論，但不實際執行
表列：比例標題｜agentic coding 的 input 對 output token 比例
表列：比例｜153.85 : 1
表列：所以呢｜agent 寫 code 跟聊天差了三個數量級，而且成本幾乎完全由 input 驅動：錢花在「讀」，不是「寫」。
圖註：一格綠色是 output，對上約 154 格紅色 input
引用：c1, c2, c5

### 第 3 張
版型：table
小標籤：為什麼
主標：最便宜的 token，
重讀太多次就變最大塊
補充：OpenHands 把所有歷史對話與環境回饋，每一回合原封不動往後傳，只增不減；模型每一輪都要重看一次累積的歷史。
表列：定義｜cache read＝每一輪重新讀取已快取的歷史；研究把 token 分成 output、non-cached input、cache creation、cache read 四類，它單價最便宜
表列：例子｜假設的例子：回顧一個字 1 元、寫一個字 80 元
表列：橫條一｜這一輪重看前面累積的 15 萬字歷史｜15 萬元
表列：橫條二｜這一輪只寫了 500 字程式碼｜4 萬元
表列：所以呢｜滾雪球：回合數變多，每回合要重讀的歷史也跟著變長，累積的 input 是二次方成長。每回合多疊 1 段，10 回合就要讀 1+2+…+10＝55 段。
引用：c3, c4, c6, c7

### 第 4 張
版型：table
小標籤：尖峰
主標：逐回合看帳單：一條基線，
加幾根可預測的尖峰
補充：以其中一條軌跡（astropy-7336 這一題）為例逐回合看成本：平時穩穩往上漲，某幾步突然暴衝。
表列：基線｜基線＝cache read，隨 context 累積穩定變大
表列：尖峰一｜讀進大檔案
表列：尖峰二｜建立新檔
表列：尖峰三｜跑測試噴出大量 error log
表列：尖峰四｜最後的總結
表列：尖峰說明｜尖峰＝引入全新內容的動作
表列：吃重一｜以 input 為主的回合｜工具回傳新內容，例如查看新檔案、跑測試
表列：吃重二｜以 output 為主的回合｜agent 自己推理、產生腳本
表列：所以呢｜尖峰綁定在特定動作類型上，所以成本尖峰可以預測，也可以主動迴避。
圖註：示意圖：形狀依文字描述畫成，不是論文的實測數值
引用：c9, c10

### 第 5 張
版型：table
小標籤：解法
主標：context 別只往後堆：
換階段就清一次
補充：Context 垃圾回收：agent 找完檔案、準備動手改 code 時，刪掉 cat、grep 印出來、之後大多用不到的大段輸出，再把前面的探路對話壓成一段低成本 summary。
表列：橫條一｜找檔案階段（Explore）｜系統提示詞＋問題描述＋10 次 grep 結果＋2 個檔案的完整程式碼｜約 150k
表列：橫條二｜改 code 階段（Fix），清完之後｜系統提示詞＋目標問題總結＋鎖定檔案的目標程式碼區段｜約 15k
表列：省下｜清完後，後面每一輪要重讀的 context 約剩一成：省下的就是每回合都要再付一次的 cache read
表列：代價｜代價：summary 可能漏掉之後才發現重要的細節，壓縮前最好保留「被丟掉的內容可以用工具重新讀回」的退路。
圖註：做法與 150k、15k 是從論文發現推導出的設計示意，不是論文實測
引用：c11, c12, c13｜帶出限定條件：c11#1, c12#1

### 第 6 張
版型：table
小標籤：冷靜濾鏡
主標：搬回你的系統前，
先看 3 個前提
表列：濾鏡一｜只測了單線、只增不減的 agent｜16,000 條軌跡全建立在 OpenHands 上；換成樹狀搜尋、RAG 式記憶檢索或多代理協作，token 怎麼累積、快取命中多少都會完全不同，數字不能直接搬。
表列：濾鏡二｜依階段拆成本，只看了一個模型｜把軌跡切成階段看成本的部分，只以 Claude Sonnet 4.5 為對象。
表列：濾鏡三｜SWE-bench 是純 Python｜換成 Java、C++ 這種編譯繁重的語言，或要瀏覽器渲染的前端任務，工具回饋的時間與 error log 的體積都會更大，成本動態只會比論文呈現的更極端。
引用：c1, c14｜帶出限定條件：c1#1, c1#2

### 第 7 張
版型：takeaway
小標籤：30 秒複習
先問的問題：AI 寫 code 的錢，到底花在哪？
主標：花在每一輪重讀的歷史上
表列：帶走一｜大頭是 input，不是 output｜在 OpenHands 上跑 SWE-bench，input 對 output 是 153.85 比 1
表列：帶走二｜最便宜的 cache read 變最大塊｜只增不減的歷史每回合都被重讀，累積的 input 二次方成長
表列：帶走三｜把 context 當記憶體管｜換階段時刪掉用完的 cat、grep 輸出，探路對話壓成 summary，並留好用工具讀回的退路
表列：來源｜來源：AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解
表列：連結｜完整拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money
表列：收藏標題｜存起來，下次看 agent 帳單時對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c3, c6, c7, c11, c13

## Threads 串文

### 正文
AI coding agent 的帳單，大頭不是它寫的 code，
而是它每一輪都重讀一次的歷史。

一份研究讓 8 款模型在 OpenHands 上跑了 16,000 條 SWE-bench 軌跡：
input 對 output 的 token 比例是 153.85 比 1。
output 的單價大約是 cache read 的 80 倍，吃掉最多錢的卻是 cache read。

原因是滾雪球。
OpenHands 把所有歷史對話與環境回饋，每一回合原封不動往後傳；
回合數線性成長、每回合要重讀的歷史也線性成長，累積的 input 就是二次方成長。

拿其中一條軌跡逐回合看帳單，是一條穩定上升的基線，加上幾根尖峰：
讀進大檔案、建立新檔、跑測試噴出一大坨 error log、最後的總結。
尖峰綁在特定動作上，所以可以預測，也可以主動迴避。

解法是 Context 垃圾回收：把 prompt 當記憶體管，不當只能往後寫的日誌。

你的 agent 現在會清 context 嗎？還是一路 append 到底？
引用：c1, c2, c3, c6, c9, c10, c11｜帶出限定條件：c11#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 7 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：在 OpenHands 上跑 SWE-bench，coding agent 的帳單主角是每一輪重讀的歷史（cache read），不是 output。

冷靜看三點：
・16,000 條軌跡全在 OpenHands 這種單線、append-only 的框架上；樹狀搜尋、RAG 式記憶檢索或多代理協作，數字不能直接搬。
・依階段的成本拆解只以 Claude Sonnet 4.5 為對象。
・Context 垃圾回收是從論文發現推導出來的設計，不是論文提出或實測的方法；代價是 summary 可能漏掉之後才發現重要的細節。

完整拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money
同系列：同一題重跑，AI 帳單可以差 30 倍（尚未發布）
引用：c1, c11, c13

## IG caption

AI 寫程式的 token 費用花在哪？最便宜的 cache read 竟是帳單最大塊 👇

・為什麼：最便宜的 token，重讀太多次就變最大塊
・尖峰：逐回合看帳單：一條基線，加幾根可預測的尖峰
・解法：context 別只往後堆：換階段就清一次
・冷靜濾鏡：搬回你的系統前，先看 3 個前提

先收藏，下次看 agent 帳單時拿出來對一下 📌
你的 agent 會清 context，還是一路 append 到底？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money

#CodingAgent #AIAgent #LLM #PromptCaching #AI工程師

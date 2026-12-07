# Threads：AI 寫 code 的帳單，大頭不是寫 code

- 發文方式：**一則輪播貼文**（正文＋全部 7 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）

## 貼文正文（附下方全部圖片）

```text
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
```

## 附圖（依序）

![第 1 頁](../ig/01.png)
![第 2 頁](../ig/02.png)
![第 3 頁](../ig/03.png)
![第 4 頁](../ig/04.png)
![第 5 頁](../ig/05.png)
![第 6 頁](../ig/06.png)
![第 7 頁](../ig/07.png)

## 回覆：連結與系列

```text
帶走一句：在 OpenHands 上跑 SWE-bench，coding agent 的帳單主角是每一輪重讀的歷史（cache read），不是 output。

冷靜看三點：
・16,000 條軌跡全在 OpenHands 這種單線、append-only 的框架上；樹狀搜尋、RAG 式記憶檢索或多代理協作，數字不能直接搬。
・依階段的成本拆解只以 Claude Sonnet 4.5 為對象。
・Context 垃圾回收是從論文發現推導出來的設計，不是論文提出或實測的方法；代價是 summary 可能漏掉之後才發現重要的細節。

完整拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money
同系列：同一題重跑，AI 帳單可以差 30 倍（尚未發布）
```

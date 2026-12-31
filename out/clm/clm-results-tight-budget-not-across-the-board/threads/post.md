# Threads：論文說高 11.4%，換成絕對值約 6 點

- 發文方式：**一則輪播貼文**（正文＋全部 9 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）
- 標籤（topic_tag）：**Context Engineering**

## 貼文正文（附下方全部圖片）

```text
讓模型用 Bash 自己改 context 的 CLM，不是全面領先：
是在預算緊的時候較省、不輸。

論文摘要寫「高 11.4%」，那是相對值；
換成絕對值，對最強對手 Summary 約多 6 點。

EdgeBench 預算 32K 時，CLM 分數較高、算力只要約 4 成；
放寬到 128K，準確率優勢就消失，只剩省成本。

還有一個坑：讓模型自動改寫 skill，
挑選用的 dev 上漲 61.5 點，
定案後在沒參與挑選的 test 上只漲 35.9 點。
用來挑的資料，不能拿來報成績。

你看論文時，會先把「高 X%」換成絕對值嗎？
```

## 附圖（依序）

![第 1 頁](../ig/01.png)
![第 2 頁](../ig/02.png)
![第 3 頁](../ig/03.png)
![第 4 頁](../ig/04.png)
![第 5 頁](../ig/05.png)
![第 6 頁](../ig/06.png)
![第 7 頁](../ig/07.png)
![第 8 頁](../ig/08.png)
![第 9 頁](../ig/09.png)

## 回覆：連結與系列

```text
如果你要自己做，要注意的是這些輔助：

CLM 在剩 2,048 tokens 時會收到編輯提醒，
編輯回合不計輪數，超預算還能退回重試。
對手有沒有，論文沒說明。

EdgeBench 是三次取最好，沒有變異數，2 點以內的差距分不出真假。

FLOPs 是公式算的理論值，不是延遲或帳單。

完整拆解：datasciocean.com/paper-intro/context-language-models
同系列：把 context 變成一個檔案，讓模型自己改
https://www.threads.com/@datasciocean/post/DheY-HYGe4_
同系列：改 context 越前面越貴；只獎勵便宜，模型會直接放棄
https://www.threads.com/@datasciocean/post/Dhg34BonUZS
```

## 第二波：原生文字＋連結卡（輪播發布 24～48 小時後另發）

- 連結卡：https://datasciocean.com/paper-intro/context-language-models/（發布時自動加 UTM）

```text
想改 agent 的 context 壓縮策略，通常得改 harness（包在模型外、跑迴圈的程式）。
Context Language Models 論文的 CLM 把 context 變成檔案，改策略只要放一段文字指令。

論文用 Claude 4.6 Sonnet 在 BrowseComp-Plus 測了三種指令（下為無指令→有指令）：
・門檻設 16K／24K／32K，首次壓縮中位數為 16.0K／23.6K／30.9K（48K 預算、200 輪、30 道較長題）
・只在子任務邊界壓縮：邊界兩輪內比例 0.40→0.88（四題同 session、24K 預算）
・編輯前先備份：完整備份比例 0.00→0.68（16K 預算、200 題）

冷靜看三點：
三組只量「有沒有照做」，沒報任務正確率，證明可控性，不是策略比較好。
前兩指令附路徑與範例，比一句話具體；門檻實驗裡，context 大小是 harness 餵的，成功部分可能靠這提示。
指令就放在可改寫的 context 裡，模型能否把它刪掉，論文沒討論。

文章把三段指令原文，和什麼條件下才值得放手給模型一起拆開看。
```

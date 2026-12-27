# 貼文：corpusmap-entity-map-method（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
小標籤：企業文件搜尋
主標：答案在會議記錄裡，
AI 搜專案名卻搜不到
補充：因為那份記錄沒寫專案名。CorpusMap 先把「哪些文件提到同一個人、同一個專案」連成地圖，讓 Agent 順著找過去。
表列：左標題｜只搜專案名
表列：左指令｜grep "Atlas"
表列：左命中｜Q3 Status Report
表列：左漏掉｜Nov 6 Standup
表列：左原因｜會議記錄，沒寫 Atlas
表列：左結果｜要找的那份，搜不出來
表列：右標題｜CorpusMap：順著地圖找
表列：站一｜Q3 Status Report
表列：站二｜J. Chen（人）
表列：站三｜Nov 6 Standup
表列：右結果｜提到同一個人，就接得上
引用：c1, c6

### 第 2 張
版型：context
小標籤：地圖怎麼走
主標：專案名斷掉的地方，
用同一個人接起來
補充：KAIST 與 Microsoft 的論文 CorpusMap：替反覆出現的人、專案、事件各寫一個專屬頁面，叫 Entity Page，再連到提到它的文件。
表列：步驟一｜專案｜Atlas 的 Entity Page｜列出提到 Atlas 的文件
表列：步驟二｜文件｜Q3 Status Report｜同時提到 Atlas 和 J. Chen，它就是橋
表列：步驟三｜人｜J. Chen 的 Entity Page｜列出提到 J. Chen 的文件
表列：步驟四｜文件｜Nov 6 Standup｜會議記錄，沒寫 Atlas，但在 J. Chen 那頁找得到
表列：所以呢｜Agent 沒有新工具，用的是 ls、grep、cat 這類指令。預設還會先附一份建議先看的文件清單，但論文正文沒寫附幾份。
圖註：簡化重畫：只留論文例子裡的一條路，其他文件和連線省略
引用：c1, c2, c5, c6, c13, c14｜帶出限定條件：c14#1

### 第 3 張
版型：table
小標籤：一頁長這樣
主標：每條事實都附出處，
Agent 不必信任摘要
補充：摘要會漏東西，所以 CorpusMap 把頁面疊在原文件上面，不取代它。看到可疑的地方，就回原文核對。
表列：頁名｜Atlas
表列：概述｜概述｜公司的資料搬遷專案，出現在進度報告、信件和合約裡
表列：事實標題｜重點事實
表列：事實一｜負責人是 J. Chen｜Q3 Status Report
表列：事實二｜上線延到下一季｜十月的信件
表列：事實三｜由外部廠商協助｜廠商合約
表列：別名｜出現過的名稱｜Atlas、Atlas 專案、資料搬遷案
表列：文件｜連到的文件｜三份文件的路徑，由程式附上
表列：所以呢｜寫頁面的 LLM 也有規矩：只能寫原文件明講的事，不能因為某人連到某份文件，就推論是那個人負責。
圖註：頁面內容是假設的例子，欄位是 CorpusMap 的設計
引用：c7, c8, c9, c6, bipartite-shared-neighbor-over-edges:c11

### 第 4 張
版型：table
小標籤：最核心的一步
主標：光是名字像，
不能當成同一個
補充：畫地圖時，要認出不同文件裡的同一個人或專案。CorpusMap 偏保守：名稱相似不算證據，要看完整的上下文。
表列：錯一｜同一個人，被當成兩個｜例如 J. Chen 和 Jason Chen 各開一頁，連線切成兩半，橋就斷了
表列：錯二｜兩個人，被併成一個｜例如公司有兩個 J. Chen，頁面混進不相干的事實
表列：解｜分不出來，就先不連｜標成「還不確定」（UNRESOLVED），不記任何連線
表列：所以呢｜這兩種錯各有多常發生，論文沒有量化。
圖註：人名是假設的例子
引用：c10, c11, c12

### 第 5 張
版型：table
小標籤：實測結果
主標：四個模型分數都變高，
輸入 token 比直接搜少 34% 到 57%
補充：397 題來自三組測試，每題都要湊齊至少兩份文件。綜合品質分是三組分數的平均，沒有地圖、直接搜原始文件時是 53.85 到 67.69 分。
表列：欄一｜綜合品質分，比直接搜多幾分
表列：欄二｜答題的輸入 token，比直接搜少
表列：模型一｜GPT-5.5｜+6.44｜−57%
表列：模型二｜GPT-5.6 Luna｜+11.73｜−35%
表列：模型三｜GPT-5.6 Terra｜+6.76｜−34%
表列：模型四｜GPT-5.6 Sol｜+6.99｜−57%
表列：所以呢｜不是多做一份目錄就有用：論文也試過替每份文件寫一頁重點，四個模型裡只有兩個贏過直接搜。
圖註：論文做了顯著性檢定，重抽的單位是題目，不是獨立重跑整套實驗
引用：corpusmap-results-gain-source:c1, corpusmap-results-gain-source:c2, corpusmap-results-gain-source:c3, corpusmap-results-gain-source:c4, corpusmap-results-gain-source:c5, corpusmap-results-gain-source:c9, corpusmap-results-gain-source:c11｜帶出限定條件：corpusmap-results-gain-source:c5#1

### 第 6 張
版型：table
小標籤：成本
主標：地圖交給便宜模型畫，
貴的模型照樣能用
補充：地圖是事先離線畫好的，可以重用。論文讓最便宜的 GPT-5.6 Luna 來畫，再交給 GPT-5.5 答題。
表列：圖一標題｜畫地圖的成本上限（美元）
表列：成本一｜GPT-5.5 自己畫｜4,732.14
表列：成本二｜Luna 畫｜74.65
表列：圖二標題｜GPT-5.5 在其中一組測試的分數
表列：分數一｜沒有地圖｜65.60
表列：分數二｜用 Luna 的地圖｜73.59
表列：分數三｜用自己畫的地圖｜76.60
表列：所以呢｜預算有限，可以先讓便宜模型畫：成本上限約是 GPT-5.5 自己畫的 1.6%，分數少 3.01，還是比沒有地圖高 7.99 分。
圖註：這組測試叫 EnterpriseRAG-Bench，論文只在這組試過，也沒附標準差
引用：corpusmap-build-reuse-incremental:c1, corpusmap-build-reuse-incremental:c3, corpusmap-build-reuse-incremental:c4, corpusmap-build-reuse-incremental:c5, corpusmap-results-gain-source:c7｜帶出限定條件：corpusmap-build-reuse-incremental:c1#1, corpusmap-build-reuse-incremental:c4#1

### 第 7 張
版型：table
小標籤：冷靜濾鏡
主標：成效要打折看的
三個地方
表列：濾鏡一｜瓶頸看起來不在找文件時，幾乎沒好處｜三組測試之一的 HERB，內容是模擬的軟體公司文件。GPT-5.5 在這組從 62.31 分只升到 64.37 分，單看這組，Luna 的 token 還用得比直接搜多。
表列：濾鏡二｜分數變高，有一部分只是因為找到了文件｜綜合品質分把「有沒有找到文件」也算進去。用論文的數字重算，只看答案品質，GPT-5.5 的進步從 6.44 分縮成 4.82 分。
表列：濾鏡三｜測試的文件庫，遠小於真實企業｜主要實驗約 2.8k 到 6.4k 份文件，最大放大到約 2 萬份，離論文動機講的數十萬份還很遠。
引用：corpusmap-results-gain-source:c1, corpusmap-results-gain-source:c2, corpusmap-results-gain-source:c6, corpusmap-results-gain-source:c7, corpusmap-results-gain-source:c8, corpusmap-results-gain-source:c11, corpusmap-results-gain-source:c14, corpusmap-build-reuse-incremental:c1｜帶出限定條件：corpusmap-results-gain-source:c1#1, corpusmap-results-gain-source:c1#2, corpusmap-results-gain-source:c11#1, corpusmap-build-reuse-incremental:c1#2

### 第 8 張
版型：table
小標籤：要不要做
主標：你的文件庫，
需要先畫地圖嗎？
補充：左邊是 CorpusMap 鎖定的問題，右邊是它在測試裡效果不好的狀況。
表列：左標題｜值得試
表列：左一｜答案散在兩份以上的文件
表列：左二｜文件用內部代號，照問題的字面搜不到
表列：左三｜同一批文件一直被問，每題又從頭找同樣的關係
表列：右標題｜先別急
表列：右一｜瓶頸不在找文件，地圖能幫的空間小
表列：右二｜只想省 token：論文另外試了 MAI-Thinking-1 這個模型，用量反而增加
表列：提醒標題｜上線前先想權限
表列：提醒｜一頁把分散的資訊集中，沒權限看原文件的人，可能從這頁看到摘要。論文建議依權限等級分開建地圖，但沒有實驗驗證。
引用：c2, corpusmap-results-gain-source:c8, corpusmap-results-gain-source:c12, corpusmap-build-reuse-incremental:c12

### 第 9 張
版型：takeaway
小標籤：30 秒複習
先問的問題：文件裡沒寫專案名，AI 要怎麼找到它？
主標：先把「誰出現在哪」
連成地圖，再讓 AI 搜
表列：帶走一｜先確認問題真的是「找不到」｜瓶頸不在找文件的那組測試，加了地圖幾乎沒有好處
表列：帶走二｜字面搜不到，就找共用的人或專案｜CorpusMap 替人、專案、事件各寫一頁，連到提到它的文件
表列：帶走三｜地圖可以請便宜模型畫｜在論文試過的那一組測試，貴的模型拿來用，分數還是比沒有地圖高
表列：來源｜來源：CorpusMap 論文 Follow the Entities（KAIST、Microsoft）
表列：連結｜完整拆解：datasciocean.com/paper-intro/corpusmap
表列：收藏標題｜存起來，下次 AI 找不到文件時對照
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c2, corpusmap-results-gain-source:c1, corpusmap-build-reuse-incremental:c1, corpusmap-build-reuse-incremental:c3｜帶出限定條件：corpusmap-results-gain-source:c1#2, corpusmap-build-reuse-incremental:c1#1

## Threads 串文

### 正文
不給 Agent 新的搜尋工具，先幫文件庫畫一張地圖，
四個模型的分數都變高，輸入 token 還比直接搜少 34% 到 57%。

這張地圖叫 CorpusMap。
反覆出現的人、專案、事件各有一頁，連到提到它的文件。

論文舉了一個例子。
搜 Atlas，找不到 11 月 6 日的站會記錄，因為裡面沒寫 Atlas。
但 Q3 Status Report 同時提到 Atlas 和 J. Chen。
打開 J. Chen 那頁，就接到那份記錄了。
預設設定下，Agent 開工前還會先拿到一份建議先看的文件清單。

地圖還能請便宜模型畫。
在 EnterpriseRAG-Bench 這組測試裡，GPT-5.6 Luna 畫一次，成本上限 74.65 美元；GPT-5.5 自己畫，上限 4,732.14 美元。
GPT-5.5 改用 Luna 的地圖，分數少 3.01，還是比沒有地圖高。

你們公司有哪種文件，是 AI 老是搜不到的？
引用：c1, c5, c6, c13, c14, corpusmap-results-gain-source:c5, corpusmap-results-gain-source:c11, corpusmap-results-gain-source:c7, corpusmap-build-reuse-incremental:c3, corpusmap-build-reuse-incremental:c4｜帶出限定條件：corpusmap-build-reuse-incremental:c4#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：字面搜不到的文件，可以靠它和別份文件共用的人或專案來找，CorpusMap 就是先把這些關係連好。

想照做，先知道三件事：
・主要實驗的文件庫只有約 2.8k 到 6.4k 份，遠小於真實企業。
・有一組測試（HERB）的瓶頸看起來不在找文件，加了地圖幾乎沒有好處，Luna 用的 token 還比直接搜多。
・一頁集中很多資訊，沒權限的人可能看到摘要。論文建議依權限分開建地圖，但沒有實驗驗證。

怎麼認出同一個人、怎麼增量更新，完整拆解：
datasciocean.com/paper-intro/corpusmap
引用：c1, c5, corpusmap-results-gain-source:c1, corpusmap-results-gain-source:c11, corpusmap-results-gain-source:c14, corpusmap-build-reuse-incremental:c12

## IG caption

企業文件搜尋：記錄沒寫專案名，AI Agent 就搜不到？CorpusMap 先畫人和專案的地圖 👇

・一頁長這樣：每條事實都附出處，Agent 不必信任摘要
・最核心的一步：光是名字像，不能當成同一個（畫地圖時，要認出不同文件裡的同一個人或專案）
・實測結果：四個模型分數都變高，輸入 token 比直接搜少 34% 到 57%（397 題來自三組測試，每題都要湊齊至少兩份文件）
・成本：地圖交給便宜模型畫，貴的模型照樣能用（地圖是事先離線畫好的，可以重用）
・冷靜濾鏡：成效要打折看的，三個地方
・要不要做：你的文件庫，需要先畫地圖嗎？

圖片來源：第 2 張（圖 1）、第 5 張（表 3）、第 6 張（表 4）改繪自原始論文的圖表

先收藏，下次 AI 找不到文件時拿出來對照 📌
你們公司有哪種文件，是 AI 老是搜不到的？留言聊聊 👇
完整拆解：datasciocean.com/paper-intro/corpusmap

#RAG #CorpusMap #AIAgent #企業搜尋 #AI工程師

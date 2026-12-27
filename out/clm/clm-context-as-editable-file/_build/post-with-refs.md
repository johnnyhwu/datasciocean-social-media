# 貼文：clm-context-as-editable-file（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：只想刪 3 條沒用的，
摘要卻改寫了另外 97 條
補充：假設 agent 的 context 裡有 100 條搜尋結果，其中 3 條沒用。
表列：左卡標題｜工具只有「壓成摘要」
表列：左卡便條｜全部歷史壓成一份摘要
表列：左卡結果｜其他 97 條的原文被改寫了
表列：右卡標題｜CLM：context 是一個檔案
表列：右卡刪除｜30｜31｜57
表列：右卡動作｜寫一小段程式，只刪那三條
表列：右卡結果｜其他 97 條原文保留
引用：c1, c5

### 第 2 張
版型：context
小標籤：現有做法
主標：過去，context 怎麼改一直是人說了算
補充：論文認為前兩類做法有同一個天花板：模型能做的操作，都是人事先設計好的。
表列：定義｜harness＝包在模型外面、負責跑 agent 迴圈與組裝每輪 context 的程式
表列：第一類｜harness 定義｜固定規則｜固定規則｜Codex 風格摘要：用到預算的 75% 時，整段歷史換成一份摘要
表列：第二類｜action-based｜模型｜人設計的選單｜例如讓模型呼叫壓縮、存檔、撈回這幾個工具
表列：第三類｜CLM｜模型｜模型自己寫程式｜context 是一個檔案，用 Bash 想改哪裡就改哪裡
引用：c1, c2, c3, c4

### 第 3 張
版型：table
小標籤：怎麼運作
主標：context 就是一個檔案，模型用 Bash 改
補充：這是介面設計，不是新演算法。一般語言模型每一輪只能把新內容接在後面，CLM 則讓模型直接決定下一輪 context 的完整內容。
表列：步驟一｜harness 把當前 context 寫進檔案｜路徑寫在 system prompt
表列：步驟二｜模型用 Bash 或 Python 改它｜像編輯其他檔案一樣
表列：步驟三｜檔案一改完，自動同步回模型那邊
表列：步驟四｜下一輪模型看到的，就是改過的 context
表列：沒動｜這一輪沒動檔案：新生成的 token 照舊接在後面
表列：所以呢｜論文說改法可以是「任意函數」；實際上，只能改成模型寫得出 Bash 或程式做到的樣子。
引用：c1, c6, c7, c8｜帶出限定條件：c1#2

### 第 4 張
版型：table
小標籤：放手之後
主標：放手之後，模型自己發明了計分板和筆記欄
補充：論文觀察到，模型會自己發明新做法，例如這四個。
表列：發明一｜計分板｜在 context 裡維護一個計分板，用 163 次原地編輯追蹤子 agent 的狀態
表列：發明二｜新角色 notes｜在 user、assistant 之外，新增一種原本模板沒有的角色，專門放自己的內部筆記
表列：發明三｜批次刪除｜用迴圈批次刪掉沒用的搜尋結果
表列：發明四｜compact_turns｜自己定義的輔助函數，同一次任務中被呼叫 37 次
表列：多agent｜多 agent 也只是檔案：agent swarm 就是工作區裡放多個 context 檔案；subagent 的啟動與結束，就是建立與刪除一個 context 檔案。
引用：c9, c10

### 第 5 張
版型：table
小標籤：論文的小考
主標：現有方法少了原地改和踢出 context，簡單任務也失手
補充：論文自建小考 ContextBench，只量 context 管理本身：指令已明講該做什麼，能全部記住的 agent 一定全對。
表列：任務一｜Needle Retention｜選擇性保留｜2～8 行重要句混在 140 行雜訊裡，重要句要原文保留
表列：任務二｜Sudoku Sketchpad｜原地小改｜16×16 數獨，每回合只改一格
表列：任務三｜KV Store｜存檔與撈回｜SET 資料先存檔，24 次 GET 查詢時撈回來
表列：任務四｜Log Triage｜存檔與撈回｜一批批 log，之後 24 次查詢與計數
表列：結果｜CLM 接近滿分，明顯高於其他方法
表列：失手標題｜論文歸納：其他方法失手的三個原因
表列：原因一｜摘要會遺漏或編造｜Needle 和 Sudoku 都栽在這裡
表列：原因二｜沒有原地編輯｜每改一格，都得重寫整盤數獨
表列：原因三｜存得進檔案，踢不出 context｜資料存到檔案了，卻沒辦法從 context 主動刪掉
圖註：各方法都用 GPT-5.4、context 上限 32K 比較。
引用：context-chunk-keep-offload-compress-delete:c6, context-chunk-keep-offload-compress-delete:c8, context-chunk-keep-offload-compress-delete:c11, context-chunk-keep-offload-compress-delete:c12, context-chunk-keep-offload-compress-delete:c14｜帶出限定條件：context-chunk-keep-offload-compress-delete:c11#2

### 第 6 張
版型：table
小標籤：怎麼用
主標：一塊 context 該留、存檔、壓、刪，還是原地改？
補充：context 滿了，要決定對哪一塊做什麼。這張表是我依論文歸納的三個失敗原因整理的。
表列：動作一｜之後要逐字用到，而且不大｜留在 context｜任何改寫都可能失真
表列：動作二｜之後要逐字用到，但很大｜存檔，context 只留指標，要用時再 grep｜摘要有損，存檔無損
表列：動作三｜只需要大意｜壓成摘要｜省空間，失真可以接受
表列：動作四｜已經沒用｜直接刪｜留著只佔空間
表列：動作五｜結構固定、常常只改一小處｜原地改｜重寫整份又貴又容易抄錯
表列：例子｜封面那 3 條沒用的搜尋結果，屬於這一格
表列：所以呢｜同一份 context，不同的塊要用不同動作；拿這張表，就能檢查你的 harness 缺哪一格。
引用：c5, context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c3, context-chunk-keep-offload-compress-delete:c5｜帶出限定條件：context-chunk-keep-offload-compress-delete:c1#1

### 第 7 張
版型：table
小標籤：冷靜看
主標：讀 CLM 的結果前，先看三個前提
補充：看 CLM 的結果之前，先知道這三件事。
表列：濾鏡一標籤｜harness 有幫忙
表列：濾鏡一標題｜「何時改」不是全靠模型
表列：濾鏡一內文｜論文實驗裡，離預算上限剩 2,048 tokens 時，harness 會提醒「該編輯 context 了」；對手有沒有同樣待遇，論文沒說明。ContextBench 上，CLM 也帶著一份給模型看的 skill 說明，上面有 harness 給的 token 用量。
表列：濾鏡二標籤｜小考有偏
表列：濾鏡二標題｜測的是「做不做得到」
表列：濾鏡二內文｜指令已明講要刪哪段，測不到「判斷該留什麼」；題目由同一團隊設計，形式正好需要 CLM 才有的刪除與原地改。接近滿分只說明操作範圍夠大，不代表策略比較聰明。
表列：濾鏡三標籤｜安全未解
表列：濾鏡三標題｜模型寫了又讀回的地方，指令可能一直留著
表列：濾鏡三內文｜論文提到，可編輯的 context 可能讓注入的指令跨輪留下，但沒有做實驗，也沒提出防禦。摘要、筆記、記憶都有這個問題；CLM 編輯不受限，暴露的範圍比摘要更大。
表列：評價｜是否優於「固定流程加好的 prompt」，論文沒有直接證明。
引用：c11, c12, c16, c17, c18, context-chunk-keep-offload-compress-delete:c11, context-chunk-keep-offload-compress-delete:c12, context-chunk-keep-offload-compress-delete:c13, context-chunk-keep-offload-compress-delete:c14｜帶出限定條件：c1#1, c4#1, c16#1, c18#1, context-chunk-keep-offload-compress-delete:c11#1, context-chunk-keep-offload-compress-delete:c11#3, context-chunk-keep-offload-compress-delete:c12#1, context-chunk-keep-offload-compress-delete:c14#1, context-chunk-keep-offload-compress-delete:c14#2

### 第 8 張
版型：takeaway
先問的問題：context 快爆了，還要整段壓成摘要嗎？
主標：CLM 把 context 交給模型改；
動手前先問這 3 題
表列：帶走一｜這塊之後還要原文嗎？｜要、而且很大，就存檔留指標：摘要有損，存檔無損
表列：帶走二｜你的 harness 缺哪一格？｜只會壓成摘要，就補上「存檔」和「原地改」兩種動作
表列：帶走三｜模型寫了、之後又會讀回嗎？｜會，那裡就可能藏住指令：後面幾輪看起來像「我自己寫的」，比一次性的注入更難辨認
表列：來源｜來源：Context Language Models 論文提出的 CLM
表列：連結｜完整拆解：datasciocean.com/paper-intro/context-language-models
表列：收藏標題｜下次設計 context 管理，先拿這 3 題對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c5, c17, context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c3, context-chunk-keep-offload-compress-delete:c5｜帶出限定條件：c1#2

## Threads 串文

### 正文
context 爆了，不再替模型設計壓縮工具，
直接把 context 變成一個檔案，讓它用 Bash 自己改。

這是 Context Language Models 論文的做法，叫 CLM。

過去的方法，總有一件事鎖在人手裡：
harness 用固定規則做摘要，模型完全沒有發言權；
action-based 讓模型決定何時壓縮，
但能做哪些操作，是人設計好的選單。
CLM 連「怎麼改」都交給模型。

放手之後，模型還自己發明了計分板、筆記欄，
和一個同一次任務中被呼叫 37 次的輔助函數。

每一塊 context 該留、存檔、壓、刪，還是原地改，
我整理成一張五格表，在第 6 張。

你的 agent 現在怎麼處理 context 爆掉？
只有摘要，還是能存檔、原地改？
引用：c1, c2, c3, c4, c9, context-chunk-keep-offload-compress-delete:c1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：CLM 把 context 變成一個檔案、讓模型用 Bash 改，何時改與怎麼改都交給模型。

冷靜看兩點：

「何時改」不是全靠模型。
實驗中 harness 在剩 2,048 tokens 時會提醒；
對手有沒有同樣待遇，論文沒說明。

ContextBench 接近滿分，
但這份小考由同一團隊設計，
測的是「做不做得到」，不是「判斷該留什麼」。

五格表是我依論文歸納的三個失敗原因整理的，不是論文原文。

完整拆解：datasciocean.com/paper-intro/context-language-models
同系列：改 context 越前面越貴；只獎勵便宜，模型會直接放棄（尚未發布）
同系列：論文說高 11.4%，換成絕對值約 6 點（尚未發布）
引用：c1, c12, context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c13, c11

### 第二波連結卡（輪播發布 24～48 小時後另發的獨立貼文，讀者不一定看過輪播）
在 system prompt 開頭寫一句「context 快滿了記得整理」，聽起來很合理。
問題是，模型不太會估自己用了多少 context。

Context Language Models 論文在附錄測過這件事：
context 一長，模型估出來的用量，會落在重複出現的那幾個數字。
用量提示離它要估的那一刻越近，越有效。
這個測試只有 50 個輸入，測的也不是論文主要實驗用的模型，當方向看就好。

換成 agent 的設計，我會這樣做：
・用量由環境去量，不叫模型自己猜。
・每次工具結果都附上目前用量，不要只在開頭講一次。
・token、時間、金額預算，都照同一套回報。

連讓模型用 Bash 改自己 context 的 CLM，實驗裡剩 2,048 tokens 時，也是靠 harness（包在模型外面、負責跑迴圈的程式）提醒它該編輯了。

但論文沒說明對手有沒有同樣的提醒，這會影響「CLM 勝出」該歸功於誰。
文章把這些比較條件和實驗數字一起拆開看。
引用：c8, c11, c12, c13, c14｜帶出限定條件：c13#1, c14#1

## IG caption

Context Language Models：agent 用 Bash 改自己 context 👇

・怎麼運作：context 就是一個檔案，模型用 Bash 改（這是介面設計，不是新演算法）
・放手之後，模型自己發明了計分板和筆記欄（論文觀察到，模型會自己發明新做法，例如這四個）
・論文的小考：現有方法少了原地改和踢出 context，簡單任務也失手
・怎麼用：一塊 context 該留、存檔、壓、刪，還是原地改？（context 滿了，要決定對哪一塊做什麼）
・冷靜看：讀 CLM 的結果前，先看三個前提（看 CLM 的結果之前，先知道這三件事）

先收藏，下次 context 快爆時拿那張五格表對一下 📌
你的 agent 現在怎麼處理 context 爆掉？只有摘要，還是能存檔、原地改？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/context-language-models

#ContextManagement #ContextEngineering #AIAgent #LLM #AI工程師

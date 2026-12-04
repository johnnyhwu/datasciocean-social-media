# 貼文：discard-history-relevance-at-the-time（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
小標籤：Agent 記憶管理
主標：Context 一爆，
你的 Agent 先丟掉什麼？
補充：留著越來越貴，丟錯了可能回不去。一塊 context 其實有 5 種處理法，選法看它之後怎麼用。
表列：左卡標題｜只有一招
表列：左卡內容｜整段壓成摘要
表列：左卡結果｜論文歸納：摘要會遺漏或編造細節
表列：右卡標題｜五種處理法
表列：右卡動作｜留著｜存到檔案｜壓成摘要｜直接刪｜原地改
表列：右卡結果｜看這塊之後怎麼用、有多大，再選
引用：context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c12, intermediate-results-out-of-context:c1, c6

### 第 2 張
版型：table
小標籤：收藏這張表
主標：一塊 context 怎麼處理？
5 種動作，看它之後怎麼用
補充：依「之後要不要逐字用到、有多大、會不會一直小改」來分，不只壓成摘要一種。
表列：動作一｜之後要逐字用到，而且不大｜留著｜任何改寫都可能失真
表列：動作二｜之後要逐字用到，但很大｜存到檔案，context 只留指標，要用再搜（grep）｜摘要有損，存檔無損
表列：動作三｜只需要大意｜壓成摘要｜省空間，失真可以接受
表列：動作四｜已經沒用｜直接刪｜留著只佔空間
表列：動作五｜結構固定、常常只改一小處｜原地改｜重寫整份又貴又容易抄錯
表列：結論｜包在模型外面、只會壓成摘要的 harness，缺的就是存檔和原地改這兩格。
圖註：這張表依論文歸納的失敗原因整理而成，不是論文原文
引用：context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c2, context-chunk-keep-offload-compress-delete:c3, context-chunk-keep-offload-compress-delete:c5｜帶出限定條件：context-chunk-keep-offload-compress-delete:c1#1

### 第 3 張
版型：table
小標籤：成本
主標：全部留著？每個 token
之後每一輪都要再付一次
補充：模型沒有跨呼叫的記憶，每一輪都把整份 context 重讀一遍。一筆結果的成本，是它的大小乘以剩餘輪數。
表列：例子｜假設的例子：500 個 open issue 裡，找出 20 個標題含 bug 的
表列：圖例｜比的是之後 9 輪總共重讀的 token；假設兩邊模型輸出相同
表列：橫條一｜500 筆完整內容都進 context｜945,000
表列：橫條二｜寫程式先篩，資料留在模型外，只讓 20 個標題進來｜48,600
表列：倍數｜差約 19 倍
表列：所以呢｜結果大、之後只用到一小部分，就讓它留在模型外；結果小或之後每輪都要參考原文，就直接放進來。
圖註：假設每筆 issue 約 200 token、標題約 20 token，起始 context 5,000 token
引用：intermediate-results-out-of-context:c1, intermediate-results-out-of-context:c2, intermediate-results-out-of-context:c4, intermediate-results-out-of-context:c5, intermediate-results-out-of-context:c6, intermediate-results-out-of-context:c12｜帶出限定條件：intermediate-results-out-of-context:c6#1, intermediate-results-out-of-context:c6#2, intermediate-results-out-of-context:c1#3

### 第 4 張
版型：context
小標籤：直接丟歷史
主標：歷史全丟、只留狀態：
步數加倍，成本只加倍
補充：Google 與 Purdue 的 SKILL.state：每一步只看任務指令、一份描述「世界現在長什麼樣」的狀態、最新觀察。思考過程用完就丟，prompt 大小大致固定。
表列：左標題｜保留歷史：每一步多讀一截
表列：左總和｜1+2+…+10 = 55
表列：右標題｜只留狀態：每一步一樣長
表列：右總和｜10 個 1 = 10
表列：實測標題｜論文的倉儲環境，任務從 100 步加倍到 200 步，總 token 變成幾倍：
表列：實測一｜保留完整歷史的對照組｜約 4.7 倍｜理論 4 倍
表列：實測二｜SKILL.state｜約 1.9 倍｜理論 2 倍
表列：所以呢｜保留歷史，總量隨步數平方成長，步數加倍約 4 倍；只留狀態是線性，約 2 倍。兩組實測各自接近理論值。
圖註：每格 1 單位是簡化；實際每步是指令、狀態、觀察的長度相加
引用：c2, skillstate-state-replaces-history:c1, skillstate-state-replaces-history:c9, skillstate-state-replaces-history:c10｜帶出限定條件：skillstate-state-replaces-history:c1#1, skillstate-state-replaces-history:c9#1

### 第 5 張
版型：table
小標籤：壓成摘要的坑
主標：摘要沒寫錯，
發票卻在交接時不見了
補充：Anthropic 一篇談 subagent 的文章指出：subagent 回傳給主 agent 的是自己寫的摘要，不是原始資料；摘要省略了什麼，主 agent 完全看不到。
表列：問題｜客人問：「這筆訂單能不能退？發票怎麼處理？」
表列：左標題｜拆成 subagent
表列：左一｜退貨 agent 讀完訂單原文
表列：左二｜回報一句「可退貨」，完全正確
表列：左三｜主 agent 不知道發票已開立、需先作廢
表列：右標題｜單一 loop
表列：右一｜主 agent 自己讀訂單原文
表列：右二｜看得見發票狀態
表列：右三｜回答時一併處理作廢
表列：定義｜subagent＝被上層叫去處理某件子任務的 agent
表列：所以呢｜沒有人做錯事，資訊卻在交接時掉了：只留摘要、丟掉原文，就是在賭摘要沒漏掉要緊的東西。
圖註：例子是部落格為了說明而設計的情境；文章也列了三種仍該保留 subagent 的情況
引用：subagent-boundary-lossy-handoff:c2, subagent-boundary-lossy-handoff:c3, subagent-boundary-lossy-handoff:c5, subagent-boundary-lossy-handoff:c6, subagent-boundary-lossy-handoff:c7, subagent-boundary-lossy-handoff:c8, c7｜帶出限定條件：subagent-boundary-lossy-handoff:c3#1, subagent-boundary-lossy-handoff:c6#1, subagent-boundary-lossy-handoff:c7#1, subagent-boundary-lossy-handoff:c8#1

### 第 6 張
版型：table
小標籤：生死取捨
主標：能不能丟，不看模型多強，
看當下判斷得出有沒有用
補充：丟掉原文，等於賭「這筆有沒有用」在資訊出現的那一刻就判斷對；拿掉回頭核對原始資料的路，賭錯就沒有回頭路。
表列：左標題｜丟歷史：SKILL.state 論文自己承認的三種失效
表列：失效一｜狀態要記哪些欄位，沒辦法事先固定
表列：失效二｜早期觀察當下沒被判斷為重要，後來才發現有關：沒寫進狀態，事後找不回來
表列：失效二註｜三者中最容易在正式環境踩到
表列：失效三｜任務要的就是歷史本身，例如稽核、debug 溯源
表列：右標題｜同樣的問題，也出現在精簡 agent 的 skill 檔時
表列：右例子｜今天問代數題，把「階乘規則」判成低相關刪掉；明天問到階乘，規則已經不在
表列：右規則一｜有明確的當下問題｜按相關性，刪掉無關的
表列：右規則二｜不知道之後會被問什麼｜只合併重複的，不按相關性刪
圖註：階乘題的例子是假設的情境。
引用：c1, c5, c6, relevance-vs-redundancy-compression:c1, relevance-vs-redundancy-compression:c3, relevance-vs-redundancy-compression:c5

### 第 7 張
版型：table
小標籤：改的位置
主標：要刪要改，盡量改在後面
補充：決定要刪要改之後，位置也影響成本：伺服器只能沿用開頭完全相同的那段快取，從第一個改動的 token 開始，後面全部要重算。
表列：圖標題｜論文附錄的示範例子（Qwen3.6-27B）：單輪計算量
表列：橫條一｜只追加：沿用 18,000 tokens 的快取｜1.41
表列：橫條二｜改中間：沿用 10,000 tokens｜5.74
表列：橫條三｜改開頭：沿用 0，等於沒有快取｜10.81
表列：單位｜單位：10^14 FLOPs（計算量）
表列：倍數｜改開頭是只追加的 7.7 倍
表列：規則｜context 依變動頻率排：穩定的放前面，常變動的放最後。
表列：但書｜這是標準服務的情況；論文另在服務端提出一種做法（SCR），改中間後仍能重用留下來的快取。
圖註：長度為說明而選、非實測；數字是理論計算量，不是延遲或帳單
引用：context-edit-cost-by-position:c3, context-edit-cost-by-position:c4, context-edit-cost-by-position:c7, context-edit-cost-by-position:c10, context-edit-cost-by-position:c13｜帶出限定條件：context-edit-cost-by-position:c4#1, context-edit-cost-by-position:c7#1, context-edit-cost-by-position:c7#2, context-edit-cost-by-position:c10#1, context-edit-cost-by-position:c10#2, context-edit-cost-by-position:c13#1, context-edit-cost-by-position:c13#2

### 第 8 張
版型：table
小標籤：冷靜濾鏡
主標：這些數字，先打個折再用
表列：濾鏡一｜「每輪重付」是一般知識｜Is Bash All You Need 這篇論文只提供一張 token 拆解表當旁證；有快取時重讀的單價較低、token 數沒少，金額差距會變小。
表列：濾鏡二｜長任務數字只在自建環境測過｜SKILL.state 最有說服力的長任務數字，都來自論文自己設計的合成環境；換到軟體版本庫環境，25 步時保留完整歷史的對照組準確率 0.94，反而贏過 SKILL.state 的 0.88。
表列：濾鏡三｜「摘要會遺漏或編造」來自自建小考｜ContextBench 是提出方法的同一團隊設計、專門量 context 管理的小測試；測的是「做不做得到」，不是「判斷該留什麼」。
引用：intermediate-results-out-of-context:c1, intermediate-results-out-of-context:c3, c3, c9, skillstate-state-replaces-history:c10, context-chunk-keep-offload-compress-delete:c6, context-chunk-keep-offload-compress-delete:c12, context-chunk-keep-offload-compress-delete:c13｜帶出限定條件：intermediate-results-out-of-context:c1#1, intermediate-results-out-of-context:c1#2, c9#1, c9#2, skillstate-state-replaces-history:c10#1, context-chunk-keep-offload-compress-delete:c12#1

### 第 9 張
版型：takeaway
小標籤：30 秒複習
先問的問題：Context 一爆，丟掉之前先問什麼？
主標：這筆資訊有沒有用，
現在判斷得出來嗎？
表列：帶走一｜全部留著，成本一路累積｜進了 context 的每個 token，之後每一輪都要再付一次
表列：帶走二｜判斷不了，就先別丟原文｜做會跑很久的 agent，先列出要記的狀態欄位；當下判斷不了該不該記的資訊，那部分就還需要保留歷史
表列：帶走三｜要改就改在後面｜穩定的放前面、常變動的放最後，別讓改開頭害後面全部重算
表列：來源｜來源：SKILL.state、Context Language Models、Is Bash All You Need 等四篇論文，與 Anthropic 談 subagent 的文章
表列：連結｜完整拆解：datasciocean.com/paper-intro/skill-state
表列：收藏標題｜存起來，下次 context 快爆時照表選
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：intermediate-results-out-of-context:c1, intermediate-results-out-of-context:c3, c14, c16, context-edit-cost-by-position:c4, context-edit-cost-by-position:c10, subagent-boundary-lossy-handoff:c3, context-chunk-keep-offload-compress-delete:c2, skillstate-state-replaces-history:c2

## Threads 串文

### 正文
Context 爆了，不是全部壓成摘要，
而是每一塊各自決定：留著、存到檔案、壓成摘要、直接刪，還是原地改。

全部留著，成本一路累積：
模型每一輪都把整份 context 重讀，
進來的每個 token，之後每一輪都要再付一次。

全部丟掉也有代價。
Google 與 Purdue 的 SKILL.state 乾脆只留一份狀態、歷史全丟：步數加倍，成本只約加倍；
但論文自己承認：早期觀察當下沒被判斷為重要、後來才發現有關，就再也找不回來。

subagent 交接是同一個坑。舉個假設的例子：
摘要寫「可退貨」完全正確，「發票要先作廢」卻沒寫進去。

所以能不能丟，不看模型多強，
看「有沒有用」能不能在資訊出現的當下就判斷對。

五格決策表在第 2 張。
你的 harness 現在預設是哪一格？只會壓成摘要，還是能存檔、原地改？踩過丟錯資料的坑嗎？
引用：context-chunk-keep-offload-compress-delete:c1, intermediate-results-out-of-context:c1, skillstate-state-replaces-history:c1, skillstate-state-replaces-history:c2, c1, c5, c6, subagent-boundary-lossy-handoff:c6, subagent-boundary-lossy-handoff:c7｜帶出限定條件：subagent-boundary-lossy-handoff:c6#1, subagent-boundary-lossy-handoff:c7#1, skillstate-state-replaces-history:c1#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：Context 一爆，先問這筆資訊有沒有用、現在判斷得出來嗎；判斷不了的地方，就還需要保留歷史或原文。

冷靜看三點：
・「每輪重付」是一般知識，論文只提供 token 拆解表當旁證；有快取時金額差距會變小。
・SKILL.state 的長任務數字，來自論文自建的合成環境。
・五格表是部落格依 Context Language Models 論文的失敗原因整理的，不是論文原文。

完整拆解：
datasciocean.com/paper-intro/skill-state
datasciocean.com/paper-intro/context-language-models
datasciocean.com/paper-intro/is-bash-all-you-need
datasciocean.com/paper-intro/skillzip
datasciocean.com/ai-concept/subagent-fold
引用：c14, c16, intermediate-results-out-of-context:c1, skillstate-state-replaces-history:c10, context-chunk-keep-offload-compress-delete:c1, context-chunk-keep-offload-compress-delete:c2

## IG caption

AI Agent 記憶管理：context 爆了別只會壓縮，丟錯一塊就救不回來 👇

・收藏這張表：一塊 context 怎麼處理？5 種動作，看它之後怎麼用
・成本：全部留著？每個 token，之後每一輪都要再付一次
・壓成摘要的坑：摘要沒寫錯，發票卻在交接時不見了
・生死取捨：能不能丟，不看模型多強，看當下判斷得出有沒有用
・改的位置：要刪要改，盡量改在後面
・冷靜濾鏡：這些數字，先打個折再用

圖片來源：第 7 張（圖 5）改繪自原始論文的圖表

先收藏，下次 context 快爆時拿第 2 張五格表對一下 📌
你的 agent 現在怎麼管 context？踩過丟錯資料的坑嗎？留言聊聊 👇
完整拆解：datasciocean.com/paper-intro/skill-state

#ContextEngineering #AIAgent #LLM #AI工程師

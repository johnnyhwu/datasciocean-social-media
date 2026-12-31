# 貼文：clm-results-tight-budget-not-across-the-board（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：論文說高 11.4%，
換成絕對值約 6 點
補充：讓模型自己用 Bash 改 context 的 CLM，論文摘要的數字用的都是當下最好看的相對值或設定。
表列：欄名｜論文摘要說｜換算之後
表列：翻譯一｜「高 11.4%」｜約 6 點｜BrowseComp-Plus 準確率：相對值換成絕對值
表列：翻譯二｜「高 5%、少 59% FLOPs」｜單一最好看的設定｜EdgeBench 32K、Qwen3.6-27B 那一格
表列：翻譯四｜「最多提升 35.9 點」｜起點是完全沒指令｜單一任務、32K 預算，不是對人手寫 skill
引用：c1, c6, c9, clm-text-steering-and-skill-evolution:c10｜帶出限定條件：clm-text-steering-and-skill-evolution:c10#1

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：把 context 變成一個檔案，讓模型自己改｜細節：過去總有一件事鎖在人手裡；CLM 讓模型用 Bash 改 context，留、存檔、壓、刪、原地改自己選
系列第 2 則：改 context 越前面越貴；只獎勵便宜，模型會直接放棄｜細節：成本幾乎看要重算多少 token；教模型省錢，只能在答對的軌跡之間比成本
系列第 3 則：論文說高 11.4%，換成絕對值約 6 點｜細節：緊預算下以較低成本打平或稍好；預算放寬到 128K 準確率優勢消失，挑 skill 的分數不能報成績（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：主要實驗
主標：準確率只贏兩個基準，
第三個贏在成本
補充：同一個模型 Qwen3.6-27B、32K 預算、100 輪上限，對最強對手 Summary：用固定規則做摘要的 harness（包在模型外面、負責跑 agent 迴圈的程式）。
表列：圖標題｜準確率
表列：組一｜BrowseComp-Plus（深度研究）｜59.4｜約 53.3
表列：組二｜TBLite（終端機任務輕量版）｜73.7｜67.0
表列：打平｜TB2.1｜89 個終端機任務：準確率打平，只贏在成本
表列：成本一｜BCP：FLOPs 少 21.5%
表列：成本二｜TBLite：少 9%
表列：成本三｜TB2.1：少 29.5%
表列：所以呢｜準確率在兩個基準贏約 6～7 點；成本在三個基準省 9%～29.5%。
圖註：Summary 的 53.3% 由「相對高 11.4%」反推。
引用：c2, c3, c4, c5, c6, clm-text-steering-and-skill-evolution:c2b

### 第 4 張
版型：table
小標籤：預算
主標：預算放寬到 128K，
準確率優勢消失
補充：EdgeBench-10：10 個程式庫優化任務，agent 連續優化 12 小時，評分 0 到 100（Qwen3.6-27B）。
表列：圖標題｜分數（0～100）
表列：組一｜預算 32K｜44.6｜42.3
表列：組二｜預算 128K｜47.3｜47.8
表列：算力一｜32K：179 對 437 PF，少約 59%
表列：算力二｜128K：142 對 222 PF，少約 36%
表列：所以呢｜封面的「高 5%、少 59% FLOPs」就是 32K 這一格。預算一放寬，只剩省算力這個優勢；可能是預算寬裕時管理壓力小，策略差距也跟著縮小。
圖註：PF＝每次試驗的平均 prefix-reuse PFLOPs。
引用：c8, c9, c11, c13｜帶出限定條件：c11#1, c13#2

### 第 5 張
版型：table
小標籤：改策略
主標：改策略不必改程式，
寫一段指令就行
補充：成績之外，CLM 還有一個特點：context 管理變成模型自己的行為，想改策略，就在 context 放一段指令或 skill（教模型怎麼做事的文字說明）。用 Claude 4.6 Sonnet 測了三種：
表列：卡一｜壓縮時機｜超過 Y tokens 就壓縮到約 4K｜設定：48,000 tokens 預算、200 輪上限、30 道較長的題目
表列：卡一門檻｜設 16K → 第一次壓縮在 16.0K｜設 24K → 23.6K｜設 32K → 30.9K
表列：卡二｜壓縮位置｜只在子任務邊界壓縮｜設定：四個問題串在同一個 session、24,000 tokens 預算
表列：卡二比例｜邊界附近兩輪內有壓縮的比例｜0.40｜0.88
表列：卡三｜備份習慣｜每次編輯前先備份到新資料夾｜設定：16,000 tokens 預算、200 道題
表列：卡三比例｜編輯前有完整備份的比例｜0.00｜0.68
表列：圖例｜無指令｜有指令
表列：所以呢｜量的是「模型有沒有照指令做」，沒有報任務正確率：證明可控，不代表策略比較好。前兩個指令附了檔案路徑與範例，比一句話具體；第一個實驗的 context 大小是 harness 餵給模型的，成功有一部分可能要歸功於這個提示。
引用：clm-text-steering-and-skill-evolution:c1, clm-text-steering-and-skill-evolution:c3, clm-text-steering-and-skill-evolution:c4, clm-text-steering-and-skill-evolution:c5｜帶出限定條件：clm-text-steering-and-skill-evolution:c1#1, clm-text-steering-and-skill-evolution:c4#1, clm-text-steering-and-skill-evolution:c4#2, clm-text-steering-and-skill-evolution:c4#3, clm-text-steering-and-skill-evolution:c4#4, clm-text-steering-and-skill-evolution:c4#5, clm-text-steering-and-skill-evolution:c4#6

### 第 6 張
版型：table
小標籤：自動改寫 skill
主標：挑 skill 用的 dev 漲 61.5 點，
沒參與挑選的 test 只漲 35.9
補充：再進一步：讓另一個模型讀成功與失敗的軌跡，自動改寫 skill，一輪輪重複；模型權重和 harness 都不動。
表列：定義｜dev＝用來挑 skill 的 102 題；test＝定案後才評一次、沒參與挑選的題目
表列：組一｜起點：完全沒有管理指令｜22.3｜38.3
表列：組二｜演化後選出的 skill｜83.8｜74.2
表列：所以呢｜在 dev 上試很多候選、報最高的，分數會系統性偏高，這叫 selection effect。編的例子：100 份真實水準都是 70% 的候選，dev 上最高的看起來約 81%。能拿來報成績的是 test。
圖註：KV Store 任務、32K 預算；Fable 5.1 改寫 Qwen3.6-27B 用的 skill。
引用：clm-text-steering-and-skill-evolution:c1, clm-text-steering-and-skill-evolution:c7, clm-text-steering-and-skill-evolution:c9, clm-text-steering-and-skill-evolution:c13, clm-text-steering-and-skill-evolution:c14, clm-text-steering-and-skill-evolution:c15, clm-text-steering-and-skill-evolution:c8｜帶出限定條件：clm-text-steering-and-skill-evolution:c9#1, clm-text-steering-and-skill-evolution:c15#1

### 第 7 張
版型：table
小標籤：冷靜看
主標：緊預算下較省、不輸，
這句可以信
補充：省下來的可能是整套設計的功勞，還不能說「context 是檔案」這個想法本身就是主因。
表列：濾鏡一標籤｜harness 有幫忙
表列：濾鏡一標題｜沒拆開自由編輯與輔助的功勞
表列：濾鏡一內文｜CLM 享有剩 2,048 tokens 的編輯提醒、編輯回合不計輪數、超預算退回重試；對手有沒有，論文沒說明，也沒有實驗把這些輔助關掉。零樣本實驗裡 CLM 的 system prompt 與 skill 內容也沒給。
表列：濾鏡二標籤｜雜訊
表列：濾鏡二標題｜2 點以內的小勝不算數
表列：濾鏡二內文｜EdgeBench 每個任務跑三次取最好的一次，沒有變異數，約 2 點以內分不出真差距還是雜訊。FLOPs 是公式算的理論值，不是實測延遲或帳單。
表列：濾鏡三標籤｜證據拼湊
表列：濾鏡三標題｜沒有一個模型從頭走到尾
表列：濾鏡三內文｜零樣本實驗用 Qwen3.6-27B 與 Claude 4.6 Sonnet，RL 用 Qwen3.5-9B，Software World 用 GPT-5.6-Sol：沒有任何一個模型從頭走到尾。
表列：評價｜skill 演化證明的是「有 skill 比沒 skill 好」，不是比人手寫的好；長時間任務上演化後是否更強，論文沒有這組實驗。
引用：c1, c7, c17, c18, clm-text-steering-and-skill-evolution:c17｜帶出限定條件：c1#1, c1#2, c4#1, c4#2, c5#1, c5#2, c9#1, c9#2, c9#3, c11#2, c11#3, c13#1, clm-text-steering-and-skill-evolution:c9#2, c19#1, clm-text-steering-and-skill-evolution:c1#2

### 第 8 張
版型：table
小標籤：什麼時候放手
主標：什麼時候該讓模型
自己管 context？
補充：我的看法：最有信心的是預算緊的時候。
表列：欄名｜條件｜證據
表列：條件一｜預算緊｜直接，最強｜EdgeBench 32K 時 CLM 較準又省；128K 時準確率打平，只剩省成本
表列：條件二｜模型夠強｜間接｜小模型 9B 很少編輯 context，一半任務完全不編輯
表列：條件三｜任務長｜沒有驗證｜沒有實驗單獨改變任務長度
表列：所以呢｜目前不是完全放手，harness 還是要當外部保險。三個條件同時成立是我編的組合，論文沒測過；它只是決定從哪裡開始試的經驗法則，不是必要條件。
引用：c19｜帶出限定條件：c19#2

### 第 9 張
版型：takeaway
先問的問題：下次看到論文寫「高 X%」？
主標：讀論文數字，
先問這 3 題
表列：帶走一｜這是相對值還是絕對值？｜「高 11.4%」換成絕對值約 6 點
表列：帶走二｜是不是取最好的一次？｜跑三次取最好那次的數字要打折，約 2 點以內的小勝不該當證據
表列：帶走三｜報的是挑選用的 dev 嗎？｜要報成績就用沒參與挑選的 test；自動優化 prompt、skill 的迴圈都適用
表列：來源｜來源：Context Language Models 論文提出的 CLM
表列：連結｜完整拆解：datasciocean.com/paper-intro/context-language-models
表列：收藏標題｜下次讀論文的數字，先拿這 3 題對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c6, c18, clm-text-steering-and-skill-evolution:c16

## Threads 串文

### 正文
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
引用：c1, c6, c9, c11, c13, clm-text-steering-and-skill-evolution:c15, clm-text-steering-and-skill-evolution:c16

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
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
引用：c1, c7, c9, clm-text-steering-and-skill-evolution:c15

### 第二波連結卡（輪播發布 24～48 小時後另發的獨立貼文，讀者不一定看過輪播）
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
引用：c2, clm-text-steering-and-skill-evolution:c2b, clm-text-steering-and-skill-evolution:c3, clm-text-steering-and-skill-evolution:c4, clm-text-steering-and-skill-evolution:c5, clm-text-steering-and-skill-evolution:c6｜帶出限定條件：clm-text-steering-and-skill-evolution:c4#1, clm-text-steering-and-skill-evolution:c4#2, clm-text-steering-and-skill-evolution:c4#3, clm-text-steering-and-skill-evolution:c4#4, clm-text-steering-and-skill-evolution:c4#5, clm-text-steering-and-skill-evolution:c4#6

## IG caption

AI agent 自己管 context 的 CLM：論文數字怎麼讀 👇

・預算放寬到 128K，準確率優勢消失
・改策略不必改程式，寫一段指令就行
・自動改寫 skill：挑 skill 用的 dev 漲 61.5 點，沒參與挑選的 test 只漲 35.9
・冷靜看：緊預算下較省、不輸，這句可以信
・什麼時候放手：什麼時候該讓模型，自己管 context？（我的看法：最有信心的是預算緊的時候）

先收藏，下次讀論文的數字時拿來對一下 📌
你看論文時，會先把「高 X%」換成絕對值嗎？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/context-language-models

#ContextManagement #ContextEngineering #AIAgent #LLM #AI工程師

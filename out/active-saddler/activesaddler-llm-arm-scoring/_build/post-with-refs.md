# 貼文：activesaddler-llm-arm-scoring（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：Agent 重跑過關，
不代表弱點修好了
補充：過關可能只是運氣好，或補丁早被回滾。ActiveSaddler 套在自動修外殼的 AutoSaddler 外面，讓 LLM 讀完整證據，替每種失敗排修補優先。
表列：左標題｜原版 AutoSaddler
表列：左大字｜21.7%
表列：左單位｜固定隨機順序，GAIA2 修成功比例
表列：左說明一｜TB2 上是 33.3%
表列：右標題｜加上 ActiveSaddler
表列：右大字｜50.0%
表列：右單位｜按失敗模式評分，GAIA2 修成功比例
表列：右說明一｜TB2 上是 75.0%
表列：底註｜修成功＝訓練中觀察到失敗的題目，最後被優化後的外殼轉為成功；GAIA2、TB2 是兩個 Agent 評測基準。
引用：c1, c3, c13, activesaddler-curriculum-overview-results:c3, activesaddler-curriculum-overview-results:c13

### 第 2 張
版型：table
小標籤：追蹤弱點清單
主標：ActiveSaddler 追蹤弱點的
五個做法
補充：論文的設計與實驗結果，存起來對照自己的流程。
表列：清單一｜按失敗症狀分組，不按任務類別｜按類別太粗：第一批同類題目過關，整組嚴重度就驟降，組裡沒修的題目被冷落
表列：清單二｜也不一題一組｜分得太碎：修好又弄丟的弱點被判成最近修好，之後沒再被選中
表列：清單三｜歸類前先不看舊清單｜先寫下症狀與根因，再對照：同一種、組合、全新｜可搬到任何 LLM 歸類
表列：清單四｜過關先看有沒有補丁｜沒下補丁的隨機過關、被回滾的修復，都不算修好
表列：清單五｜修好的不壓成零分｜留一點機率抽回來，檢查有沒有被後續補丁改壞
引用：c3, c7, activesaddler-failure-pattern-arms:c1, activesaddler-failure-pattern-arms:c5, activesaddler-failure-pattern-arms:c6, activesaddler-failure-pattern-arms:c13, activesaddler-failure-pattern-arms:c14, activesaddler-failure-pattern-arms:c17

### 第 3 張
版型：context
小標籤：失敗模式
主標：把每次失敗，
整理成待修的弱點
補充：ActiveSaddler 套在自動修外殼的優化器 AutoSaddler 外面，只換掉每輪挑哪幾題。外殼是包在模型外面的 Prompt、工具與控制邏輯。
表列：紫一｜失敗模式＝一種失敗症狀，可以橫跨多道題｜例：GAIA2 的 P8「跨 App 彙整前沒把來源列舉完整，導致數字答案錯誤」，橫跨 4 道題
表列：紫二｜會越長越多｜整場優化下來，GAIA2 長出 35 個、TB2 長出 15 個；一道複雜的題目可以同時掛在好幾個模式下
表列：藍一｜像拉霸機的一支臂｜拉一次＝挑一批題目來跑，拉下去才知道修掉多少弱點；外殼一直變，報酬也跟著變
表列：好一｜回頭修的那幾輪，挑一個來修｜每輪先由探索控制器決定回頭修已知弱點、還是探新題；回頭修時，優先排序器替每個失敗模式評分，決定投資哪一個
引用：c2, activesaddler-failure-pattern-arms:c2, activesaddler-failure-pattern-arms:c3, activesaddler-failure-pattern-arms:c4, activesaddler-curriculum-overview-results:c3, activesaddler-curriculum-overview-results:c4, activesaddler-failure-pattern-arms:c1

### 第 4 張
版型：table
小標籤：分組粒度
主標：分組太粗或太細，
弱點會被漏掉
補充：GAIA2 是模擬手機環境的 Agent 評測；嚴重度＝排序器判斷這個弱點在目前外殼下是否仍活躍。換成另外兩種分組比比看。
表列：左標題｜按任務類別：太粗
表列：左項一｜tnxtee 和另外 10 道題，同屬時間類一組
表列：左項二｜第一批時間類題目過關，這組的嚴重度 0.62 → 0.12
表列：左項三｜這組被選中 3 次，tnxtee 一次都沒被抽到
表列：右標題｜一題一組：太細
表列：右項一｜維持 75 組，是失敗模式最多時 35 個的兩倍以上
表列：右項二｜4bytkx 第 31 輪修好又弄丟，之後超過 10 輪沒重跑
表列：右項三｜被判成最近修好：嚴重度 0.80 → 0.15，排名第 6 → 第 52
表列：所以呢｜真的抽到還沒修好題目的輪次比例，按失敗症狀分組在 GAIA2 比按類別、一題一組高 16.5% 與 35.3%。
圖註：TB2（命令列任務）上也高 29.9% 與 23.8%。
引用：activesaddler-failure-pattern-arms:c1, activesaddler-failure-pattern-arms:c5, activesaddler-failure-pattern-arms:c6, activesaddler-failure-pattern-arms:c7, activesaddler-failure-pattern-arms:c8, c4, activesaddler-curriculum-overview-results:c13

### 第 5 張
版型：table
小標籤：怎麼歸類
主標：先各自寫、再對照舊清單，
分類才不會被帶偏
補充：失敗模式由 LLM 從失敗紀錄裡抽出來，ActiveSaddler 強制分兩階段。
表列：壞一｜直接塞舊清單會怎樣｜LLM 容易被舊清單帶著走（錨定偏誤），把新問題硬塞進舊分類
表列：藍一｜第一階段：逐題盲抽｜禁止看既有清單，每筆失敗寫成「抽象的症狀標籤」配「具體的根因證據」
表列：藍二｜第二階段：對照既有清單三選一｜同一種就連到既有的、是幾個既有的組合就同時標記、全新就註冊新的
表列：註一｜保留根因的好處｜表面相似、根因不同的錯誤分得開；Prompt 也要求一個補丁應該能修好一個模式
表列：所以呢｜這招能搬到任何 LLM 歸類任務：trace 摘要、客訴或錯誤工單歸類、知識庫入庫。
引用：activesaddler-failure-pattern-arms:c13, activesaddler-failure-pattern-arms:c14, activesaddler-failure-pattern-arms:c15, activesaddler-failure-pattern-arms:c17

### 第 6 張
版型：table
小標籤：過關≠修好
主標：前三次重跑剛好過關，
它其實還沒修好
補充：只看最近還失敗多少來排優先，會把沒下補丁的隨機過關，誤判成不用再修。GAIA2 的 P8 案例：
表列：步壞一｜前三次被抽中｜沒補丁｜題目重跑剛好過關，沒有產生任何補丁
表列：步紫一｜排序器的判斷｜仍給高分｜執行本來就隨機、也沒有補丁處理它，這種過關證據力很弱
表列：步藍一｜出現在更多題目上｜再被選中｜同一個失敗模式出現在更多題目上，P8 再次被選中
表列：步好一｜補丁被接受｜真的修好｜最佳驗證集準確率 61.5% → 63.1%
表列：所以呢｜另一種假修好：補丁修好了那批題目，卻讓驗證集退化而被回滾，外殼裡其實沒有這個修復。
圖註：標籤＝那一步發生的事：紅色是假象，綠色是真的修好。
引用：c1, c3, c10

### 第 7 張
版型：table
小標籤：評分
主標：分數差 0.45，
抽中機率差約 20 倍
補充：排序器是唯讀的 LLM Session，替每個失敗模式評嚴重度、可修復性、泛化廣度、副作用風險四項（風險越高分越低），平均成一個分數，再用溫度 0.15 的 Softmax 依分數抽：
表列：條好一｜失敗模式 X｜分數 0.80｜95.3%
表列：條二｜失敗模式 Y｜分數 0.35｜4.7%
表列：滿格｜滿格 100%：被抽中的機率
表列：所以呢｜聚焦但不貪婪：預算大多投給 X，Y 仍有將近 5% 的機會被抽回來複檢。
圖註：說明用的數值，論文沒有公布任何分項分數。
引用：c4, c5, c6｜帶出限定條件：c6#1

### 第 8 張
版型：table
小標籤：修好多少
主標：拿掉排序器，
修成功比例只剩 30.0%
補充：修成功＝訓練中失敗、最後被外殼修成功；拿掉排序器＝每個失敗模式給一樣的分數、均勻抽。
表列：組一｜GAIA2
表列：條好一｜ActiveSaddler｜完整版｜50.0%
表列：條二｜拿掉排序器｜均勻抽｜30.0%
表列：條壞一｜AutoSaddler｜固定隨機順序｜21.7%
表列：組二｜TB2
表列：條好二｜ActiveSaddler｜完整版｜75.0%
表列：條三｜拿掉排序器｜均勻抽｜36.4%
表列：條壞二｜AutoSaddler｜固定隨機順序｜33.3%
表列：所以呢｜測試集也一樣：拿掉排序器，GAIA2 掉 4.5%、TB2 掉 7.5%，幾乎打回原版。
圖註：TB2 測試集只有 40 題，一題就佔 2.5%。
引用：c13, c14｜帶出限定條件：c14#1

### 第 9 張
版型：takeaway
先問的問題：Agent 重跑過關了，怎麼知道弱點真的修好？
主標：看證據，不只看過關率
表列：帶走一｜按失敗症狀分組｜類別太粗、一題一組太細，失敗模式能橫跨多題彙整證據
表列：帶走二｜過關先看有沒有補丁｜ActiveSaddler 讓 LLM 讀完整證據評分；改用只追蹤失敗率的簡單評分，GAIA2 測試集落後 3.1%
表列：帶走三｜修好的留一點機率複檢｜大部分預算給最該修的，修好的偶爾抽回來看有沒有被改壞
表列：來源｜來源：ActiveSaddler 論文，GAIA2 與 TB2 上的消融與案例分析
表列：連結｜完整拆解：datasciocean.com/paper-intro/active-saddler
表列：收藏標題｜收藏起來，追蹤弱點前照第 2 張五點走
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c7, c15, c16, activesaddler-failure-pattern-arms:c1｜帶出限定條件：c15#1

## Threads 串文

### 正文
你的 Agent 某題重跑過了，就代表那個弱點修好了嗎？

就像 CI 上的 flaky test，重跑變綠不代表 bug 修好了。ActiveSaddler 這篇論文在自動優化 Agent 外殼（Prompt、工具與控制邏輯）時，抓到兩種假修好：沒下補丁的隨機過關，以及修好了那批題目、卻讓驗證集退化而被回滾的補丁。

它把失敗按症狀分組，再讓 LLM 讀完整證據替每組評分，依分數抽籤決定先修哪個；修好的也留一點機率抽回來複檢。

GAIA2 的 P8 就是這樣：前三次重跑都剛好過關、沒有補丁，排序器仍給它高優先度；後來補丁被接受，最佳驗證集準確率 61.5% → 63.1%。

結果，GAIA2 上訓練中失敗的題目，最後修成功 50.0%；固定隨機順序的 AutoSaddler 只有 21.7%。

你們怎麼判斷一個 bug 是真的修好，還是剛好沒重現？
引用：c1, c3, c5, c10, c13, activesaddler-failure-pattern-arms:c1, activesaddler-curriculum-overview-results:c3, c7

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：ActiveSaddler 按失敗症狀追蹤弱點，過關要看有沒有補丁、補丁有沒有留在外殼裡；修好的弱點不壓成零分，留一點機率抽回來複檢。

冷靜看：Softmax 那組 95.3% 對 4.7% 是說明用的數值，論文沒有公布分項分數；只看過關率的 EMA 評分只在 GAIA2 測；TB2 測試集只有 40 題，一題就佔 2.5%。

完整拆解：datasciocean.com/paper-intro/active-saddler
同系列：同樣練到 58.5%，題目隨機排要花 4.6 倍的錢（尚未發布）
同系列：該回頭修舊 bug，還是去找新 bug？（尚未發布）
引用：c1, c6, c7, c14, c15, activesaddler-failure-pattern-arms:c1

## IG caption

重跑過關≠修好：ActiveSaddler 失敗題修成功 50.0%，固定順序 21.7% 👇

・追蹤弱點清單：ActiveSaddler 追蹤弱點的，五個做法（論文的設計與實驗結果，存起來對照自己的流程）
・分組粒度：分組太粗或太細，弱點會被漏掉（GAIA2 是模擬手機環境的 Agent 評測）
・怎麼歸類：先各自寫、再對照舊清單，分類才不會被帶偏
・過關≠修好：前三次重跑剛好過關，它其實還沒修好
・評分：分數差 0.45，抽中機率差約 20 倍
・修好多少：拿掉排序器，修成功比例只剩 30.0%（修成功＝訓練中失敗、最後被外殼修成功）

先收藏，整理失敗紀錄前照第 2 張五點對一下 📌
你們怎麼判斷 bug 是真的修好？留言聊聊 👇
完整拆解：ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題

#AgentHarness #AIAgent #LLMOps #AIEvaluation #AI工程師

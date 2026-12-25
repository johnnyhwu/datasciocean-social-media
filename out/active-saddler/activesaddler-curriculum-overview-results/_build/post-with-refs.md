# 貼文：activesaddler-curriculum-overview-results（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：同樣練到 58.5%，
題目隨機排要花 4.6 倍的錢
補充：讓 AI 自動修 Agent 外殼：ActiveSaddler 只換掉每輪挑哪幾題，GAIA2 驗證集練到 58.5% 花 298 美元；固定隨機順序要 1,360 美元。
表列：左標題｜固定隨機順序
表列：左大字｜1,360 美元
表列：左單位｜原版 AutoSaddler 練到 58.5%
表列：左說明一｜多花到 1,838 美元，準確率也沒再上去
表列：右標題｜動態選題
表列：右大字｜298 美元
表列：右單位｜加上 ActiveSaddler 選題
表列：右說明一｜每個補丁反而貴約 45%
表列：底註｜兩邊都用 AutoSaddler 修外殼、產生補丁，只差每輪挑哪幾題；費用含優化器與執行任務兩端。
引用：activesaddler-cost-per-patch-vs-accuracy:c1, activesaddler-cost-per-patch-vs-accuracy:c8, activesaddler-cost-per-patch-vs-accuracy:c4, c3

### 第 2 張
版型：table
小標籤：優化前清單
主標：讓 AI 自動修 Agent 外殼前，
先對這五點
補充：存起來，排題目順序之前逐項對一下。
表列：清單一｜題目順序別寫死｜外殼一改，題目的價值就跟著變；固定排程會還沒修好就換題
表列：清單二｜別花大錢事先排難度｜先把每題跑 5 遍量難度、再排先易後難，幾乎沒贏過隨機順序
表列：清單三｜帳算到「同樣準確率花多少」｜每個補丁貴 45%～68%，達到同樣準確率卻花得少很多
表列：清單四｜小題庫的分數打折看｜TB2 測試集只有 40 題，一題就佔 2.5%
表列：清單五｜自動接受更新，不等於可以上線｜論文自己說：自動接受或晉升一個更新，本身不構成上線核准
引用：c1, c5, c7, c8, activesaddler-cost-per-patch-vs-accuracy:c1, c14, activesaddler-cost-per-patch-vs-accuracy:c11｜帶出限定條件：c1#1, activesaddler-cost-per-patch-vs-accuracy:c1#1

### 第 3 張
版型：context
小標籤：拆成兩件事
主標：自動修外殼，
拆成怎麼修與練哪題
補充：外殼是包在模型外面的 Prompt、工具介面與控制邏輯。論文把自動優化它拆成兩個模組，只研究第二個。
表列：藍一｜怎麼修：外殼優化器｜拿到執行紀錄後怎麼更新外殼；這裡固定用 AutoSaddler，負責診斷失敗、產生候選補丁、驗收
表列：好一｜練哪題：課程策略｜每一輪該跑哪一批訓練集的題目；ActiveSaddler 只換掉這一層
表列：紫一｜加了三個零件｜失敗模式抽取器、優先排序器、探索控制器：把失敗整理成弱點、排優先、決定修舊還是探新
表列：註一｜預算怎麼算｜rollout＝讓 Agent 把一道任務從頭跑完一次；每輪最多跑 3 道題，跑到 rollout 預算用完，再依驗證集選出最終外殼
表列：所以呢｜兩邊比的是同一個優化器、同樣多的 rollout。
引用：c2, c3, c4, activesaddler-cost-per-patch-vs-accuracy:c2, activesaddler-cost-per-patch-vs-accuracy:c3

### 第 4 張
版型：table
小標籤：固定排程
主標：題目順序寫死，
有限預算會漏財兩次
補充：論文指出，固定排程在 rollout 預算有限時特別貴。
表列：壞一｜第一次漏財：該修的沒修完｜還沒修好就換題，已經修好的卻還在佔預算；很多外殼缺陷需要回頭再修一次
表列：壞二｜第二次漏財：看不見何時該轉向｜何時該回頭修已知失敗、何時該去跑沒見過的題目找新弱點，寫死的排程沒辦法跟著調
表列：註一｜為什麼不能照搬傳統課程學習｜題目跑之前不會告訴你暴露哪個弱點；某題重跑過關，也可能只是運氣好
表列：所以呢｜練哪題要跟著外殼一起變，不能事先排好。
引用：c5, c6

### 第 5 張
版型：table
小標籤：主成績
主標：只換選題，比隨機順序
多 4.4% 與 7.5%
補充：測試集 Pass@1（一次就答對的比例）。同一個優化器、同一份 rollout 預算，中線是固定隨機順序：GAIA2 55.4%、TB2 72.5%。
表列：軸｜← 輸給隨機順序｜贏過隨機順序 →
表列：組一｜GAIA2：模擬手機環境的通用助理，300 題來自沒看過的環境
表列：條右一｜先易後難（兩種排法）｜55.9%、55.7%｜+0.5%、+0.3%
表列：條右二｜ActiveSaddler｜59.8%｜+4.4%
表列：組二｜TB2：真實命令列任務，測試集只有 40 題
表列：條左一｜先易後難（按類別排序）｜70.8%｜−1.7%
表列：條右三｜ActiveSaddler｜80.0%｜+7.5%
表列：所以呢｜事先量好的難度，外殼一演化就過時了；先易後難幾乎贏不了隨機順序。
圖註：TB2 測試集一題就佔 2.5%。
引用：c1, c7, c8, c12, c13｜帶出限定條件：c1#1, c7#1, c12#1

### 第 6 張
版型：table
小標籤：再驗證
主標：再跑一次、換個優化器，
領先還在
補充：再跑一次獨立優化、換一個優化器、對比人工外殼。
表列：好一｜61.6%｜GAIA2 再做一次獨立優化｜兩次都在每個測試環境贏過所有固定順序基線，第二次領先 5.0% 到 5.7%
表列：好二｜+3.0%｜同一套選題接到另一個優化器 GEPA｜GAIA2 平均 54.2% → 57.2%，多跑幾次的波動（標準差）2.2 → 0.4
表列：藍一｜80.0%｜TB2 上對比人工打造的外殼｜KRAFTON AI 與 Ludo Robotics 的 Terminus-KIRA 是 69.2%
表列：所以呢｜這支持：訓練端的動態選題，可以獨立於優化器，當成另一個改進維度。
圖註：前兩項只在 GAIA2 上做；TB2 沒有第二次。
引用：c10, c11, c12｜帶出限定條件：c10#1, c11#1, c12#1

### 第 7 張
版型：table
小標籤：算帳
主標：每個補丁變貴，
練到 58.5% 卻少花很多
補充：ActiveSaddler 每個補丁的優化器費用比原版貴：GAIA2 是 11.44 對 7.87 美元、TB2 是 11.37 對 6.77 美元。可是 GAIA2 練到 58.5% 驗證集準確率，兩端費用加總如下。
表列：條好一｜ActiveSaddler｜動態選題｜298 美元
表列：條二｜先易後難・按類別排序｜事先量好難度｜673 美元
表列：條壞一｜AutoSaddler｜固定隨機順序｜1,360 美元
表列：所以呢｜貴在調度、省在執行：多出來的調度費，把昂貴的任務執行導向更有用的題目。
圖註：另一種先易後難（按題目排序）花 1,698 美元，也沒超過 56.9%。
引用：activesaddler-cost-per-patch-vs-accuracy:c1, activesaddler-cost-per-patch-vs-accuracy:c4, activesaddler-cost-per-patch-vs-accuracy:c8, activesaddler-cost-per-patch-vs-accuracy:c10, activesaddler-cost-per-patch-vs-accuracy:c2｜帶出限定條件：activesaddler-cost-per-patch-vs-accuracy:c1#1, activesaddler-cost-per-patch-vs-accuracy:c10#1

### 第 8 張
版型：table
小標籤：冷靜濾鏡
主標：這些數字，
先打四個折扣
補充：結果有實驗支撐，但有前提。
表列：濾鏡一｜TB2 樣本小｜測試集只有 40 題，一題就佔 2.5%；可信度主要建立在 300 題的 GAIA2
表列：濾鏡二｜省的是「到同樣準確率」的錢｜論文沒有報告整場跑完的總花費，也沒有宣稱整體支出一定下降
表列：濾鏡三｜靠頂規模型｜三個零件都靠 gpt-5.5（xhigh）推理，換輕量或開源模型沒有實驗；程式碼也還沒公開
表列：濾鏡四｜只在基準環境｜沒有偵測 reward hacking 與 specification gaming 的機制
引用：c1, c15, c14, activesaddler-cost-per-patch-vs-accuracy:c1｜帶出限定條件：c1#1, activesaddler-cost-per-patch-vs-accuracy:c1#1

### 第 9 張
版型：takeaway
先問的問題：AI 自動修外殼，只優化修法就夠了嗎？
主標：別只管怎麼修，
也要管練哪題
表列：帶走一｜題目順序跟著外殼變｜ActiveSaddler 只換選題，GAIA2 與 TB2 多 4.4% 與 7.5%
表列：帶走二｜帳算到同樣準確率｜每個補丁貴 45%～68%，GAIA2 練到 58.5% 只要 298 美元，隨機順序要 1,360 美元
表列：帶走三｜自動晉升不等於上線核准｜實驗全在基準環境，上線前另外把關
表列：來源｜來源：ActiveSaddler 論文，同一個優化器、同一份預算的對照實驗
表列：連結｜完整拆解：datasciocean.com/paper-intro/active-saddler
表列：收藏標題｜收藏起來，排題目順序前照第 2 張五點走
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, activesaddler-cost-per-patch-vs-accuracy:c1, activesaddler-cost-per-patch-vs-accuracy:c8, c14｜帶出限定條件：c1#1, activesaddler-cost-per-patch-vs-accuracy:c1#1

## Threads 串文

### 正文
讓 AI 自動修 Agent 外殼，多數討論都在比「怎麼修」。ActiveSaddler 這篇論文只換掉「每輪挑哪幾題來練」。

GAIA2 驗證集練到 58.5%：ActiveSaddler 花 298 美元，固定隨機順序的 AutoSaddler 要 1,360 美元，約 4.6 倍。

它每個補丁反而貴 45%～68%，因為每輪多跑幾個 LLM Session，把失敗整理成弱點、排優先、決定修舊還是探新。多出來的調度費，把昂貴的任務執行導向更有用的優化目標。

花 5 次全量評估排出的「先易後難」課程，幾乎沒贏過隨機順序。外殼一演化，事先量好的難度就過時了。

你們自動調 Prompt 或外殼時，題目順序是寫死的嗎？
引用：c1, c7, c8, activesaddler-cost-per-patch-vs-accuracy:c1, activesaddler-cost-per-patch-vs-accuracy:c2, activesaddler-cost-per-patch-vs-accuracy:c4, activesaddler-cost-per-patch-vs-accuracy:c8, activesaddler-cost-per-patch-vs-accuracy:c10

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：ActiveSaddler 只換掉選題，同一個優化器、同一份預算下，GAIA2 與 TB2 測試集分別多 4.4% 與 7.5%；每個補丁變貴，練到同樣準確率卻花得少很多。

冷靜看：TB2 測試集只有 40 題，一題就佔 2.5%；論文證明的是「達到同樣準確率花得更少」，沒有報告整場總花費；三個零件都靠 gpt-5.5（xhigh），程式碼還沒公開。

完整拆解：datasciocean.com/paper-intro/active-saddler
同系列：Agent 重跑過關，不代表弱點修好了（尚未發布）
同系列：該回頭修舊 bug，還是去找新 bug？（尚未發布）
引用：c1, c15, activesaddler-cost-per-patch-vs-accuracy:c1

## IG caption

ActiveSaddler 只換 Agent 練習題順序，GAIA2 同準確率隨機排要花 4.6 倍

・優化前清單：讓 AI 自動修 Agent 外殼前，先對這五點（存起來，排題目順序之前逐項對一下）
・固定排程：題目順序寫死，有限預算會漏財兩次
・主成績：只換選題，比隨機順序，多 4.4% 與 7.5%（測試集 Pass@1（一次就答對的比例））
・再驗證：再跑一次、換個優化器，領先還在（再跑一次獨立優化、換一個優化器、對比人工外殼）
・算帳：每個補丁變貴，練到 58.5% 卻少花很多
・冷靜濾鏡：這些數字，先打四個折扣（結果有實驗支撐，但有前提）

先收藏，排題目順序前照第 2 張五點對一下 📌
你們自動調外殼時，題目順序是寫死的嗎？留言聊聊 👇
完整拆解：ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題

#AgentHarness #AIAgent #PromptOptimization #LLMOps #AI工程師

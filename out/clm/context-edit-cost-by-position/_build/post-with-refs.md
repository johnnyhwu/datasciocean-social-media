# 貼文：context-edit-cost-by-position（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：改 agent 的 context 開頭，
成本是只追加的 7.7 倍
補充：伺服器只沿用「開頭完全相同」的那段快取，改得越前面，後面要重算的越多。
表列：圖標題｜論文附錄的例子：同一輪的計算量（10^14 FLOPs）
表列：條一｜只追加｜可沿用 18,000 tokens｜1.41
表列：條二｜改中間｜可沿用 10,000 tokens｜5.74
表列：條三｜改開頭｜可沿用 0 tokens｜10.81
表列：註｜長度是論文為說明而選，不是實測；成本是公式算的理論值
表列：結論｜改開頭 ＝ 只追加的 7.7 倍
引用：c7, c3, c1｜帶出限定條件：c7#1, c7#2

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：把 context 變成一個檔案，讓模型自己改｜細節：過去總有一件事鎖在人手裡；CLM 讓模型用 Bash 改 context，留、存檔、壓、刪、原地改自己選
系列第 2 則：改 context 越前面越貴；只獎勵便宜，模型會直接放棄｜細節：成本幾乎看要重算多少 token；教模型省錢，只能在答對的軌跡之間比成本（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：為什麼
主標：C 一個字都沒改，
也得重算一次
補充：模型讀過的內容，伺服器會先算好存起來（KV cache），下一輪 prompt 開頭一樣的部分就直接沿用。
表列：圖例｜沿用快取｜新算｜重算
表列：列原本｜原本的 context｜A｜B｜C
表列：列追加｜只在後面追加｜A、B、C 全部沿用，只算新增的部分
表列：列改中間｜把 B 改成 B'｜只有 A 能沿用，B' 和 C 都要重算
表列：原理｜原理：每個 token 的 KV 快取取決於它前面所有 token，所以只能沿用開頭完全相同的那段。
圖註：這是為了說明編的例子：context 是 [A B C]。
引用：c2, c3, c4, c5

### 第 4 張
版型：table
小標籤：成本怎麼算
主標：改得越前面，
要重算的 token 越多
補充：論文用一條公式估算伺服器實際要做的計算量。封面的 7.7 倍是論文算的；這裡用一個編的例子看直覺：同樣改 20,000 tokens 的 context 裡的一處。
表列：公式｜成本 ＝ 沒對上快取那段的重新 prefill（重讀）＋ 生成新 token 的 decode
表列：圖例｜沿用快取｜要重算｜改動的位置
表列：情境一｜改在第 18,000 個 token 附近｜重算約 2,000 個｜18000
表列：情境二｜改在第 2,000 個 token 附近｜重算約 18,000 個｜2000
表列：倍數｜差 9 倍
表列：為什麼｜為什麼幾乎只看 token 數：附錄例子裡換算下來，每個 token 不論 context 多長，固定要付的處理成本約佔 86%；隨長度增長的 attention 只佔約 14%。
圖註：假設成本與重算 token 數成正比。
引用：c1, c2, c6, c8, c9｜帶出限定條件：c1#2, c8#1

### 第 5 張
版型：table
小標籤：怎麼排
主標：穩定的放前面，常改的放最後
補充：context 由前到後，依變動頻率排列。這條規則不限於 CLM，你自己的 agent 只要會改歷史就適用。
表列：層一｜system prompt、長期有效的筆記｜穩定
表列：層二｜已定案的摘要｜較少變動
表列：層三｜最近幾輪｜常變動
表列：箭頭｜越後面越常改
表列：招一｜要壓縮就集中做一次｜別在中間反覆小改
表列：招二｜刪在尾端，別刪在開頭｜同樣刪 8,000 tokens，成本差好幾倍
引用：c10, c11

### 第 6 張
版型：table
小標籤：教模型省錢
主標：對全部軌跡獎勵便宜，
直接放棄最便宜
補充：論文用 RL 教模型編輯 context：同一題讓模型完整跑好幾次，每一次叫一條軌跡，再依結果加減分。效率加減分＝比平均便宜就加分、比平均貴就扣分。
表列：左標｜對全部軌跡比成本｜平均成本 1.625，只列答錯那條的分數
表列：欄名｜成本與對錯｜效率加減分
表列：左軌跡一｜0.5｜錯｜+0.69
表列：左軌跡二｜2.0｜對｜—
表列：左軌跡三｜1.0｜對｜—
表列：左軌跡四｜3.0｜對｜—
表列：右標｜只在答對的軌跡之間比｜答對的平均成本 2.0
表列：右軌跡一｜0.5｜錯｜0，不參與
表列：右軌跡二｜2.0｜對｜＝平均
表列：右軌跡三｜1.0｜對｜+0.5
表列：右軌跡四｜3.0｜對｜−0.5
表列：左結果｜答錯的那條成本最低，對全部比成本時拿到約 +0.69：失敗反而被獎勵。
表列：所以呢｜先分對錯，再只在答對的軌跡之間比成本，論文叫它 success-gated。效率項只是排序用的小項：0.25 ×（±0.5）＝ ±0.125，遠小於對錯造成的差距。
圖註：這是為了說明編的例子：同一題抽 4 條軌跡。
引用：success-gated-efficiency-advantage:c1, success-gated-efficiency-advantage:c2, success-gated-efficiency-advantage:c3, success-gated-efficiency-advantage:c7, success-gated-efficiency-advantage:c8, success-gated-efficiency-advantage:c9, success-gated-efficiency-advantage:c4

### 第 7 張
版型：table
小標籤：訓練結果
主標：準確率打平，
CLM 每題成本低 38.8%
補充：論文用 RL 訓練 Qwen3.5-9B，對照組 Summary 的 context 滿了就把歷史整段換成摘要。
表列：圖例｜綠＝CLM，紅＝Summary（摘要對照組）
表列：圖一｜準確率（%）
表列：準確率一｜訓練前｜28.8｜34.7
表列：準確率二｜訓練後｜42.5｜42.1
表列：圖二｜訓練後每題計算量（PFLOPs，越低越省）
表列：成本一｜訓練後｜1.34｜2.19
表列：所以呢｜訓練後準確率只多 0.4 點，等於打平；差別在成本。論文摘要的「提升 47.6%」是相對自己訓練前（42.5 除以 28.8），絕對提升 13.7 點。
圖註：BrowseComp-Plus 上評估；RL checkpoint 由保留的驗證集挑選。
引用：success-gated-efficiency-advantage:c13, success-gated-efficiency-advantage:c14, success-gated-efficiency-advantage:c16｜帶出限定條件：success-gated-efficiency-advantage:c14#3

### 第 8 張
版型：table
小標籤：冷靜看
主標：省下的 38.8%，要打幾個折？
補充：成本數字有三個地方要先打折。
表列：濾鏡一標籤｜獎勵不同
表列：濾鏡一標題｜兩邊不是同一套獎勵
表列：濾鏡一內文｜CLM 另加效率獎勵與格式懲罰，Summary 只用任務獎勵，1.34 對 2.19 可能不是同條件比較。Summary 也同樣被訓練變強：證明的是「CLM 可以被訓練」。
表列：濾鏡二標籤｜理論值
表列：濾鏡二標題｜FLOPs 是公式算的，不是帳單
表列：濾鏡二內文｜「少 X% FLOPs」是公式算的理論值，不是實測延遲或帳單；公式把 prefill 和 decode 的 token 當成同價。一般來說 decode 逐字生成慢得多，這是一般知識，不是論文內容。
表列：濾鏡三標籤｜沒講清楚
表列：濾鏡三標題｜省錢可能來自少做事
表列：濾鏡三內文｜效率分數怎麼落到每個 step，論文沒講清楚。若分給整條軌跡的所有 token，模型可能靠「少做事、早收工」降成本，而不是學會更好的 context 管理。
表列：評價｜以上是一般伺服器的情況。論文另提出伺服器端做法 SCR：改了中間內容，仍重用後面留下來的快取。
引用：c1, c12, success-gated-efficiency-advantage:c12, success-gated-efficiency-advantage:c14, success-gated-efficiency-advantage:c17｜帶出限定條件：c1#1, c1#4, success-gated-efficiency-advantage:c14#1, success-gated-efficiency-advantage:c14#2, success-gated-efficiency-advantage:c12#1, success-gated-efficiency-advantage:c17#1, c1#3, c4#1, c10#1, c10#2, c11#1, c11#2, success-gated-efficiency-advantage:c16#1, success-gated-efficiency-advantage:c16#2

### 第 9 張
版型：takeaway
先問的問題：你的 agent 每一輪都在改 context 的哪裡？
主標：改 context 之前，
先問這 3 題
表列：帶走一｜這次改動在 context 的哪一段？｜盡量改在後面：附錄例子裡，改開頭是只追加的 7.7 倍
表列：帶走二｜這段內容多久改一次？｜常改的放最後；要壓縮，一次做完
表列：帶走三｜獎勵裡有兩個目標嗎？｜次要目標要設門檻或排序，不能直接加總：先分對錯，再比成本
表列：來源｜來源：Context Language Models 論文提出的 CLM
表列：連結｜完整拆解：datasciocean.com/paper-intro/context-language-models
表列：收藏標題｜下次設計 agent 的 context，先拿這 3 題對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c7, c11, c13, success-gated-efficiency-advantage:c1, success-gated-efficiency-advantage:c10｜帶出限定條件：c13#1, c13#2

## Threads 串文

### 正文
改 context，位置決定要重算多少。

伺服器只會沿用「開頭完全相同」的那段快取。
從第一個不同的 token 起，後面全部重算，
即使後面一個字都沒變。

論文附錄的例子裡，同一輪改開頭的計算量，
是只在後面追加的 7.7 倍。

所以自己做 agent 時，改 context 盡量改在後面；
要壓縮就集中做一次，別在中間反覆小改，
每一次小改都會讓後面整段重算。

同一篇論文用 RL 教模型省錢時，處理了另一個問題：
只獎勵便宜，最便宜的做法是直接放棄。
解法是先分對錯，再只在答對的軌跡之間比成本。

你的 agent 會改 context 的開頭嗎？還是只在後面追加？
引用：c1, c3, c4, c7, c11, c13, success-gated-efficiency-advantage:c1｜帶出限定條件：c11#1, c11#2, c13#1, c13#2

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：改 context 盡量改在後面；獎勵裡有兩個目標，次要的那個要設門檻，不能直接加總。

IG 上沒放的細節：

RL 實驗在 BrowseComp-Plus 上，效率項權重 0.25；
答對的軌跡少於 2 條時，效率項整個歸零，難題上效率訊號幾乎不存在。

7.7 倍來自論文為說明而選的長度，不是實測。

完整拆解：datasciocean.com/paper-intro/context-language-models
同系列：把 context 變成一個檔案，讓模型自己改
https://www.threads.com/@datasciocean/post/DheY-HYGe4_
同系列：論文說高 11.4%，換成絕對值約 6 點（尚未發布）
引用：c13, c7, success-gated-efficiency-advantage:c10, success-gated-efficiency-advantage:c11, success-gated-efficiency-advantage:c13

### 第二波連結卡（輪播發布 24～48 小時後另發的獨立貼文，讀者不一定看過輪播）
想讓 agent 又準又省，最直覺的做法是把成本加進評分：越便宜，分數越高。
但這樣算，答錯的那次可能反而拿到最多加分。

假設同一題讓 agent 跑 4 次：
・答對 3 次，成本 1.0、2.0、3.0
・答錯 1 次，成本 0.5

4 次一起比，平均成本是 1.625。答錯那次比平均便宜最多，效率分數最高。
只在答對的 3 次之間比，平均是 2.0。1.0 那次加分，3.0 那次扣分，答錯那次不參與。

Context Language Models 論文用 RL 訓練模型整理自己的 context，就是先分對錯，再只在答對的之間比成本（理論計算量，不是帳單）。

調自己的 agent 也一樣：準確率加延遲、品質加成本，次要目標要設門檻或排序，別直接加總。

副作用是，答對不到 2 次時，效率分數整個歸零。題目很難、成功率低時，幾乎沒有「省一點」的訊號。

論文有一點沒講清楚：效率分數是分給全程所有 token，還是只給整理 context 的 token？
若是前者，模型可能靠「少做事、早收工」變便宜，而不是更會整理。原文判斷不了，文章把兩種讀法並排比較。
引用：success-gated-efficiency-advantage:c1, success-gated-efficiency-advantage:c2, success-gated-efficiency-advantage:c3, success-gated-efficiency-advantage:c7, success-gated-efficiency-advantage:c8, success-gated-efficiency-advantage:c9, success-gated-efficiency-advantage:c10, success-gated-efficiency-advantage:c11, success-gated-efficiency-advantage:c12｜帶出限定條件：success-gated-efficiency-advantage:c12#1

## IG caption

改 agent 的 context 為什麼越前面越貴：KV cache 與 RL 省成本 👇

・成本怎麼算：改得越前面，要重算的 token 越多（論文用一條公式估算伺服器實際要做的計算量）
・怎麼排：穩定的放前面，常改的放最後（context 由前到後，依變動頻率排列）
・教模型省錢：對全部軌跡獎勵便宜，直接放棄最便宜
・訓練結果：準確率打平，CLM 每題成本低 38.8%
・冷靜看：省下的 38.8%，要打幾個折？（成本數字有三個地方要先打折）

先收藏，下次設計 agent 的 context 時拿來對一下 📌
你的 agent 會改 context 的開頭嗎？還是只在後面追加？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/context-language-models

#ContextManagement #ContextEngineering #AIAgent #LLM #AI工程師

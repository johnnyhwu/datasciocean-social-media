# 貼文：taste-privileged-teacher-distillation（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：AI 的品味能訓練嗎？
選對率 30.0% → 47.9%
補充：從 agent 跑過的軌跡裡挖出決策岔路口，讓偷看過答案的老師，教同一個模型在岔路口做選擇。
表列：老師標題｜老師：多看到答案
表列：老師輸入｜題目＋這個岔路口正確的做法
表列：箭頭｜學老師的推理
表列：學生標題｜學生：只看題目
表列：學生輸入｜跟考試時看到的一模一樣
表列：之前｜基礎模型｜30.0%
表列：之後｜學生｜47.9%
表列：數字註｜選對＝兩個候選二選一；A、B 兩種順序都答對才算對
引用：c1, c3, c11, c15

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：永遠只選 A 的 AI，憑什麼二選一拿 50%？｜細節：二選一要對調順序考兩次，兩次都對才算對；亂猜的基準線是 25%
系列第 2 則：最強的 AI，選對方向只有 59.7%｜細節：用 agent 自己跑過的軌跡出題；決定性的證據出現得越晚，模型越答不準
系列第 3 則：AI 的品味能訓練嗎？先問岔路口是誰找的｜細節：偷看過答案的老師教學生，選對率 30.0% 升到 47.9%；但還不能直接用在新任務（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：做法
主標：同一個模型當老師和學生，
差別只在輸入
補充：這種老師教學生的訓練叫蒸餾。老師和學生都是 Qwen3.6-27B；老師的輸入多了正確答案。學生學的是老師寫出的推理，不只是 A 或 B。
表列：步驟一｜老師看過正確的做法，寫出解題推理
表列：步驟二｜學生只看題目，在老師寫的推理上，逐個 token 學老師的猜法（forward KL）
表列：步驟三｜學生自己寫推理，只在最後選擇的位置，對標準答案校準
表列：為什麼｜論文的理由：只用標籤微調，模型會背答案而沒有學到判斷。論文沒有附「只學標籤」的對照實驗。
圖註：on-policy 蒸餾的標準做法是在學生取樣上算 KL，論文刻意不照做
引用：c3, c5, c6, c7, c9, forward-kl-truncation-teacher-topk:c5｜帶出限定條件：c5#1, c7#1

### 第 4 張
版型：table
小標籤：成績單
主標：沒見過的工程題，
選對率 30.0% → 47.9%
補充：390 道工程題依任務切成兩份，在一份上訓練、另一份上測試；學生考的都是訓練時沒見過的任務。
表列：圖例一｜基礎模型 Qwen3.6-27B
表列：圖例二｜學生
表列：組一｜嚴格準確率：兩種順序都答對｜30.0%｜47.9%
表列：組二｜平均準確率：兩種順序各算一次｜42.7%｜62.4%
表列：所以呢｜放進工程題排名：和 GLM-5.2 的 47.9% 相當，高於 Claude Opus 5 的 46.7%，低於 GPT-5.6 Sol 的 56.9%。
圖註：這一張與下一張的數字，目前只能當方向性的訊號
引用：c4, c11, c14, c3｜帶出限定條件：c11#2, c14#1, taste-advice-deployment-gap:c9#1

### 第 5 張
版型：table
小標籤：幫別人做
主標：學生給建議，
另一個 agent 成功率 14.6% → 33.7%
補充：學生不親自寫程式，只在每個岔路口給一則建議；另一個固定的 agent 讀完建議，再去做 41 個沒見過的任務。
表列：圖例｜SWE-bench Pro 任務成功率
表列：橫條一｜沒有建議｜14.6%
表列：橫條二｜學生選的建議｜33.7%
表列：橫條三｜上限：每個岔路口都給正確候選｜39.0%
表列：所以呢｜學生在 98 個岔路口選對 77 個（78.6%）；成功率提升約達上限的 78%（19.1 / 24.4）。
引用：taste-advice-deployment-gap:c3, taste-advice-deployment-gap:c6, taste-advice-deployment-gap:c7｜帶出限定條件：taste-advice-deployment-gap:c6#3

### 第 6 張
版型：table
小標籤：反轉
主標：但岔路口和候選，
是事先從舊執行挖出來的
補充：建議在新的一次執行開始前就準備好了。這個實驗測的是「有了現成的候選對，建議有沒有用」，不是 agent 遇到新任務時自己判斷。
表列：步驟一｜偵測「現在是不是岔路口」｜沒測
表列：步驟二｜自己列出兩個措辭平行的候選｜沒測
表列：步驟三｜對寫好的 A/B 題做選擇｜有測：47.9%
表列：步驟四｜把選擇寫成建議交給 executor｜有測：33.7%
表列：所以呢｜新任務沒有舊執行，前兩步要由 agent 自己完成。下次看到「建議讓成功率大增」，先問：岔路口是誰找出來的？
引用：taste-advice-deployment-gap:c1, taste-advice-deployment-gap:c6, taste-advice-deployment-gap:c8, taste-advice-deployment-gap:c9, taste-advice-deployment-gap:c13｜帶出限定條件：taste-advice-deployment-gap:c1#1, taste-advice-deployment-gap:c6#1, taste-advice-deployment-gap:c7#1

### 第 7 張
版型：table
小標籤：工程彩蛋
主標：做 forward KL 蒸餾，
截斷詞表要留老師的前 K 名
補充：詞表太大，蒸餾時只留前 K 名 token，其餘併成一格「其他」。forward KL 每一項都乘上老師的機率；論文留的卻是學生的前 100 名。
表列：圖例｜同一個例子算出的 KL
表列：橫條一｜只留學生的前 2 名＋「其他」｜0.58
表列：橫條二｜留老師的前 3 名＝完整 KL｜2.10
表列：所以呢｜低估了 3.6 倍，梯度也指向整個「其他」。下面的規則是 blog 的判斷，論文沒有對照實驗。
表列：規則一｜forward KL｜保留老師的前 K 名
表列：規則二｜reverse KL｜保留學生的前 K 名
表列：規則三｜不確定｜兩邊前 K 名的聯集，再加一格「其他」
圖註：例子是 blog 自編的：學生給甲、乙、丁 0.5、0.3、0.01，老師給 0.2、0.1、0.6
引用：forward-kl-truncation-teacher-topk:c3, forward-kl-truncation-teacher-topk:c5, forward-kl-truncation-teacher-topk:c7, forward-kl-truncation-teacher-topk:c9

### 第 8 張
版型：table
小標籤：冷靜看
主標：看這些數字之前，
先知道 3 件事
表列：濾鏡一標題｜校準直接用了標準答案
表列：濾鏡一內文｜這一步正文沒提、只在附錄寫到；為什麼需要校準論文沒解釋，也沒報告校準前後的準確率差異。
表列：濾鏡二標題｜推理裡的轉述擋不到
表列：濾鏡二內文｜論文只擋了答案欄位；老師可以用自己的話轉述正確做法。學生學到多少真判斷，要看沒見過的那份題目。
表列：濾鏡三標題｜只挑了有岔路口的任務
表列：濾鏡三內文｜端到端的 41 個任務，都是「至少挖出一個岔路口」的任務，等於只挑了確實有決策分歧的任務。
引用：c1, c9, c10, c11, taste-advice-deployment-gap:c6, taste-advice-deployment-gap:c11｜帶出限定條件：c1#1, c9#1, c10#1, c11#1, c11#3, taste-advice-deployment-gap:c6#2

### 第 9 張
版型：takeaway
先問的問題：AI 的決策品味，能訓練出來嗎？
主標：方向可行，還沒證明能部署
表列：帶走一｜偷看答案的老師，教得動學生｜沒見過的工程題，選對率 30.0% → 47.9%
表列：帶走二｜建議幫得上別人，但岔路口是現成的｜executor 成功率 14.6% → 33.7%，岔路口事先挖好
表列：帶走三｜forward KL 截斷，留老師的前 K 名｜以老師的機率加權；blog 的判斷，論文沒有對照實驗
表列：來源｜論文：The Tasteful Agent（Wenbo Pan 等，2026；書目另查 arXiv）
表列：連結｜完整拆解：datasciocean.com/paper-intro/tasteful-agent
表列：收藏標題｜做蒸餾或 agent 建議前，先收藏這篇
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 論文
引用：c1, c11, c15, taste-advice-deployment-gap:c1, taste-advice-deployment-gap:c6, forward-kl-truncation-teacher-topk:c3, forward-kl-truncation-teacher-topk:c9

## Threads 串文

### 正文
長任務做到一半該走哪個方向，這種決策品味能不能訓練？

The Tasteful Agent 的做法：同一個模型 Qwen3.6-27B 當老師和學生，差別只在輸入。
老師多看到這個岔路口正確的做法，寫出解題推理；學生只看題目，用 forward KL 學老師在每個位置的猜法。

在學生沒見過的工程題上，嚴格準確率從 30.0% 升到 47.9%。
再把學生的選擇寫成建議交給另一個 agent，41 個沒見過的任務成功率從 14.6% 升到 33.7%。

但岔路口和兩個候選，是事先從同一任務的舊執行挖出來的。
新任務沒有舊執行，「現在是不是岔路口」「兩個候選是什麼」都要 agent 自己來，這兩步論文沒測。

還有一個工程細節：forward KL 以老師的機率加權，我的判斷是截斷詞表時該留老師的前 K 名（論文沒有對照實驗）；論文留的是學生的前 100 名。

你們做蒸餾時，截斷詞表留的是誰的前 K 名？
引用：c1, c3, c6, c11, taste-advice-deployment-gap:c1, taste-advice-deployment-gap:c6, taste-advice-deployment-gap:c9, forward-kl-truncation-teacher-topk:c3, forward-kl-truncation-teacher-topk:c5

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：The Tasteful Agent 顯示「把看過結果的判斷內化」是可行的方向，但還沒有證明能部署在新任務上。

要注意三件事：
1. 校準這一步直接用了標準答案，正文沒提、只在附錄寫到。
2. 41 個任務都是至少挖出一個岔路口的任務。
3. 這兩個訓練實驗的數字，目前只能當方向性的訊號。

論文：The Tasteful Agent（Wenbo Pan 等，2026；書目另查 arXiv，非卡上資訊）
完整拆解：datasciocean.com/paper-intro/tasteful-agent
同系列：永遠只選 A 的 AI，憑什麼二選一拿 50%？（尚未發布）
同系列：最強的 AI，選對方向只有 59.7%（尚未發布）
引用：c1, c9, c15, taste-advice-deployment-gap:c6, taste-advice-deployment-gap:c11

## IG caption

偷看答案的老師教學生，選對率 30.0% 升到 47.9%？The Tasteful Agent

・成績單：沒見過的工程題，選對率 30.0% → 47.9%
・幫別人做：學生給建議，另一個 agent 成功率 14.6% → 33.7%（學生不親自寫程式，只在每個岔路口給一則建議）
・反轉：但岔路口和候選，是事先從舊執行挖出來的（建議在新的一次執行開始前就準備好了）
・工程彩蛋：做 forward KL 蒸餾，截斷詞表要留老師的前 K 名
・冷靜看：看這些數字之前，先知道 3 件事

圖片來源：第 4 張（圖 7）、第 5 張（圖 7）改繪自原始論文的圖表

先收藏，下次做蒸餾或給 agent 建議時拿出來對一下 📌
你們做蒸餾時，截斷詞表留的是誰的前 K 名？留言聊聊 👇
完整拆解：The Tasteful Agent 解析：用 agent 跑過的軌跡，量測並訓練 AI 的決策品味

#TastefulAgent #AIAgent #知識蒸餾 #LLM #AI工程師

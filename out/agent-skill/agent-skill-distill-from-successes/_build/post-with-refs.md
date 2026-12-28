# 貼文：agent-skill-distill-from-successes（zh-TW）

## IG 輪播（共 9 張）

### 第 1 張
版型：cover
主標：只拿失敗案例寫 Skill，
還不如不寫
補充：把 AI Agent 的執行紀錄整理成 SKILL.md，讓它下次照著做。只放失敗紀錄，成功率反而比什麼經驗都不給還低。
表列：左標題｜只用失敗紀錄
表列：左大字｜0 / 6 格
表列：左單位｜贏過「空手上場」
表列：左說明一｜成功率平均還低約 7%
表列：右標題｜以成功紀錄為主
表列：右大字｜12 / 12 格
表列：右單位｜贏過「空手上場」
表列：右說明一｜5 筆紀錄裡，有 4 或 5 筆成功
表列：底註｜空手上場＝什麼經驗都不給。一格＝一種 Agent 在一套測試上的比較。
引用：c1, c2, c3, c4, c5

### 第 2 張
版型：context
小標籤：實測對照
主標：混進 1 筆失敗照樣贏，
5 筆全失敗就全輸
補充：論文把 Agent 過去的 5 筆執行紀錄，整理成一份 SKILL.md，再和空手上場比成功率。每一列有兩種 Agent、三套測試，共 6 格。
表列：格好一｜5 筆全成功｜來源全是成功紀錄｜6 格全贏
表列：格好二｜4 成功、1 失敗｜來源以成功為主｜6 格全贏
表列：格壞一｜5 筆全失敗｜來源沒有成功紀錄｜6 格全輸，平均低約 7%
表列：所以呢｜只知道哪些路不通，拼不出一條走得通的路。
圖註：空手上場＝什麼經驗都不給。7% 是從論文表格算的簡單平均。
引用：c1, c2, c3, c4, c5, c6

### 第 3 張
版型：table
小標籤：註明成敗
主標：成敗沒註明，
成功率 74.6% 掉到 40.0%
補充：Gemini CLI 上很極端的一個例子。同樣是 3 筆成功加 2 筆失敗的紀錄，差在整理時有沒有說哪筆成功、哪筆失敗。測試用 Terminal-Bench 2.0。
表列：條好一｜有註明｜分得出示範與教訓｜74.6%
表列：條壞一｜沒註明｜錯的做法也可能被寫成步驟｜40.0%
表列：滿格｜滿格 100%：任務成功率
表列：點陣｜24 / 30｜混了失敗紀錄的五種比例，合起來 30 格，有 24 格是註明的比較好
表列：所以呢｜整理前先註明每筆成敗。單格別太當真：Gemini CLI 在 Terminal-Bench-Pro 上，有三格是沒註明的反而高。
引用：c3, c7, c8, c9｜帶出限定條件：c7#1

### 第 4 張
版型：table
小標籤：原料從哪來
主標：沒跑過就先寫步驟，
沒贏過什麼都不給
補充：另一個實驗：26 個 Terminal-Bench 2.0 任務，用 Gemini CLI 跑，比較三種做法的成功率。
表列：條好一｜Skill｜從執行紀錄整理出來｜79.2%
表列：條二｜空手上場｜什麼經驗都不給｜50.0%
表列：條壞一｜短計畫｜只看任務說明，先寫 3 到 5 步｜47.7%
表列：滿格｜滿格 100%：任務成功率
表列：所以呢｜先讓 Agent 真的跑過，再整理步驟。沒有真實執行經驗的步驟，看起來像 Skill，作用卻差很多。
引用：agent-skill-procedural-anchor:c3, agent-skill-procedural-anchor:c8, agent-skill-procedural-anchor:c9

### 第 5 張
版型：table
小標籤：平均成績
主標：Skill 比空手上場，
平均還不能排除運氣
補充：三種做法兩兩比成功率，共 528 組。圓點是平均差距，色帶是可能的範圍；色帶碰到 0，就還不能排除運氣。
表列：軸｜成功率較低｜差距 0｜成功率較高
表列：距註一｜Skill 比空手上場｜+2.84%｜可能落在 −2.27% 到 +7.95%｜不顯著
表列：距好一｜Skill 比直接附紀錄｜+6.06%｜可能落在 +0.76% 到 +11.36%｜顯著
表列：距註二｜直接附紀錄比空手上場｜−3.22%｜可能落在 −8.14% 到 +2.08%｜不顯著
表列：所以呢｜別只看平均，要看你拿什麼寫。這個平均也算進了全用失敗紀錄做的 Skill，每組又只取一次執行。
圖註：色帶是 95% 信賴區間。直接附紀錄＝不整理成 Skill，把紀錄附進指令。
引用：agent-skill-gain-vs-raw-uncertain:c1, agent-skill-gain-vs-raw-uncertain:c2, agent-skill-gain-vs-raw-uncertain:c4, agent-skill-gain-vs-raw-uncertain:c5, agent-skill-gain-vs-raw-uncertain:c6｜帶出限定條件：agent-skill-gain-vs-raw-uncertain:c1#1, agent-skill-gain-vs-raw-uncertain:c1#2, agent-skill-gain-vs-raw-uncertain:c4#1, agent-skill-gain-vs-raw-uncertain:c5#1, agent-skill-gain-vs-raw-uncertain:c5#2

### 第 6 張
版型：table
小標籤：值不值得寫
主標：換一個 Agent 來跑，
Skill 還是高過空手
補充：把 Codex 產生的 Skill 原封不動搬到 Gemini CLI，從全成功到全失敗，六種來源都試。
表列：條好一｜Skill，表現好的來源｜六種來源裡的高點｜84%
表列：條好二｜Skill，只用失敗紀錄｜六種來源裡的低點｜62%
表列：條二｜空手上場｜Gemini CLI 的基準線｜56%
表列：滿格｜滿格 100%：任務成功率
表列：所以呢｜這裡連只用失敗紀錄的都高過空手，是個例外。Codex 自己跑也看得到優勢：每題跑 5 次，Skill 約 66%，空手約 55%。
圖註：66% 與 55% 是依論文表格加權算的，論文沒有附信賴區間。
引用：agent-skill-gain-vs-raw-uncertain:c1, agent-skill-gain-vs-raw-uncertain:c2, agent-skill-gain-vs-raw-uncertain:c7, agent-skill-gain-vs-raw-uncertain:c8, agent-skill-gain-vs-raw-uncertain:c9｜帶出限定條件：agent-skill-gain-vs-raw-uncertain:c1#1, agent-skill-gain-vs-raw-uncertain:c1#2, agent-skill-gain-vs-raw-uncertain:c7#1, agent-skill-gain-vs-raw-uncertain:c8#1

### 第 7 張
版型：table
小標籤：冷靜看
主標：換成全新任務，
效果還不知道
補充：照抄之前，先看這些前提。
表列：濾鏡一｜測的是重做同一批任務｜從這批任務的紀錄寫出 Skill，再回去跑這批任務，不是換到全新任務
表列：濾鏡二｜只用失敗紀錄，也有例外｜把 Codex 的經驗搬到 Gemini CLI 時，成功率有 62%，仍高於空手的 56%
表列：濾鏡三｜平均成績只測了一組設定｜第 5 張的 528 組比較應該全部來自 Codex 加 GPT-5.3-Codex，不是跨 Agent 的結論
表列：濾鏡四｜太簡單和太難的任務沒放進來｜只留下空手上場時有成有敗的任務
引用：c1, c2, c5, agent-skill-gain-vs-raw-uncertain:c1, agent-skill-gain-vs-raw-uncertain:c4, agent-skill-gain-vs-raw-uncertain:c12｜帶出限定條件：c1#1, c1#2, c5#1, agent-skill-gain-vs-raw-uncertain:c1#1, agent-skill-gain-vs-raw-uncertain:c1#2, agent-skill-gain-vs-raw-uncertain:c4#1

### 第 8 張
版型：table
小標籤：寫法清單
主標：從紀錄寫 Skill，
照這五點做
表列：清單一｜從跑成功的紀錄開始寫｜失敗紀錄當配角，不要只有失敗的
表列：清單二｜每一筆註明成功還是失敗｜分不清示範與教訓，錯的做法也可能被寫成步驟
表列：清單三｜成敗交給測試或自動驗證程式｜不要採信 Agent 自己說的「我做完了」
表列：清單四｜同一個任務，有無 Skill 放在一起比｜除了成敗，也看 Agent 的行為改變在哪裡
表列：清單五｜同時用好幾種 Coding Agent，共用 Skill｜把經驗整理成 Skill，不要互相轉貼對話紀錄
引用：c9, c11, agent-skill-gain-vs-raw-uncertain:c3, agent-skill-gain-vs-raw-uncertain:c10, agent-skill-gain-vs-raw-uncertain:c13

### 第 9 張
版型：takeaway
先問的問題：手上一堆 Agent 執行紀錄，該拿哪些寫 Skill？
主標：先挑跑成功的
表列：帶走一｜以成功紀錄為主，註明成敗｜這樣寫的 Skill，12 格比較全贏過什麼經驗都不給
表列：帶走二｜只有失敗紀錄，先別寫｜6 格比較全輸，成功率平均低約 7%
表列：帶走三｜步驟要從真的跑過的紀錄來｜只看任務說明寫的短計畫 47.7%，沒贏過什麼都不給的 50.0%
表列：來源｜來源：Jiang 等人，Demystifying Agent Skills，arXiv 2608.14036
表列：連結｜完整拆解：datasciocean.com/paper-intro/demystifying-agent-skills
表列：收藏標題｜先收藏，寫 Skill 前對一下第 8 張五點
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c2, c4, c5, c11, agent-skill-procedural-anchor:c8, agent-skill-procedural-anchor:c9｜帶出限定條件：c1#1, c1#2, c5#1

## Threads 串文

### 正文
只拿失敗紀錄寫 Agent Skill，還不如不寫。

有篇論文把 AI Agent 的 5 筆執行紀錄整理成 SKILL.md，再和什麼經驗都不給比成功率。兩種 Agent、三套測試：

以成功紀錄為主：12 組比較全贏
只用失敗紀錄：6 組比較全輸

失敗紀錄只說得出哪些路不通，說不出哪條走得通。

混著用可以，但要註明哪筆成功、哪筆失敗。一個很極端的例子：同一批紀錄，有註明的成功率 74.6%，沒註明只剩 40.0%。

也別跳過實際執行。只看任務說明就先寫 3 到 5 步計畫，成功率 47.7%，沒贏過什麼都不給的 50.0%。

你們的 Skill 是從跑成功的紀錄整理出來的，還是憑印象寫的？
引用：c1, c2, c3, c4, c5, c6, c7, c8, agent-skill-procedural-anchor:c8

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 9 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：寫 Skill 先挑跑成功的紀錄，每一筆註明成敗，由測試判定，不要採信 Agent 自己的回報。

冷靜看三件事：
測的是重做同一批任務，不是全新任務。
只用失敗紀錄也有例外：搬到 Gemini CLI 時 62%，仍高於什麼都不給的 56%。
成功、失敗紀錄做的都算進來平均，Skill 的成功率比什麼都不給只多 2.84%，還不能排除是運氣。

完整拆解：datasciocean.com/paper-intro/demystifying-agent-skills
同系列：SKILL.md 治得好粗心，治不好判斷力（尚未發布）
同系列：Skill 裝到 100 個，選準率掉到約九分之一（尚未發布）
引用：c1, c2, c5, c11, agent-skill-gain-vs-raw-uncertain:c5

## IG caption

只拿失敗紀錄寫 Agent Skill，成功率反而比不寫還低？先看你挑了哪些紀錄 👇

・註明成敗：成敗沒註明，成功率 74.6% 掉到 40.0%（Gemini CLI 上很極端的一個例子）
・原料從哪來：沒跑過就先寫步驟，沒贏過什麼都不給
・平均成績：Skill 比空手上場，平均還不能排除運氣（三種做法兩兩比成功率，共 528 組）
・值不值得寫：換一個 Agent 來跑，Skill 還是高過空手
・冷靜看：換成全新任務，效果還不知道（照抄之前，先看這些前提）
・寫法清單：從紀錄寫 Skill，照這五點做

先收藏，寫 Skill 前對一下第 8 張 📌
你們的 Skill 是從紀錄整理的，還是憑印象寫的？留言聊聊 👇
完整拆解：Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效

#AgentSkills #AIAgent #ClaudeCode #CodingAgent #AI工程師

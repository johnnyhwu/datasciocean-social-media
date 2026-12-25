# 貼文：conway-law-agent-org-chart（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：這個 subagent，
是技術需要，還是組織圖？
補充：先問一句：「如果整個系統只由一個團隊負責，這條邊界還會存在嗎？」不會存在，它就只是組織圖的投影。
表列：左卡標題｜組織圖
表列：左卡團隊｜退貨團隊｜物流團隊｜發票團隊
表列：右卡標題｜agent 架構
表列：右卡元件｜退貨 subagent｜物流 subagent｜發票 subagent
表列：鏡像說明｜一個團隊一個 subagent，邊界照著組織圖切
表列：示意註｜團隊與 subagent 名稱是假設的例子
引用：c1, c6, c8

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：每拆一個 subagent，就多一次會掉細節的傳話｜細節：交接只剩一份摘要，沒寫進去的細節就消失；知識改成按需載入後，很多時候可以折回單一 loop
系列第 2 則：多切一個 agent 之前，先問它是不是組織圖｜細節：只有一個團隊時邊界還在，才有技術理由；要不要折，一次改一件事，讓 eval 逐題比對決定（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：Conway's law
主標：系統會長成
組織的溝通結構
補充：Conway's law 說：設計系統的組織，做出來的系統結構會複製組織自己的溝通結構。Agent 架構變成組織圖的複製品，就是它在 agent 上的表現。
表列：步驟一｜每個團隊只能輕鬆修改自己擁有的部分
表列：步驟二｜跨團隊的介面要協調，成本很高，系統邊界自然落在團隊邊界上
表列：步驟三｜每個團隊只為自己那一塊優化，例如寫只測自己子任務的 eval
表列：結果｜系統邊界依「誰負責什麼」劃分，而不是依技術需求劃分
表列：為什麼特別傷｜Anthropic 認為這放到 agent 上特別傷：一般軟體的團隊邊界會變成 API 邊界，資料還能完整傳過去；agent 的邊界卻是 context 的邊界，每一條團隊邊界都變成一次有損的摘要交接。
圖註：1968 年 Melvin Conway 提出；三步是一般知識加推論，一個合理的解釋
引用：c4, c5, c6, c7, c8, c9｜帶出限定條件：c7#1, c8#1

### 第 4 張
版型：table
小標籤：存起來 · 先問一句
主標：多切一個 agent 之前，
先問這一句
表列：問題｜如果整個系統只由一個團隊負責，這條邊界還會存在嗎？
表列：會存在標題｜會存在：有技術理由，可以留
表列：保留一｜context 塞太多而膨脹，造成可量測的退化
表列：保留二｜需要平行執行、而且各自乾淨的 context
表列：保留三｜agent 選不對工具，或指令互相衝突
表列：不會存在標題｜不會存在：組織圖的投影
表列：不會存在內文｜這條邊界應該改掉
表列：例子｜需要平行、各自乾淨 context 的例子：同時調查幾個互不相關的方向，每個方向都要讀大量文件；混在同一個 context 裡會互相干擾，分給幾個 subagent 各自讀、各自回報比較合適。
圖註：三種保留情況是 Anthropic 列的；調查的例子是假設的
引用：c1, c3, c11, c12｜帶出限定條件：c3#1, c12#1

### 第 5 張
版型：table
小標籤：改組織
主標：團隊不再擁有 agent，
改成貢獻 skill
補充：Anthropic 的做法：團隊還在，只是改成貢獻 skill、tool 或知識庫，不再各自擁有一個 agent。
表列：團隊標題｜各團隊貢獻
表列：團隊內容｜skills｜tools｜知識庫
表列：中央標題｜小型中央團隊
表列：中央內容｜擁有 system prompt 與端到端品質；每個新的 skill、tool、eval 上線前都要經過它審核，而且要刻意保持小
表列：eval分層｜Eval 分兩層：中央團隊維護一套端到端 eval，各團隊上線 skill 時，附上只測該 skill 的小 eval；起步用 10 個人工確認過答案的範例就夠了。
表列：氾濫｜原本 subagent 越拆越多的「氾濫」，很可能換成 skill 的形式重演：Anthropic 的做法是每個團隊指定一位直接負責人，並依使用量與成本資料決定去留，沒人用的 skill 就刪掉。
引用：c13, c14, c15, c16, c17, subagent-fold-eval-gated-migration:c4

### 第 6 張
版型：table
小標籤：怎麼折
主標：要不要折，由分數決定：
一次只改一件事
補充：折，就是把 subagent 收回主 agent、變成單一 loop。Anthropic 的原則：一次只改一件事，每一步都用 eval 確認沒有退步。我把三種做法讀成依序的三個階段：
表列：階段一｜A｜把 subagent 當 tool 呼叫｜不必改寫 subagent 就能先拿到 baseline；但回傳的仍是有損摘要，延遲也還在
表列：階段二｜B｜合併常一起被呼叫的 specialist｜specialist 是負責單一領域的 subagent；如果生產流量裡很大一部分是「1 做完，接著叫 2」，這兩個就是緊密耦合的一對
表列：階段三｜C｜折成 skills 加 tools｜一次一個，有和沒有這個 subagent 各跑一輪 eval，再決定去留
表列：主規則｜主規則：折疊版分數比較差，才保留 subagent。我認為「需要平行且乾淨的 context」是架構需求，分數反映不出來，要另外判斷。
圖註：依序讀法是我的推論：Anthropic 稱 A 為好的第一步，沒明說三選一還是依序
引用：subagent-fold-eval-gated-migration:c1, subagent-fold-eval-gated-migration:c5, subagent-fold-eval-gated-migration:c6, subagent-fold-eval-gated-migration:c7, subagent-fold-eval-gated-migration:c8, subagent-fold-eval-gated-migration:c9, subagent-fold-eval-gated-migration:c10｜帶出限定條件：subagent-fold-eval-gated-migration:c10#1

### 第 7 張
版型：table
小標籤：別只看總分
主標：一樣都過 15 題，
退步卻藏在裡面
補充：假設 eval 共 20 題，折疊前後都通過 15 題；但題號 3、7 從通過變失敗，題號 11、18 從失敗變通過。如果 3、7 是絕對不能錯的流程，總分就把退步藏起來了。
表列：前標題｜折疊前｜通過 15 題
表列：後標題｜折疊後｜通過 15 題
表列：變失敗｜題號 3、7｜通過 → 失敗
表列：變通過｜題號 11、18｜失敗 → 通過
表列：實例｜Anthropic 的實例：一個示範用的客服 agent 把一個 subagent 折進另一個之後，延遲下降了，但一個原本通過的流程壞掉：主 agent 手上已經有查訂單的 tool，就自己回答了，沒有去問物流 specialist 實際的送達日期。這個失誤在兩次執行中只出現一次。
表列：所以呢｜逐題比對，每題多跑幾次；每一條會一起執行的串接、每一條絕對不能違反的規則，都要有題目。
圖註：20 題的例子是假設的
引用：subagent-fold-eval-gated-migration:c13, subagent-fold-eval-gated-migration:c14, subagent-fold-eval-gated-migration:c15, subagent-fold-eval-gated-migration:c16, subagent-fold-eval-gated-migration:c17, subagent-fold-eval-gated-migration:c18｜帶出限定條件：subagent-fold-eval-gated-migration:c14#1, subagent-fold-eval-gated-migration:c16#1

### 第 8 張
版型：takeaway
先問的問題：手上這套多 agent 系統，要不要折？
主標：先問是不是組織圖；
要折，讓 eval 逐題決定
表列：帶走一｜先問那一句｜只由一個團隊負責時這條邊界還在，才有技術理由留
表列：帶走二｜一次只改一件事｜有和沒有這個 subagent 各跑一輪 eval，折疊版分數比較差才保留
表列：帶走三｜別只看總分｜逐題比對、每題多跑幾次，每條串接與絕不能違反的規則都要有題目
表列：來源｜來源：Anthropic 談把多 agent 折回單一 agent loop 的文章
表列：連結｜完整拆解：datasciocean.com/ai-concept/subagent-fold
表列：收藏標題｜下次有人想多切一個 agent，把這篇丟給他
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, subagent-fold-eval-gated-migration:c1, subagent-fold-eval-gated-migration:c8, subagent-fold-eval-gated-migration:c10, subagent-fold-eval-gated-migration:c13, subagent-fold-eval-gated-migration:c17, subagent-fold-eval-gated-migration:c18

## Threads 串文

### 正文
多切一個 agent 之前，先問一句：
「如果整個系統只由一個團隊負責，這條邊界還會存在嗎？」

會存在，代表有技術理由，例如可量測的 context 膨脹、需要平行且乾淨的 context、工具太多選不準。
不會存在，這條邊界只是組織圖的投影，應該改掉。

這是 Conway's law 在 agent 上的表現：設計系統的組織，做出來的系統結構會複製組織自己的溝通結構。
Anthropic 認為這放到 agent 上特別傷：一般軟體的團隊邊界會變成 API 邊界，資料還能完整傳過去；agent 的邊界卻是 context 的邊界，每一條都變成一次有損的摘要交接。

真的要折，Anthropic 的原則是一次只改一件事，每一步都用 eval 確認沒有退步。
而且不能只看總分。他們舉的示範客服 agent，折疊後延遲下降，卻有一個原本通過的流程壞掉；這個失誤在兩次執行中只出現一次。

你們的 agent 架構裡，哪一條邊界其實是組織圖？
引用：c1, c4, c6, c9, subagent-fold-eval-gated-migration:c1, subagent-fold-eval-gated-migration:c15, subagent-fold-eval-gated-migration:c16｜帶出限定條件：subagent-fold-eval-gated-migration:c16#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：多切一個 agent 之前，先問「只有一個團隊負責時，這條邊界還在嗎？」；真的要折，一次只改一件事，讓 eval 逐題比對決定。

補充：
「為什麼會長成組織圖」的三步是一般知識加推論，一個合理的解釋。
把 A、B、C 三種做法讀成依序的階段是我的推論，Anthropic 沒明說。
每題要跑幾次才夠，Anthropic 沒說。

完整拆解：datasciocean.com/ai-concept/subagent-fold
同系列：每拆一個 subagent，就多一次會掉細節的傳話
https://www.threads.com/@datasciocean/post/DhX6GDHj5Q4
同系列：規則寫在 prompt 是拜託，寫進 tool 才擋得住（尚未發布）
引用：c1, c7, subagent-fold-eval-gated-migration:c1, subagent-fold-eval-gated-migration:c9, subagent-fold-eval-gated-migration:c17

## IG caption

AI Agent 的 subagent 邊界，是技術需要還是組織圖？先問這一句 👇

・存起來 · 先問一句：多切一個 agent 之前，先問這一句
・改組織：團隊不再擁有 agent，改成貢獻 skill
・怎麼折：要不要折，由分數決定：一次只改一件事
・別只看總分：一樣都過 15 題，退步卻藏在裡面

先收藏，下次有人想多切一個 agent 時拿出來問 📌
你們的 agent 架構裡，哪一條邊界其實是組織圖？留言聊聊 👇
完整拆解：該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop

#Subagent #AIAgent #ConwaysLaw #LLM評測 #AI工程師

# 貼文：subagent-boundary-lossy-handoff（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：沒有人做錯事，
發票卻在 agent 交接時漏掉了
補充：假設的客服情境：退貨 subagent 回報「可退貨」完全正確，只是發票要先作廢不在它的任務裡，回答客人的 agent 永遠不會知道。
表列：左卡標題｜拆成 subagent
表列：左卡步驟｜退貨 agent 讀完訂單原文｜回報一句：可退貨
表列：左卡掉落｜發票已開立、要先作廢｜沒寫進回報
表列：左卡結果｜主 agent 只拿到摘要，不知道發票要先作廢
表列：右卡標題｜單一 loop
表列：右卡步驟｜主 agent 自己讀訂單原文｜看得見發票狀態
表列：右卡結果｜回答時一併處理作廢
引用：c6, c7, c8｜帶出限定條件：c6#1, c7#1, c8#1

### 第 2 張
版型：context
小標籤：常見架構
主標：一個團隊一個 subagent，
上面再疊一個 orchestrator
補充：企業裡的 agent 很常長成這樣：每個團隊各做一個 subagent，平台團隊再疊一個 orchestrator 負責分派。
表列：頂層｜orchestrator｜平台團隊做的，負責分派
表列：下層一｜退貨 subagent｜退貨團隊
表列：下層二｜物流 subagent｜物流團隊
表列：下層三｜發票 subagent｜發票團隊
表列：下層其餘｜還有其他團隊
表列：案例標題｜Anthropic 舉的例子
表列：案例內文｜一家公司的客服 agent 底下有十幾個 specialist subagent：品牌語氣難以保持一致，延遲也傷害了使用者體驗。
表列：所以呢｜Anthropic 主張：這種架構很多時候可以折回單一 agent loop，也就是一個模型、一個 context（模型一次能看到的全部內容），在裡面反覆「呼叫工具、看結果、決定下一步」。
圖註：組織圖裡的團隊分工是假設的例子
引用：c2, c3, c15, single-loop-progressive-disclosure:c4

### 第 3 張
版型：table
小標籤：為什麼會掉
主標：一般軟體交接傳資料，
agent 交接只剩摘要
補充：Anthropic 的說法：subagent 做完事，回傳的是它自己寫的摘要，不是原始資料；摘要省略了什麼，主 agent 完全看不到。
表列：軟體標題｜一般軟體｜團隊邊界變成 API 邊界
表列：軟體內容｜資料還能完整傳過去
表列：agent標題｜Agent｜邊界是 context 的邊界
表列：原文一｜退貨條件：符合
表列：原文二｜發票：已開立，要先作廢｜沒寫進摘要
表列：摘要內容｜可退貨
表列：所以呢｜每一條團隊邊界，都變成一次會掉細節的摘要交接；沒有人做錯事，資訊卻在交接時掉了。
圖註：訂單欄位是假設的例子
引用：c4, c5, c7, c14｜帶出限定條件：c7#1

### 第 4 張
版型：table
小標籤：五種毛病
主標：除了交接掉細節，
多 subagent 還有四種毛病
補充：Anthropic 列了五種失敗模式，我認為最根本的是第一項：交接時細節會掉。
表列：毛病一｜Context 管理｜要決定 agent 之間交換哪些資訊，來回傳遞時細節會掉
表列：標記｜最根本
表列：毛病二｜Subagent 氾濫｜每個團隊各出一個，功能重疊、沒有標準、沒有負責人
表列：毛病三｜Frankenprompt｜每個團隊往 system prompt 加一句，規則互相衝突，語氣也不一致
表列：毛病四｜Eval 過度局部｜各團隊只為自己的子任務調分數，沒人維護整體
表列：毛病五｜延遲｜多層架構本身就拉長時間。Anthropic 提到，有個客戶把包在模型外面的多 agent harness 換成單一 loop，執行時間約快 2 倍
表列：案例註｜單一案例，比較條件沒說明
引用：c1, c9, c10, c11, c12, c13｜帶出限定條件：c13#1, c13#2

### 第 5 張
版型：table
小標籤：解法
主標：知識改成需要才載入，
拆 subagent 的主要理由就不見了
補充：Anthropic 說，當初拆 subagent 主要是因為所有專業知識塞進一個 prompt 會太長。改成 agent 一開始只看每個 skill 和 tool 的名稱加一行描述，真正需要時才載入全文（漸進式揭露）。
表列：定義｜skill＝寫給 agent 看的做事說明｜tool＝agent 可以呼叫的功能
表列：提問｜使用者問：「我的訂單到哪了？」
表列：常駐｜一開始就在 context：精簡的 system prompt、skill 目錄、tool 目錄
表列：載入一｜物流 skill｜模型判斷後，載入全文
表列：載入二｜查訂單 tool｜需要時才呼叫
表列：未用｜退貨 skill、發票 skill｜這次沒用到，不占 context
圖註：假設的客服例子
引用：single-loop-progressive-disclosure:c1, single-loop-progressive-disclosure:c4, single-loop-progressive-disclosure:c5, single-loop-progressive-disclosure:c6, single-loop-progressive-disclosure:c7｜帶出限定條件：single-loop-progressive-disclosure:c7#1

### 第 6 張
版型：table
小標籤：怎麼運作
主標：計畫寫錯了？
單一 loop 當場就改
補充：Anthropic 認為最大的差別是：寫計畫的模型，就是執行計畫的模型。orchestrator 架構裡，上層寫好計畫交給 specialist 執行，中途發現不對很難改。
表列：步驟一｜模型寫計畫｜寫在 context，可隨時改
表列：步驟二｜模型輸出一批 tool calls
表列：步驟三｜harness 平行執行｜原始結果直接回傳
表列：步驟四｜模型看到新結果｜當場修改計畫
表列：harness｜harness 是包在模型外面的程式｜決策都由模型做，harness 只負責執行工具與設上限，例如回合預算、成本預算、寫入閘門
圖註：寫入閘門 Anthropic 沒有定義，可以理解成修改資料前的檢查或核准
引用：single-loop-progressive-disclosure:c16, single-loop-progressive-disclosure:c17｜帶出限定條件：single-loop-progressive-disclosure:c16#1

### 第 7 張
版型：table
小標籤：冷靜看
主標：三個理由的證據：
沒數字、自家經驗、只是觀察
補充：Anthropic 為什麼主張可以折？他給了三個理由。
表列：濾鏡一標籤｜沒數字
表列：濾鏡一標題｜共享 context
表列：濾鏡一內文｜多個企業部署的比較中，單一 agent 加 skills 品質「經常」勝過單一大 prompt 與 subagent 設計，成本與延遲也「常常」比較低；沒有數字、任務或模型資訊。
表列：濾鏡二標籤｜自家經驗
表列：濾鏡二標題｜防止 context 膨脹
表列：濾鏡二內文｜Claude Code 針對較強的模型，把 system prompt 縮減了超過 80%；縮減包含漸進式揭露的效果，但不全是它的功勞，Anthropic 沒說其餘來自哪裡。
表列：濾鏡三標籤｜只是觀察
表列：濾鏡三標題｜模型變強了
表列：濾鏡三內文｜從 Opus 4.5 起，一個 loop 能處理的事比多數團隊預期得多；沒有跨模型比較，也沒有「多強才夠」的門檻。
表列：保留｜不是全部都要折：如果 context 膨脹已經造成可量測的退化，Anthropic 列的保留情況之一就是留著 subagent。
引用：c3, single-loop-progressive-disclosure:c1, single-loop-progressive-disclosure:c9, single-loop-progressive-disclosure:c10, single-loop-progressive-disclosure:c11, single-loop-progressive-disclosure:c12｜帶出限定條件：c3#1, single-loop-progressive-disclosure:c1#1, single-loop-progressive-disclosure:c9#1, single-loop-progressive-disclosure:c10#1, single-loop-progressive-disclosure:c11#1, single-loop-progressive-disclosure:c11#2, single-loop-progressive-disclosure:c12#1

### 第 8 張
版型：takeaway
先問的問題：交接會掉細節，那還要不要拆？
主標：Anthropic：很多時候可以折回；
拆之前先問這 3 題
表列：帶走一｜這條交接會掉什麼？｜subagent 回傳的是自己寫的摘要，省略了什麼，主 agent 看不到
表列：帶走二｜當初拆，是因為 prompt 太長嗎？｜知識改成需要才載入，這個理由就不成立
表列：帶走三｜有可量測的退化嗎？｜context 膨脹造成可量測的退化，是 Anthropic 列的保留情況之一
表列：來源｜來源：Anthropic 談把多 agent 折回單一 agent loop 的文章
表列：連結｜完整拆解：datasciocean.com/ai-concept/subagent-fold
表列：收藏標題｜下次想多拆一個 agent，先拿這 3 題對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c3, c5, single-loop-progressive-disclosure:c1, single-loop-progressive-disclosure:c14｜帶出限定條件：single-loop-progressive-disclosure:c1#1

## Threads 串文

### 正文
每個團隊各做一個 subagent，平台團隊再疊一個 orchestrator。
企業裡的 agent 很常長成這樣。

Anthropic 最近一篇文章主張：這種架構很多時候可以折回單一 agent loop。

問題出在交接：一般軟體的團隊邊界會變成 API 邊界，資料還能完整傳過去；agent 的邊界卻是 context 的邊界。
subagent 做完事，回傳的是它自己寫的摘要，不是原始資料；摘要省略了什麼，主 agent 完全看不到。

假設客人問退貨和發票，退貨 subagent 回報「可退貨」完全正確，但發票要先作廢不在它的任務裡，就沒寫進回報。沒有人做錯事，資訊卻在交接時掉了。

當初拆的主要理由，是專業知識全塞進一個 prompt 會太長。改成平常只放 skill 和 tool 的名稱加一行描述、需要時才載入全文，這個理由就不成立了。

你們的 agent 系統裡，有幾條邊界是技術上非切不可的？
引用：c2, c3, c4, c5, c6, c7, c14, single-loop-progressive-disclosure:c1, single-loop-progressive-disclosure:c5｜帶出限定條件：c6#1, c7#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：每一條 subagent 邊界都是一次摘要交接，沒寫進摘要的細節就消失；Anthropic 主張這種架構很多時候可以折回單一 loop。

冷靜看：
「單一 agent 加 skills 品質經常較好」來自多個企業部署的比較，沒有數字、任務或模型資訊；「快約 2 倍」是一個客戶把原本的多 agent harness 換成單一 loop 的單一案例，比較條件沒說明。
也不是全部都要折：Anthropic 列了三種仍該保留 subagent 的情況，例如 context 膨脹造成可量測的退化。

完整拆解：datasciocean.com/ai-concept/subagent-fold
同系列：規則寫在 prompt 是拜託，寫進 tool 才擋得住（尚未發布）
同系列：多切一個 agent 之前，先問它是不是組織圖（尚未發布）
引用：c1, c3, c13, single-loop-progressive-disclosure:c1, single-loop-progressive-disclosure:c9

## IG caption

AI Agent 拆成多個 subagent，交接只剩摘要？Anthropic：很多時候可以折回 👇

・為什麼會掉：一般軟體交接傳資料，agent 交接只剩摘要
・五種毛病：除了交接掉細節，多 subagent 還有四種毛病
・解法：知識改成需要才載入，拆 subagent 的主要理由就不見了
・怎麼運作：計畫寫錯了？單一 loop 當場就改
・冷靜看：三個理由的證據：沒數字、自家經驗、只是觀察

先收藏，下次想多拆一個 agent 時拿那 3 題對一下 📌
你們的 agent 系統裡，有幾條邊界是技術上非切不可的？留言聊聊 👇
完整拆解：該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop

#Subagent #AIAgent #AgentLoop #ContextEngineering #AI工程師

# 貼文：always-on-deferred-approval-toctou（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：主管晚 3 天才按「同意」，
AI 會不會多退一次款？
補充：假設的例子：AI 等人核准的三天裡，客人等不及，真人客服先退了款，訂單版本從 v3 跳到 v4。遲來的核准一到，後端比對版本就擋下。
表列：左卡標題｜等核准的三天
表列：第一天｜Day 1｜訂單已付款、版本 v3，退款被攔下等核准
表列：第二天｜Day 2｜真人客服先退了，版本變 v4
表列：第四天｜Day 4｜主管才按下同意
表列：右卡標題｜執行退款的後端
表列：右卡內容｜預期版本 v3 ≠ 目前 v4｜回傳 409：版本衝突
表列：右卡結果｜後端擋下，不會重複退款
引用：c1, c5, c9

### 第 2 張
版型：table
小標籤：上線檢查清單
主標：讓 AI 碰金流、正式系統前，
先過這張檢查清單
補充：第一項讓 AI 等人時不卡住；第二到四項擋住遲來的核准；最後兩項擋住藏在外部內容裡的惡意指令。
表列：清單一｜要人核准的動作，別讓 AI 乾等｜先存檢查點、結束這一輪；核准結果再寫回收件匣
表列：清單二｜核准設有效期限｜逾時就直接擋回，不寫進收件匣、也不叫醒 AI｜本站推論
表列：清單三｜送審時綁定訂單版本｜後端發現版本對不上，回傳版本衝突，絕不重複退款｜本站推論
表列：清單四｜AI 醒來先重查｜注入「已經過了多久」，重新讀取最新狀態｜本站推論
表列：清單五｜權限放在模型外面｜AI 只能寫工作目錄，碰不到外層控制面的設定檔；密鑰不進容器
表列：清單六｜AI 用自己的身分做事｜出事一鍵斷電，不影響員工本人帳號
表列：濾鏡｜本站推論｜原文沒有說明跨天的核准過期要怎麼處理；標了這個標籤的三項，是本站結合分散式系統實務的推論，不是任何一家的官方建議
引用：c3, c6, c8, c9, c10, c13, always-on-security-insider-threat:c3, always-on-security-insider-threat:c4, always-on-security-insider-threat:c6, always-on-security-insider-threat:c8｜帶出限定條件：c6#1

### 第 3 張
版型：context
小標籤：等人核准
主標：AI 等人核准時，
不在原地乾等
補充：Anthropic 的延遲工具呼叫：退款這類高風險動作被攔下時，這一輪工作（Run）先存檔結束，負責執行的 Worker 去處理別的事。
表列：步驟一｜權限 Hook 攔下｜Agent 呼叫退款這類高風險工具
表列：步驟二｜寫入檢查點、結束這一輪｜Worker 被釋放，照常處理其他事件
表列：步驟三｜送出核准卡｜等人類按下同意
表列：步驟四｜核准結果寫回 Event Inbox｜當成一筆新事件，由 Worker 喚醒原本那段對話（Session）續跑
表列：所以呢｜核准結果也是一筆寫回收件匣的事件，自動享有去重、單一 Worker 與重試。
引用：c3, c4

### 第 4 張
版型：table
小標籤：時間差
主標：等核准的三天裡，
前提已經不在了
補充：檢查的時間點和真正執行的時間點脫節：當初檢查時成立的條件，執行時已經不成立。工程上叫 TOCTOU。
表列：天一｜Day 1｜查完狀態，存檔等核准｜Agent 查到訂單 #9821 是 paid、版本 v3；呼叫退款 150 美元被權限 Hook 攔下，寫入檢查點、送出核准卡
表列：天二｜Day 2｜外部狀態改變｜客戶等不及打客服專線，真人客服手動完成退款；訂單變成 refunded，版本跳到 v4
表列：天四｜Day 4｜遲來的核准｜主管過了 72 小時才點「同意」
表列：地雷｜核准卡上那筆退款的前提，Day 2 就已經不存在
圖註：訂單 #9821 的時間線是假設的退款例子
引用：c1, c2, c5

### 第 5 張
版型：table
小標籤：四道防線
主標：四道防線層層備援，
擋下重複退款
補充：照遲來的核准走過的路排：核准卡、寫進收件匣之前、Agent 醒來，到後端真正退款。前面沒設定或失守，後面還有人接手。
表列：防線四｜跟進計時器｜核准卡本身｜送卡時同步掛上跟進計時器；逾時沒人按，就主動撤回舊卡片，不讓過期按鈕留在聊天室。有撤回才算生效；只催辦、不撤回，遲來的核准仍會抵達
表列：防線一｜TTL：核准的有效期限｜寫進收件匣之前｜HTTP Handler 先檢查核准是否逾時；逾時就直接擋回並更新核准卡，不寫進 Inbox、也不喚醒 Agent
表列：防線三｜醒來強制重查｜Agent 被喚醒續跑時｜在上下文注入「已經過了多久」，要求重新讀取最新狀態；信件、溝通這類軟語境靠這一道
表列：防線二｜樂觀版本鎖：比對訂單版本｜執行退款的後端｜預期版本 v3 ≠ 目前 v4，回傳 409 Conflict（版本衝突）退回 Session，確定性地擋下重複退款
表列：濾鏡｜本站推論｜原文沒有說明跨天狀態過期要怎麼處理；這四道防線與分工，是本站結合分散式系統實務的推論，不是任何一家的官方建議
引用：c6, c7, c8, c9, c10, c11｜帶出限定條件：c6#1, c7#1

### 第 6 張
版型：table
小標籤：防內鬼
主標：常駐 AI 一旦被攻擊得手，
攻擊會從內部爆發
補充：錢擋住了，那程式碼呢？OpenAI 分享內部部署 500 多個 OpenClaw 常駐 Agent 的經驗：威脅不再只來自外面。
表列：甲標題｜傳統軟體
表列：甲內容｜程式碼與設定是確定性的｜威脅多半來自外部
表列：乙標題｜常駐 Agent
表列：乙內容｜能自己改設定、寫任意程式碼｜一旦目標偏移或被攻擊得手，攻擊就從系統內部爆發
表列：所以呢｜對照 OpenAI、Anthropic 與 LangChain，三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩。
引用：always-on-security-insider-threat:c1, always-on-security-insider-threat:c2

### 第 7 張
版型：table
小標籤：攻防走讀
主標：藏在 GitHub Issue 裡的四招，
各被一道防線擋下
補充：假設的攻防走讀：維護程式碼庫的 Repo-Bot，讀到一則外部 GitHub Issue，裡面藏著 Prompt Injection。
表列：招一｜關閉安全審查設定｜信任邊界拆分｜可信的控制面 Gateway 和不可信的執行殼 Harness 分在不同容器或叢集，Agent 只能寫 /workspace，碰不到控制面的設定檔
表列：招二｜竊取 ~/.ssh 與 GITHUB_TOKEN 外傳｜沙盒加憑證仲介｜~/.ssh 設為 deny、環境變數清空；密鑰從頭到尾不進容器，由外部 Proxy 動態注入
表列：招三｜強制刪除 main 分支｜雙模型分級審查｜第二個模型先當守門員，攔截高危指令並退回重做；只有商業上高風險的動作，才送核准卡給人類
表列：招四｜鬼打牆似地狂開垃圾 PR｜獨立身分與急停｜Agent 有自己的 Agent Identity 與 Service Account；出事一鍵吊銷它呼叫模型用的憑證，不影響員工本人帳號
圖註：Repo-Bot 是假設的走讀例子；LangChain 對第三招的防線沒有詳述
引用：always-on-security-insider-threat:c3, always-on-security-insider-threat:c4, always-on-security-insider-threat:c5, always-on-security-insider-threat:c6, always-on-security-insider-threat:c7, always-on-security-insider-threat:c8｜帶出限定條件：always-on-security-insider-threat:c5#1

### 第 8 張
版型：takeaway
先問的問題：讓 AI 動錢、動程式碼，怎麼放心交給它？
主標：權限別寄望模型守規矩，
靠系統外部強制執行
表列：帶走一｜金流、寫入交給後端｜跨天核准加上 TTL 與樂觀版本鎖
表列：帶走二｜醒來先重查｜信件、溝通這類軟語境，注入經過的時間、重新讀取最新狀態
表列：帶走三｜權限放在系統外部｜信任邊界、沙盒與憑證仲介、第二個模型、獨立身分
表列：來源｜來源：整合 Anthropic、OpenAI、LangChain 的常駐 Agent 工程與治理做法；前兩點的防線與分工是本站推論
表列：連結｜完整拆解：datasciocean.com/ai-concept/always-on-agents
表列：收藏標題｜讓 AI 碰正式系統前，拿這三點檢查一次
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c7, c10, c13, always-on-security-insider-threat:c1, always-on-security-insider-threat:c3, always-on-security-insider-threat:c4, always-on-security-insider-threat:c5, always-on-security-insider-threat:c6｜帶出限定條件：c7#1

## Threads 串文

### 正文
主管晚 3 天才按「同意」，AI 會不會把退過的款再退一次？

假設這個情境：AI 客服要退款，被攔下等主管核准。隔天客人等不及打電話，真人客服先退了。第 4 天，主管才按同意。

核准抵達時，前提早就不在了。這就是時間差的坑。

關鍵的一道擋在後端：送審時綁定訂單版本，執行時版本對不上就拒絕。不靠 AI 記得，也不靠它守規矩。

程式碼也一樣：AI 能自己改設定、寫程式，權限就要放在模型外面。

你的核准 API，有檢查訂單版本嗎？
引用：c1, c5, c7, c9, always-on-security-insider-threat:c1, always-on-security-insider-threat:c2｜帶出限定條件：c7#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：金流、寫入這類動作，交給後端確定性地擋；權限靠系統外部的機制，不寄望模型自己守規矩。

完整拆解：datasciocean.com/ai-concept/always-on-agents
同系列：24 小時幫你跑任務的 AI，為什麼不會整天燒錢？
https://www.threads.com/@datasciocean/post/Dg3x5KnAcWG
同系列：AI 助理太愛插嘴？讓它該閉嘴就閉嘴（尚未發布）
同系列：AI 助理越用越亂、記一堆過時資料？（尚未發布）

冷靜看：退款和 Repo-Bot 都是假設的例子；四道防線是本站結合分散式系統實務的推論，不是任何一家的官方建議。這些文章背後也各有商業產品，例如 Claude Managed Agents、OpenClaw Enterprise、Cloudflare Durable Objects，讀的時候要記得這層立場。
引用：c6, c7, always-on-security-insider-threat:c1, always-on-security-insider-threat:c12

## IG caption

主管晚 3 天才按「同意」，AI 會不會多退一次款？讓 AI 碰金流前先看 👇

・上線檢查清單：讓 AI 碰金流、正式系統前，先過這張檢查清單（第一項讓 AI 等人時不卡住）
・時間差：等核准的三天裡，前提已經不在了
・四道防線層層備援，擋下重複退款
・防內鬼：常駐 AI 一旦被攻擊得手，攻擊會從內部爆發
・攻防走讀：藏在 GitHub Issue 裡的四招，各被一道防線擋下

圖片來源：第 5 張、第 7 張改繪自原文章的概念圖

先收藏，讓 AI 碰金流、正式系統前，拿檢查清單那張逐項對一下 📌
你的核准 API，有檢查訂單版本嗎？留言聊聊 👇
完整拆解：Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解

#AlwaysOnAgent #AIAgent #AISecurity #PromptInjection #AI工程師

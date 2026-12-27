# 貼文：judgment-skill-hard-rules-tool-code（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：規則寫在 prompt 是拜託，
寫進 tool 才擋得住
補充：Anthropic 的說法：規則寫在 prompt 裡，只是「請」模型遵守；寫在 tool 的程式碼裡，條件不符時直接擋下。
表列：左卡標題｜寫在 prompt
表列：左卡內容｜system prompt：「請先驗證身分，再退款」
表列：左卡圖示｜「請」
表列：左卡結語｜只是「請」模型遵守，靠模型記得
表列：右卡標題｜寫在 tool
表列：右卡內容｜refund tool 的程式碼先檢查身分
表列：右卡圖示｜✗ 擋下
表列：右卡結語｜條件不符直接擋下，回傳模型看得懂的訊息
表列：示意註｜假設的退款例子

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：每拆一個 subagent，就多一次會掉細節的傳話｜細節：交接只剩一份摘要，沒寫進去的細節就消失；知識改成按需載入後，很多時候可以折回單一 loop
系列第 2 則：多切一個 agent 之前，先問它是不是組織圖｜細節：只有一個團隊時邊界還在，才有技術理由；要不要折，一次改一件事，讓 eval 逐題比對決定
系列第 3 則：規則寫在 prompt 是拜託，寫進 tool 才擋得住｜細節：要判斷的交給模型與 skill，絕不能違反的寫進 tool 程式碼，固定步驟留給一般程式碼（這一則）

### 第 3 張
版型：table
小標籤：硬限制
主標：沒驗證身分就退款？
refund tool 直接擋下還指路
補充：Anthropic 的做法：前置條件寫進 tool。如果 Y 需要 X 的輸出，就由 Y 的 tool 自己檢查，缺少時回傳一段模型能照著做的指示。
表列：對話一｜模型｜呼叫 refund（訂單 A）
表列：對話二｜refund tool｜尚未驗證身分，請先呼叫 verify_identity
表列：對話三｜模型｜呼叫 verify_identity
表列：對話四｜模型｜再呼叫 refund（訂單 A）
表列：對話五｜refund tool｜退款已送出
表列：所以呢｜硬限制放進 tool 內部，因為它們必須百分之百遵守，不能靠模型記得；但硬性前置條件要盡量少，只保留真正必要的。
圖註：假設的退款例子

### 第 4 張
版型：table
小標籤：權限
主標：權限也寫進 tool，
一個 loop 服務不同權限的人
補充：Anthropic 的做法：每個 tool 自己檢查呼叫者能看什麼、能做什麼，不行就回傳一句白話的拒絕。
表列：使用者一｜使用者甲｜可以退款
表列：使用者二｜使用者乙｜只能查詢
表列：迴圈｜同一個 loop
表列：工具｜refund tool｜先檢查呼叫者能做什麼
表列：結果一｜甲：退款已送出
表列：結果二｜乙：一句白話的拒絕
表列：對照｜不必每個權限等級各做一個 agent
圖註：使用者與權限是假設的例子

### 第 5 張
版型：table
小標籤：tool 怎麼切
主標：一支 API 一個 tool？
Anthropic 改成依意圖分組
補充：Anthropic 的做法：依使用者意圖分組，不要一支 API 一個 tool。
表列：左標題｜一支 API 一個 tool
表列：左工具｜get_order｜get_shipment｜get_carrier_status
表列：左結語｜模型自己判斷要串哪幾個、按什麼順序
表列：右標題｜依意圖分組
表列：右工具｜track_order
表列：右內部｜內部依序呼叫三支 API
表列：右結語｜模型只要判斷使用者想追包裹
表列：警示｜Anthropic 提到：system prompt 裡的 tool 定義超過 30 到 50 個，工具選擇的準確度通常會下降；但沒說是哪個模型、哪類任務的觀察。
圖註：tool 的寫法是假設的例子

### 第 6 張
版型：context
小標籤：存起來 · 該放哪
主標：這東西該放哪？
模型、tool、程式碼三個家
補充：不只規則有家。Anthropic 主張多 agent 架構很多時候可以折回單一 loop；折完之後，原本的元件各自搬到：
表列：堆一標題｜需要判斷｜交給模型或 skill
表列：堆一項一｜負責分派請求的 router、意圖分類器｜模型讀 skill 與 tool 清單，自己挑
表列：堆一項二｜步驟順序、領域流程｜寫成 skill：這是「團隊怎麼做事」的知識
表列：堆二標題｜要擋下或按需呼叫｜寫進 tool
表列：堆二項一｜驗證、核准閘門這類硬限制｜放在 tool 內部
表列：堆二項二｜對話中途才需要的事，例如查記憶｜做成 tool，需要時才呼叫
表列：堆三標題｜不必模型決定｜交給程式碼
表列：堆三項一｜固定的機械式步驟｜一般程式碼
表列：堆三項二｜便宜、幾乎每次都用到的，例如把口語說法對應到具體訂單｜程式碼預先載入，不值得讓模型每次都決定一遍
圖註：router 搬去模型：Anthropic 只說它被折進主 loop

### 第 7 張
版型：table
小標籤：三種載體
主標：團隊要交一份東西：
tool、skill，還是知識庫？
補充：折成一個 loop 之後，Anthropic 把團隊貢獻的東西分成三種載體。
表列：載體一｜MCP tool｜要執行動作、讀即時資料，或要回傳固定格式的結果
表列：載體二｜Skill｜團隊「怎麼做事」：步驟、規則、判斷方式
表列：載體三｜知識庫｜偶爾才需要的參考資料：政策、指標定義、產品規格
表列：放法一｜知識庫放在搜尋或查詢 tool 後面，讓模型自己呼叫
表列：放法二｜或者當成參考檔案放進 skill
表列：避免｜由程式碼先檢索，再直接貼進 prompt
表列：避免理由｜Anthropic 在這裡沒說理由；我認為讀不讀、讀哪一段，應該交給模型按需決定。

### 第 8 張
版型：takeaway
先問的問題：規則該寫在 prompt，還是寫進 tool？
主標：要判斷的交給模型，
絕不能違反的寫進 tool
表列：帶走一｜需要判斷的交給模型或 skill｜router 搬去模型，步驟與流程寫成 skill
表列：帶走二｜絕不能違反的寫進 tool｜驗證與前置條件由 tool 擋下並指路；權限不符就回一句白話的拒絕
表列：帶走三｜不必模型決定的交給程式碼｜固定的機械式步驟，以及便宜、幾乎每次都用到的預先載入
表列：來源｜來源：Anthropic 談把多 agent 折回單一 agent loop 的文章
表列：連結｜完整拆解：datasciocean.com/ai-concept/subagent-fold
表列：收藏標題｜設計 agent 的 tool 之前，先收藏這張分類
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章

## Threads 串文

### 正文
Anthropic 的說法：規則寫在 prompt 裡，只是「請」模型遵守；寫在 tool 的程式碼裡，條件不符時直接擋下，並回傳模型看得懂的訊息。

「回傳模型看得懂的訊息」是什麼意思？
假設模型想退款卻還沒驗證身分，refund tool 不只擋下，還回一句「請先呼叫 verify_identity」，模型照著做就能接下去。

但硬性前置條件要盡量少，只保留真正必要的。
其他事情照「要不要判斷」分：需要判斷的交給模型或 skill；便宜、幾乎每次都用到的，例如把口語說法對應到具體訂單，就由程式碼預先載入，不值得讓模型每次都決定一遍。

權限也寫進 tool：每個 tool 自己檢查呼叫者能看什麼、能做什麼，同一個 loop 就能服務不同權限的使用者，不必每個權限等級各做一個 agent。

你們的 agent，有哪條規則現在還只寫在 prompt 裡？

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼。

補充：router 搬去模型，Anthropic 只說它被折進主 loop；而且不是全部都要折，Anthropic 列了三種仍該保留 subagent 的情況。

完整拆解：datasciocean.com/ai-concept/subagent-fold
同系列：每拆一個 subagent，就多一次會掉細節的傳話
https://www.threads.com/@datasciocean/post/DhX6GDHj5Q4
同系列：多切一個 agent 之前，先問它是不是組織圖
https://www.threads.com/@datasciocean/post/DhYQDznDxVo

### 第二波連結卡（輪播發布 24～48 小時後另發的獨立貼文，讀者不一定看過輪播）
把公司的 API 一支一支包成 tool 交給 agent，看起來很省事，
其實是把「要串哪幾支、照什麼順序」整包丟給模型判斷。

舉個假設的例子，使用者想知道包裹到哪了：
・get_order、get_shipment、get_carrier_status 各做一個 tool：模型得自己排出呼叫順序。
・改成一個 track_order，內部依序呼叫那三支 API：模型只要看懂對方想追包裹。

Anthropic 建議的是後面這種：依使用者的意圖分組，不要一支 API 對一個 tool。

他們也提到，system prompt 裡的 tool 定義超過 30 到 50 個，挑對工具的準確度通常會下降。不過沒說是哪個模型、哪類任務觀察到的。
不常用的 tool，就用 tool search 延後載入。

這只是 Anthropic 談「把多個 agent 折回單一 loop」的一小段。
另外兩題也很實際：哪三種情況仍該留著 subagent？團隊要貢獻的東西，該做成 MCP tool、skill，還是知識庫？

## IG caption

AI Agent 規則寫在 prompt 只是拜託？Anthropic：寫進 tool 才擋得住 👇

・硬限制：沒驗證身分就退款？refund tool 直接擋下還指路
・權限也寫進 tool，一個 loop 服務不同權限的人
・tool 怎麼切：一支 API 一個 tool？Anthropic 改成依意圖分組
・三種載體：團隊要交一份東西：tool、skill，還是知識庫？

先收藏，下次設計 agent 的 tool 時拿出來對一下 📌
你們的 agent，有哪條規則現在還只寫在 prompt 裡？留言聊聊 👇
完整拆解：該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop

#Subagent #AIAgent #MCP #ToolUse #AI工程師

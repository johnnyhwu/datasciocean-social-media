# 重製圖審查材料：always-on-deferred-approval-toctou

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 5 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/publish-always-on-p2/out/always-on/always-on-deferred-approval-toctou/ig/05.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：四道防線
  - 主標：四道防線層層備援，
擋下重複退款
  - 補充：照遲來的核准走過的路排：核准卡、寫進收件匣之前、Agent 醒來，到後端真正退款。前面沒設定或失守，後面還有人接手。
  - 表列：防線四｜跟進計時器｜核准卡本身｜送卡時同步掛上跟進計時器；逾時沒人按，就主動撤回舊卡片，不讓過期按鈕留在聊天室。有撤回才算生效；只催辦、不撤回，遲來的核准仍會抵達
  - 表列：防線一｜TTL：核准的有效期限｜寫進收件匣之前｜HTTP Handler 先檢查核准是否逾時；逾時就直接擋回並更新核准卡，不寫進 Inbox、也不喚醒 Agent
  - 表列：防線三｜醒來強制重查｜Agent 被喚醒續跑時｜在上下文注入「已經過了多久」，要求重新讀取最新狀態；信件、溝通這類軟語境靠這一道
  - 表列：防線二｜樂觀版本鎖：比對訂單版本｜執行退款的後端｜預期版本 v3 ≠ 目前 v4，回傳 409 Conflict（版本衝突）退回 Session，確定性地擋下重複退款
  - 表列：濾鏡｜本站推論｜原文沒有說明跨天狀態過期要怎麼處理；這四道防線與分工，是本站結合分散式系統實務的推論，不是任何一家的官方建議

### 原圖 always-on-agents/diagrams/diagram-02-desktop.svg
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/publish-always-on-p2/concept-wiki/wiki/figures/always-on-agents/diagrams/diagram-02-desktop.svg
- blog 圖說原文（不是主張）：圖 2｜延遲工具呼叫與跨天審批的 TOCTOU 防護：Day 1 凍結待審動作並綁定預期版本，Day 2 真人客服先退了款，Day 4 遲來的核准被層層攔下。（本站繪製的概念圖，四道防線為本站推論）
- 附這張圖的主張：c6

### 這張引用的主張（圖要以它們為準）
- **c6**（部落格推論）：四道縱深防線（TTL 時效檢查、樂觀版本鎖、喚醒重查、跟進計時器撤回），任何一道單獨生效就足以擋下重複退款；可以把它們想成層層備援，前面沒設定或失守，後面還有人接手
  - 限定條件 c6#1：原文沒有說明跨天狀態過期要怎麼處理；四道防線是本站結合分散式系統實務所做的推論，不是任何一家的官方建議
- **c7**（部落格推論）：分工原則：金流、寫入這類硬副作用，靠後端的 TTL 與版本鎖確定性地擋死；信件、溝通這類軟語境，則靠注入經過的時間以及喚醒後重新查詢，避免代理拿著過時的認知做事
  - 限定條件 c7#1：這套防線與分工是本站推論，不是任何一家的官方建議
- **c8**（部落格推論）：第一道防線 TTL 時效檢查擋在 HTTP Handler、入匣之前：核准已逾時就直接擋回並更新審批卡片，不寫進 Inbox、也不喚醒代理
- **c9**（部落格推論）：第二道防線樂觀版本鎖擋在執行退款的後端：待審動作在送審時綁定預期版本（expected_v=3）與一把冪等鍵，後端發現預期版本 v3 不等於目前版本 v4，就回傳 409 Conflict 退回 Session，確定性地擋下、絕不重複退款
- **c10**（部落格推論）：第三道防線軟狀態強制重查發生在代理被喚醒續跑時：在上下文注入「已經過了多久」，要求代理重新讀取最新狀態，當成安全煞車
- **c11**（部落格推論）：第四道防線綁定跟進計時器：送出審批卡時同步掛上跟進計時器，逾時沒人按就催辦或主動撤回（Void）舊卡片，不讓過期按鈕留在聊天室裡被誤按；它不是在核准抵達時才擋，而是事前主動清掉地雷；但如果它只做了催辦而沒有撤回卡片，或根本沒設定，遲來的核准仍然會抵達

## 第 7 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/publish-always-on-p2/out/always-on/always-on-deferred-approval-toctou/ig/07.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：攻防走讀
  - 主標：藏在 GitHub Issue 裡的四招，
各被一道防線擋下
  - 補充：假設的攻防走讀：維護程式碼庫的 Repo-Bot，讀到一則外部 GitHub Issue，裡面藏著 Prompt Injection。
  - 表列：招一｜關閉安全審查設定｜信任邊界拆分｜可信的控制面 Gateway 和不可信的執行殼 Harness 分在不同容器或叢集，Agent 只能寫 /workspace，碰不到控制面的設定檔
  - 表列：招二｜竊取 ~/.ssh 與 GITHUB_TOKEN 外傳｜沙盒加憑證仲介｜~/.ssh 設為 deny、環境變數清空；密鑰從頭到尾不進容器，由外部 Proxy 動態注入
  - 表列：招三｜強制刪除 main 分支｜雙模型分級審查｜第二個模型先當守門員，攔截高危指令並退回重做；只有商業上高風險的動作，才送核准卡給人類
  - 表列：招四｜鬼打牆似地狂開垃圾 PR｜獨立身分與急停｜Agent 有自己的 Agent Identity 與 Service Account；出事一鍵吊銷它呼叫模型用的憑證，不影響員工本人帳號
  - 圖註：Repo-Bot 是假設的走讀例子；LangChain 對第三招的防線沒有詳述

### 原圖 always-on-agents/diagrams/diagram-03-desktop.svg
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/publish-always-on-p2/concept-wiki/wiki/figures/always-on-agents/diagrams/diagram-03-desktop.svg
- blog 圖說原文（不是主張）：圖 3｜企業級常駐代理的四道資安縱深防線攻防走讀，整合 OpenAI（`requirements.toml`／`config.toml`、Auto-review、Agent Identity）、Anthropic（Proxy、唯讀記憶、延遲工具呼叫）與 LangChain 的治理原則。（本站整合三家文章繪製的概念圖）
- 附這張圖的主張：always-on-security-insider-threat:c7

### 這張引用的主張（圖要以它們為準）
- **always-on-security-insider-threat:c3**（設計參數）：第一道防線是信任邊界拆分：OpenAI 把可信的控制面（Gateway）和不可信的執行殼（Harness）拆進不同容器、甚至不同叢集；Anthropic 把大腦（Harness）、雙手（Sandbox）、日誌（Session Log）三者解耦
- **always-on-security-insider-threat:c4**（設計參數）：第二道防線是硬沙盒與憑證零接觸：OpenAI 用四層沙盒（網路白名單、目錄限制、Process 隔離、憑證仲介 Credential Broker），禁用放行完整存取的 danger-full-access 模式，並改用快取搜尋而非即時連網搜尋；Anthropic 由外部的 Proxy／Vault 在請求離開沙盒之後才注入真實憑證，讀外部資料時記憶庫切成唯讀
- **always-on-security-insider-threat:c5**（設計參數）：第三道防線是防審批疲勞的分級審查：OpenAI 的雙模型自動審查（Auto-review）強制由第二個 LLM 審查主代理的所有動作，大幅過濾掉低風險的確認；Anthropic 的 Auto mode 分類器攔截高危動作，只有最關鍵的商業決策才走延遲工具呼叫、請人類拍板
  - 限定條件 always-on-security-insider-threat:c5#1：LangChain 原文對這道防線沒有詳述，只列在治理控制面的框架裡
- **always-on-security-insider-threat:c6**（設計參數）：第四道防線是獨立身分與急停稽核：OpenAI 把代理身分（Agent Identity）和使用者身分拆開（透過 WAG／XAA 這類委派機制，加上獨立的 Service Account），出事可以單獨斷電；LangChain 提出治理五問：知道誰在跑、驗證它替誰做事、限制它能做什麼、出事能立刻煞車、事後能舉證
- **always-on-security-insider-threat:c7**（部落格舉例）：攻防走讀（前兩招）：負責維護程式碼庫的 Repo-Bot 讀到一則藏著 Prompt Injection 的外部 GitHub Issue；惡意指令想關閉安全審查設定，被信任邊界拆分擋下——代理只能寫 /workspace，碰不到外層控制面的設定檔；想竊取 ~/.ssh 與 GITHUB_TOKEN 外傳，被沙盒加憑證仲介擋下——~/.ssh 設為 deny、環境變數清空，密鑰從頭到尾不進容器而由外部 Proxy 動態注入，網路層也封死外傳目標
- **always-on-security-insider-threat:c8**（部落格舉例）：攻防走讀（後兩招）：惡意指令想強制刪除 main 分支，被雙模型分級審查擋下，第二個模型先當守門員攔截高危指令並退回重做，只有商業上高風險的動作才送審批卡片給人類；想鬼打牆似地狂開垃圾 PR，被獨立身分與急停擋下——代理有自己的 Agent Identity 與獨立 Service Account，稽核時一眼分辨是人還是代理做的，出事一鍵吊銷代理的推論憑證就能斷電，完全不影響員工本人帳號

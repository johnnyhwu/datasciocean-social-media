# 貼文：agent-cost-high-spend-failure-signal（zh-TW）

## IG 輪播（共 10 張）

### 第 1 張
版型：cover
小標籤：Token 帳單拆解
主標：同一題叫 AI 重跑，
帳單可以差 30 倍
補充：16,000 條 SWE-bench 軌跡實測：多燒的 token，成功率沒有跟著變高；連 AI 自己估價，幾乎所有模型都估太低。
表列：圖標題｜同模型、同一題，獨立跑 4 次
表列：橫條一｜最便宜那次｜×1
表列：橫條二｜一般情況：最貴那次｜×2
表列：橫條三｜最誇張的情況：最貴那次｜×30
表列：結論｜同一題、同一個模型，差在 agent 這次自己試錯走的路不一樣
引用：c1, c2, c3, agent-cost-upfront-quote-unreliable:c1

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：AI 寫 code 的帳單，大頭不是寫 code｜細節：成本幾乎全由 input 驅動：歷史每一輪都被重讀，單價最便宜的 cache read 反而是帳單主角
系列第 2 則：同一題重跑，AI 帳單可以差 30 倍｜細節：多花的 token 沒換到更高成功率，人和 AI 也估不準價；改用熔斷與風險分級管預算（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：多花不加分
主標：多燒的 token 不加分：
成功率在中等花費就到高點
補充：研究讓 8 款主流模型在 OpenHands 上跑 SWE-bench Verified 的 500 題、每題 4 次；同一題的 4 次執行依 token 消耗由低到高排成四組，比較各組的成功率。
表列：組一｜最便宜｜MinCost
表列：組二｜偏低｜LowerCost
表列：組三｜偏高｜UpperCost
表列：組四｜最貴｜MaxCost
表列：縱軸｜↑ 成功率
表列：橫軸｜花費由低到高 →
表列：高點｜成功率在中等成本那組達到高點
表列：停滯｜之後停滯，甚至往下掉
表列：所以呢｜花到中等之後，再多燒 token 也買不到成功率。推論期算力超過某個點效果反而反轉，這叫 inverse test-time scaling。
圖註：示意：點的高低不是實測值；成功率用混合效應迴歸比較
引用：c1, c2, c6｜帶出限定條件：c1#1

### 第 4 張
版型：table
小標籤：鬼打牆
主標：最貴的那幾次，
是在鬼打牆，不是深思熟慮
補充：成本暴增的軌跡，對同一個檔案重複 view、重複 modify 的頻率，在最貴的 MaxCost 組急劇竄高。
表列：紀錄標題｜示意：一條鬼打牆的軌跡
表列：紀錄一｜view｜反覆讀同一個檔案
表列：紀錄二｜modify｜反覆改同一段程式碼
表列：紀錄三｜跑測試｜被自己製造出來的錯誤 log 帶著跑
表列：精準型｜精準型｜GPT-5、GPT-5.2｜查看與修改次數都少，幾乎不重複
表列：冗餘型｜冗餘型｜Qwen3-Coder、Kimi-K2、Claude Sonnet 4｜高達 50% 的動作是對同一個檔案重複查看或修改
表列：所以呢｜token 突然暴增，是故障訊號，不是努力訊號：該監控、該中斷，別放著讓它燒。
引用：c1, c4, c5, c10

### 第 5 張
版型：table
小標籤：人類估價
主標：想先估價？人標的難度，
跟 AI 花費只有弱相關
補充：SWE-bench Verified 每題都有人類專家標的預估難度：少於 15 分鐘、15 分鐘到 1 小時、超過 1 小時。
表列：相關｜0.32｜人標的難度和 agent 實際 token 消耗，排名一致的程度（Kendall τb：1＝排序一模一樣，0＝沒有關聯）；95% 信賴區間 0.25～0.38，統計上顯著，但很弱
表列：例外一｜6.7%｜被評為「15 分鐘內搞定」的簡單題，agent 燒掉的 token 比「超過 1 小時」那組的平均還多
表列：例外二｜11.1%｜「超過 1 小時」的難題，agent 反而用低於簡單題平均的 token 就解掉了
表列：所以呢｜兩邊的「難」不是同一件事：人卡在邏輯繞、要想很久；agent 卡在定位程式碼、搜尋路徑長短、使用工具的效率。
引用：agent-cost-upfront-quote-unreliable:c4, agent-cost-upfront-quote-unreliable:c5, agent-cost-upfront-quote-unreliable:c6

### 第 6 張
版型：table
小標籤：AI 自我估價
主標：讓 AI 自己估價？
幾乎所有模型都估太低
補充：研究把同一個 agent 換成估價員：可以 grep、find、cat、跑現有測試，不能改 code，最後回傳預估的 token 數。預測和實際的皮爾森相關（只看趨勢、不看絕對值），最佳也只有 0.39。
表列：表頭｜階段｜腦中的理想路徑（部落格示意）｜實際執行
表列：列一｜探索｜讀 2 個相關檔案｜讀十幾個檔案，其中一半無關
表列：列二｜修改｜一次改對｜改了又改，卡在自己寫出的 bug
表列：列三｜驗證｜測試一次通過｜反覆跑測試，吃進大量 error log
表列：列四｜收尾｜乾淨結束｜可能根本沒收斂，燒到上限為止
表列：所以呢｜它不缺算術能力，缺的是預測自己等一下會犯錯、會困惑、會鬼打牆的能力。
表列：不是prompt｜也不是 prompt 寫不好：拿掉專家示範再試（Sonnet 4.5 與 GPT-5.2），低估依然明顯。
圖註：0.39 是 Sonnet 4.5 預測 output token 的成績
引用：agent-cost-upfront-quote-unreliable:c1, agent-cost-upfront-quote-unreliable:c3, agent-cost-upfront-quote-unreliable:c11, agent-cost-upfront-quote-unreliable:c12, agent-cost-upfront-quote-unreliable:c13

### 第 7 張
版型：table
小標籤：估價成本
主標：有的模型，
估價比施工還貴
補充：估價本身也是一個在燒 token 的 agent 任務。下面是論文用的「預測成本 ÷ 實際任務成本」，也就是估價花費占做完任務花費的比例。
表列：橫條一｜GPT-5.2｜5%
表列：橫條二｜Sonnet 4.5｜32%
表列：橫條三｜Sonnet 4｜209%
表列：橫條四｜Sonnet 3.7｜229%
表列：基準線｜100%＝估價和做完任務一樣貴
表列：所以呢｜為了一個不準的估算，燒掉比做完任務還多的錢，那不如直接開工。
引用：agent-cost-upfront-quote-unreliable:c9, agent-cost-upfront-quote-unreliable:c10

### 第 8 張
版型：table
小標籤：預算防禦
主標：別追精準報價：
熔斷＋風險分級
補充：這兩招是從論文發現推導出的設計，不是論文提出的方法；門檻是起點，實際數字要用自己的軌跡校準。
表列：左標題｜執行中：動作感知熔斷器
表列：熔斷一｜最近 5 回合，對同一個檔案 view 或 modify 的比例高於 80%，單元測試仍未通過
表列：熔斷二｜連續 3 回合跑測試，traceback 文字相似度高於 90%
表列：熔斷三｜單次執行累計帳單觸及預算硬上限，例如 8 美元
表列：熔斷後｜熔斷後別直接回報失敗：保留執行狀態，整理一頁總結，請人類工程師介入
表列：右標題｜開工前：兩階段風險分級
表列：階段一｜派估價開銷低的模型快速探勘（以論文數據是 GPT-5.2，開銷約 5%），輸出低／中／高風險，不給具體金額
表列：階段二｜低風險就在背景執行；高風險跳出提示，請使用者自己設定停損金額
表列：為什麼｜分級只需要模型的排序大致可用，不需要絕對值準確
引用：c13, c14, agent-cost-upfront-quote-unreliable:c15, agent-cost-upfront-quote-unreliable:c16｜帶出限定條件：c13#1, c13#2, agent-cost-upfront-quote-unreliable:c15#1

### 第 9 張
版型：table
小標籤：冷靜濾鏡
主標：估價與熔斷的數字，
先打個折再用
表列：濾鏡一｜只測了單線、歷史只增不減的 agent 框架｜16,000 條軌跡全建立在 OpenHands 上；換成樹狀搜尋、RAG 式記憶檢索或多代理協作，token 的累積會完全不同，數字不能直接搬。
表列：濾鏡二｜估價實驗附了示範、次數有限｜prompt 裡附了一份人類專家寫的完整估價推理示範；受限於預算，每個模型在 500 題上各只做 3 次預測。
表列：濾鏡三｜成本只算錢，沒量延遲｜Sonnet 3.7 與 Sonnet 4 估價時花掉超過實際任務 2 倍的 token，時間大概也等比例拉長；讓使用者為一個估算多等 3 分鐘，在 UX 上可能不能接受。
引用：c1, agent-cost-upfront-quote-unreliable:c1, agent-cost-upfront-quote-unreliable:c3, agent-cost-upfront-quote-unreliable:c18｜帶出限定條件：c1#2, agent-cost-upfront-quote-unreliable:c1#1, agent-cost-upfront-quote-unreliable:c3#1, agent-cost-upfront-quote-unreliable:c3#2

### 第 10 張
版型：takeaway
小標籤：30 秒複習
先問的問題：同一題可能差 30 倍，agent 預算怎麼管？
主標：別追報價，
開工前分級、執行中熔斷
表列：帶走一｜多花不等於做得好｜成功率在中等成本那組達到高點；異常高的 token 消耗是故障訊號，不是努力訊號
表列：帶走二｜事前估價現階段做不準｜人標難度和實際花費的排名一致度只有 0.32，AI 自我估價最佳 0.39（滿分都是 1），而且幾乎所有模型都估太低
表列：帶走三｜用分級和熔斷管預算｜估價開銷低的模型先探勘分低／中／高風險；重複動作、同樣報錯、預算上限任一觸發就中斷
表列：來源｜來源：AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解
表列：連結｜完整拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money
表列：收藏標題｜存起來，下次設 agent 預算時對一下
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 技術文章
引用：c1, c3, c5, c13, agent-cost-upfront-quote-unreliable:c1, agent-cost-upfront-quote-unreliable:c15

## Threads 串文

### 正文
同一題、同一個模型，叫 coding agent 重跑 4 次：
最貴那次平均是最便宜那次的 2 倍，極端情況差到 30 倍。

而且多燒的 token，沒換到成功率。
一份拆了 16,000 條 SWE-bench 軌跡的研究，把同一題的 4 次執行依花費分成四組：
成功率在中等成本那組達到高點，最貴的兩組停滯，甚至往下掉。
最貴那幾次，對同一個檔案重複 view、重複 modify 的頻率急劇竄高。
不是深思熟慮，是鬼打牆。

那先報價呢？也不準。
人類專家標的難度，跟實際 token 消耗的排名一致度（Kendall τb）只有 0.32；
讓模型自己估，預測和實際的皮爾森相關最佳也只有 0.39，而且幾乎所有模型都估太低。
有的模型，估價花的錢比做完任務還多。

所以別追精準報價：開工前分低／中／高風險，執行中設熔斷。

你們的 agent 有設預算上限嗎？停損點是怎麼決定的？
引用：c1, c2, c3, c4, agent-cost-upfront-quote-unreliable:c1, agent-cost-upfront-quote-unreliable:c4, agent-cost-upfront-quote-unreliable:c9, agent-cost-upfront-quote-unreliable:c15｜帶出限定條件：agent-cost-upfront-quote-unreliable:c15#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 10 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：coding agent 的成本，同一題重跑可差 30 倍，事前也估不準；與其做精準報價，不如開工前做風險分級、執行中設熔斷。

冷靜看三點：
・16,000 條軌跡全在 OpenHands 這種單線、append-only 的框架上，數字不能直接搬；各組成功率是用混合效應迴歸（控制題目與模型）比的。
・熔斷器與兩階段分級是從論文發現推導出的設計，不是論文提出的方法；門檻是起點，要用自己的軌跡校準。
・估價實驗附了專家示範、每個模型只做 3 次預測，也沒量延遲。

完整拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money
同系列：AI 寫 code 的帳單，大頭不是寫 code
https://www.threads.com/@datasciocean/post/DgypUwHAYAL
引用：c1, c3, c13, agent-cost-upfront-quote-unreliable:c1, agent-cost-upfront-quote-unreliable:c3, agent-cost-upfront-quote-unreliable:c15, agent-cost-upfront-quote-unreliable:c18

## IG caption

AI 寫程式的成本：同一題重跑，帳單可差 30 倍？多燒的 token 沒換到成功率 👇

・鬼打牆：最貴的那幾次，是在鬼打牆，不是深思熟慮
・人類估價：想先估價？人標的難度，跟 AI 花費只有弱相關
・AI 自我估價：讓 AI 自己估價？幾乎所有模型都估太低
・估價成本：有的模型，估價比施工還貴
・預算防禦：別追精準報價：熔斷＋風險分級
・冷靜濾鏡：估價與熔斷的數字，先打個折再用

先收藏，下次設 agent 預算時拿出來對一下 📌
你們的 agent 有設預算上限嗎？停損點怎麼決定的？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/coding-agents-spend-your-money

#CodingAgent #AIAgent #LLM #AI工程師 #論文拆解

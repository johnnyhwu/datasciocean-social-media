# 貼文：ptc-vs-json-tool-calling-audit（zh-TW）

## IG 輪播（共 7 張）

### 第 1 張
版型：cover
小標籤：工具呼叫實測
主標：Agent 呼叫工具，
該用 JSON 還是寫程式？
補充：一篇測了 14 個模型的論文把兩派拿去對打。拆開數據後，三個模型崩盤其實是同一個換行 Bug。
表列：左標題｜JSON Tool Calling
表列：左說明｜每呼叫一個工具，就多花一次模型推論往返。
表列：左風險｜高並行超過 70 次，單一模型實測出現斷崖歸零。
表列：右標題｜寫程式碼呼叫（PTC）
表列：右說明｜把所有呼叫寫成一支 Python 腳本，一次送進去跑完。
表列：右亮點｜排除換行 Bug 後，新一代模型多半持平或領先。
引用：c1, c2, c3, c4, c6, c7

### 第 2 張
版型：context
小標籤：兩種做法
主標：差在逐輪往返，
還是一次寫完腳本
補充：The Bitter Lesson of Tool Calling 比較 JSON 與程式碼呼叫（PTC）兩種工具介面。
表列：上標題｜JSON：一輪只推一步
表列：上流程｜模型輸出 JSON 呼叫函式，系統執行完塞回對話，下一輪再叫下一個。
表列：上代價｜每多一次依序呼叫，就多花一次推論往返與延遲。
表列：下標題｜PTC：一次寫完腳本
表列：下流程｜提示詞先給型別化 Python 介面，模型寫一支腳本在子程序批次跑完。
表列：下特點｜14 個模型有 13 個連鎖延遲少一半，但 GPT-5 反而慢 2.8 倍。
表列：所以呢｜寫程式看似能省回合，但實測勝負其實先被一個低級 Bug 干擾了。
引用：c2, c6

### 第 3 張
版型：evidence
小標籤：拆開頭條數字
主標：三個模型慘跌，
全是同一個 \n 換行 Bug
補充：這三個模型寫多行 Python 時，把換行寫成字面 \n，腳本直接報語法錯、整題零分。
表列：崩盤標｜PTC 相對 JSON 準確率跌幅（309 題 BFCL v4）
表列：模型一｜GPT-4o
表列：數一｜-26.9%
表列：模型二｜GPT-5.4-mini
表列：數二｜-24.3%
表列：模型三｜GPT-4.1
表列：數三｜-19.8%
表列：排除標｜排除三個 Bug 模型後的真實分布
表列：排除後｜Anthropic 五個模型各世代全與 JSON 打平或小贏；OpenAI 最新三款 GPT-5.6 在 PTC 反超 4.2% 到 10.6%。
圖註：差異為 PTC 減 JSON 準確率，效應隨世代與 Bug 走。
引用：c3, c4

### 第 4 張
版型：evidence
小標籤：高並行實測
主標：並行呼叫破 70 次，
JSON 直接斷崖歸零
補充：作者把單次並行呼叫數推到 100，JSON 不是慢慢變差，是在 70 到 72 之間突然崩盤。
表列：斷崖標｜Claude Sonnet 5 實測：是否真的發出每筆呼叫
表列：點一｜JSON（N ≤ 70）
表列：值一｜100%
表列：點二｜JSON（N = 72）
表列：值二｜75%
表列：點三｜JSON（N = 100）
表列：值三｜0%
表列：點四｜PTC（N = 72 與 100）
表列：值四｜100%
表列：交叉標｜Token 成本損益平衡點：N ≈ 26
表列：交叉文｜低於 26 次時 PTC 夾帶介面碼較貴；超過 26 次後 JSON 反超（N=48 時 5,097 對 3,535 tokens）。
圖註：僅 Sonnet 5 單一模型量測，GPT-5.6-Sol 未崩潰。
引用：c7, c8｜帶出限定條件：c7#1

### 第 5 張
版型：table
小標籤：評測防雷清單
主標：讀評測論文別踩雷：
4 個常見實驗陷阱
補充：就算不信這篇論文的頭條分數，這四個評測盲點在自家測試一樣會踩到。
表列：陷阱一｜格式對 ≠ 任務完成｜BFCL 只比對函式名與參數，不驗證工具跑完的真實結果。
表列：陷阱二｜假回傳變成考心算｜Echo-return 只原樣包回參數，連鎖呼叫其實在考模型自己算中間值。
表列：陷阱三｜沒鎖資源就不公平｜沒用 stop middleware 攔住多一輪，PTC 會多賺一次看輸出修正的機會。
表列：陷阱四｜只看答案漏抓偷跑｜高並行任務要拆出「是否真的發出全部呼叫」，防模型靠記憶直接猜。
表列：所以呢｜評測任何 Agent 介面，先控齊推論次數與合規指標，再談準確率勝負。
引用：tool-calling-eval-design-traps:c1, tool-calling-eval-design-traps:c2, tool-calling-eval-design-traps:c3, tool-calling-eval-design-traps:c4, tool-calling-eval-design-traps:c5, tool-calling-eval-design-traps:c6｜帶出限定條件：tool-calling-eval-design-traps:c3#1

### 第 6 張
版型：table
小標籤：實戰選型表
主標：JSON 還是寫程式呼叫？
依任務性質直接選
補充：一次性寫完腳本會把邏輯壓成明確分支，適合封閉任務，開放判斷反而容易過度武斷。
表列：情境一｜封閉、明確對錯｜選 PTC｜數學、資料轉換、確定性 API 串接不需中途反思，程式碼決定性是優勢。
表列：情境二｜開放、模糊權衡｜選 JSON 或多輪 PTC｜需依真實中繼結果調整策略，步驟間要留自然語言判斷。
表列：情境三｜高並行獨立批次｜選 PTC｜迴圈不受單次回應長度上限影響（目前為單一模型證據）。
表列：轉傳｜傳給正在設計 Agent 工具介面的工程師
引用：c10, c11

### 第 7 張
版型：takeaway
小標籤：3 句帶走
先問的問題：Agent 呼叫工具，該選 JSON 還是寫程式？
主標：JSON vs. 程式碼呼叫，
3 件事先記起來
補充：沒有單一贏家，先看任務封閉度、並行門檻，再檢查評測有沒有混進軟體 Bug。
表列：帶走一｜先拆異常值再信頭條｜3 個模型共吃同一個換行 Bug，就能把整體平均整個拉偏。
表列：帶走二｜主動掃出並行斷崖｜別假設效能平滑衰退，高並行場景要實測自家模型的硬上限。
表列：帶走三｜封閉用腳本，開放留多輪｜確定性批次交給 PTC，模糊權衡留給 JSON 或多輪反思。
表列：來源｜來源：The Bitter Lesson of Tool Calling（arXiv:2608.06370v1）
表列：連結｜完整拆解與互動模擬器：datasciocean.com/paper-intro/bitter-lesson-tool-calling
引用：c1, c3, c7, c10, c11, tool-calling-eval-design-traps:c8, tool-calling-eval-design-traps:c10

## Threads 串文

### 正文
讓 Agent 寫 Python 呼叫工具（PTC），跟標準 JSON Tool Calling 相比差在哪？

一篇測了 14 個模型的論文把兩派拿去對打。
拆開數據才發現，GPT-4o、GPT-4.1、GPT-5.4-mini 慘跌 19.8% 到 26.9%，全是同一個軟體 Bug：
多行腳本把換行寫成字面 \n，跑進子程序直接報語法錯拿零分。

排除這三個後，Anthropic 五個模型各世代都跟 JSON 打平或小贏，
OpenAI 最新三款 GPT-5.6 在 PTC 領先 4.2% 到 10.6%。

全篇最站得住腳的發現藏在高並行測試：
Claude Sonnet 5 單次並行超過 70 次，JSON 在 72 次掉到 75%，100 次歸零；
PTC 兩處都穩拿 100%，Token 成本約在並行 26 次交叉。

另外四個評測防雷也值得記：格式對不等於解題對、假回傳變考心算、比介面要先鎖資源、高並行要拆出合規指標。

你們的 Agent 呼叫工具，目前還是純 JSON，還是開始讓它寫腳本批次跑了？
引用：c1, c2, c3, c4, c6, c7, c8, tool-calling-eval-design-traps:c1, tool-calling-eval-design-traps:c2, tool-calling-eval-design-traps:c3, tool-calling-eval-design-traps:c4, tool-calling-eval-design-traps:c6｜帶出限定條件：c7#1

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 7 張圖，沒有逐張串文）

### 最後一則（置頂）
帶走一句：封閉確定性與高並行批次適合寫程式呼叫；需要依真實結果做模糊權衡，留給 JSON 或多輪反思。

照著做之前先記兩條邊界：
・高並行斷崖僅在 Claude Sonnet 5 單一模型量測（GPT-5.6-Sol 在 N=100 未崩潰），不可直接外推全模型。
・論文對 JSON 中間步驟是否共用 echo-return 並未單句明寫，但圖說與附錄均指向共用同一套 stub。

完整拆解與 14 模型互動過濾器：
datasciocean.com/paper-intro/bitter-lesson-tool-calling
引用：c6, c7, c10, c11, tool-calling-eval-design-traps:c3

## IG caption

Agent 呼叫工具該用 JSON 還是寫 Python？三個崩盤全是換行 Bug 👇

・評測防雷清單：讀評測論文別踩雷：4 個常見實驗陷阱
・實戰選型表：JSON 還是寫程式呼叫？依任務性質直接選

第 6 張選型表可直接截圖轉給正在設計 Agent 工具介面的工程師 📌
你們的 Agent 目前用純 JSON 還是寫腳本呼叫工具？留言聊聊 👇
完整拆解與互動模擬器：datasciocean.com/paper-intro/bitter-lesson-tool-calling

#AIAgent #ToolCalling #LLM #程式設計 #AI工程師

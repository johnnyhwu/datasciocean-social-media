# 貼文：bash-add-ons-no-detectable-gain（zh-TW）

## IG 輪播（共 8 張）

### 第 1 張
版型：cover
主標：在 Bash 上再加工具，
分數看不出好處
補充：在 Bash 之外再給 typed tools（預先定義好的專用函式），或讓 agent 自造工具：分數看不出好處，token 多半變多。但看不出差異，不等於沒有差異。
表列：分數標題｜在 Bash 上再加 typed tools，分數相對純 Bash
表列：分數一｜TheAgentCompany｜−0.6
表列：分數二｜APEX-Agents｜−0.2
表列：分數註｜單位是百分點；兩個都落在誤差範圍內，看不出差別
表列：token 標題｜每題總 token（TheAgentCompany／Opus-4.8）
表列：token｜純 Bash｜264k｜Bash＋typed tools｜569k
引用：c1, c3, c6, c9

### 第 2 張
版型：recap
主標：前情提要與這一則重點
系列第 1 則：拿掉 60 個專用工具，只給 AI 一個 Bash｜細節：同模型、同考題，只給 Bash 分數更高、token 更少；方向可信，幅度別照搬
系列第 2 則：讓 500 筆資料進上下文，之後每一輪都在付錢｜細節：Bash 與 PTC 省 token，關鍵是讓中間資料留在模型外；兩者差在能碰到什麼
系列第 3 則：在 Bash 上再加工具，看不出分數好處｜細節：看不出差異不等於沒有差異；有 exec 時 typed tool 不能單獨當權限邊界（這一則）
引用：結構

### 第 3 張
版型：context
小標籤：成績單
主標：加 typed tools、加自造腳本，
四個區間都跨過 0
補充：配對分數差：同一題、同一模型，兩種介面的分數相減再取平均，單位是百分點。橫線是 bootstrap 信賴區間，跨過 0 就分不出好壞。
表列：軸｜配對分數差（百分點）：0 ＝ 和純 Bash 一樣
表列：範圍一｜加 typed tools · TheAgentCompany｜−0.6｜−3.0｜+1.9
表列：範圍二｜加 typed tools · APEX-Agents｜−0.2｜−2.4｜+1.9
表列：範圍三｜加自造腳本 · TheAgentCompany｜−1.6｜−3.6｜+0.3
表列：範圍四｜加自造腳本 · APEX-Agents｜−0.2｜−2.4｜+2.0
表列：所以呢｜自造腳本是 shell 加一個持久資料夾，prompt 鼓勵 agent 把常用步驟寫成可重用腳本；這個介面額外加了專屬的 prompt 指示。
引用：c2, c3, c5, c6, c7, c8｜帶出限定條件：c3#1

### 第 4 張
版型：table
小標籤：反轉
主標：看不出差異，
不等於沒有差異
補充：以這些區間的寬度，這個實驗只能排除大於約 2 到 3 個百分點的好處；信賴區間是對任務取樣，比這小的效果，它不能證明也不能否定。
表列：類比標題｜打個比方：一個只能量到正負 2 公斤的體重計
表列：類比一｜吃了一餐，多了 0.5 公斤
表列：類比二｜它顯示不出來
表列：類比三｜不代表沒變重，只是雜訊比變化本身大
表列：所以呢｜似乎每個「任務乘模型」只跑一次（blog 的推論，論文未說明）：配對數 348 ＝ 174 × 2、960 ＝ 480 × 2，單次執行的隨機性沒有被單獨量化。
引用：c1, c8, c12, c13, c14｜帶出限定條件：c8#1

### 第 5 張
版型：table
小標籤：代價
主標：分數沒看到好處，
token 卻多半變多
表列：卡一標題｜token 多半變多
表列：卡一內文｜TheAgentCompany／Opus-4.8：純 Bash 264k → Bash+Tool 569k。八格裡只有加自造腳本那一格（249k）比純 Bash 便宜，論文也列為唯一例外。
表列：卡二標題｜剩下的 shell 呼叫沒有更可靠
表列：卡二內文｜shell 呼叫失敗率，Bash+Tool 對純 Bash：10.8% 對 7.9%（TheAgentCompany）、9.3% 對 4.4%（APEX-Agents）。
表列：卡三標題｜這份資料裡，自造工具看不到價值
表列：卡三內文｜TheAgentCompany 上 Opus-4.8 造了 21 個工具，12 個被再用到；有呼叫自造工具的任務，相對純 Bash 的平均分數差是 −0.6（TheAgentCompany）與 +0.1 個百分點（APEX-Agents），兩個模型合併計算。
引用：c1, c9, c10, c11｜帶出限定條件：c1#1, c11#1

### 第 6 張
版型：table
小標籤：權限邊界
主標：agent 有 exec 時，
typed tool 不能單獨當權限邊界
補充：exec 是讓 agent 執行 shell 指令的工具。typed tools 加 exec 是常見架構，也就是論文的 Bash+Tool：比只有 typed tools 好很多，和純 Bash 沒有可偵測的差別。
表列：起點｜agent
表列：路一｜typed tool｜照工具的限制呼叫
表列：路二｜exec 裡的 curl｜直接打同一個 API，繞過限制
表列：終點｜同一個 API
表列：所以呢｜選 typed tools 的目的若是權限控管或稽核，就要確保 exec 拿不到同樣的憑證與網路路徑（blog 的推論）。
表列：沒測到｜論文沒有測：typed tool 的輸出有沒有整理、重複執行的穩定度、權限管控與稽核。
引用：c15, c16, c17｜帶出限定條件：c1#2

### 第 7 張
版型：table
小標籤：存起來 · 三問檢查法
主標：評估任何「A 贏 B」，
存下這 3 個問題
表列：問一｜基準線是誰設計的？｜提案者自己做的基準線，要先假設它沒被調到最好
表列：問二｜有沒有被投入同等的力氣？｜同樣的 prompt 調校、超參數搜尋、工具覆蓋範圍
表列：問三｜有沒有另一個來源的基準線可以交叉驗證？｜兩個來源的差距差很多，代表基準線品質在影響結果
表列：所以呢｜報告結果時，把「同一個條件下只差一個變因」的兩組數字挑出來，那組才是方法本身的功勞。
引用：baseline-who-built-it:c9, baseline-who-built-it:c10, baseline-who-built-it:c12

### 第 8 張
版型：takeaway
先問的問題：在 Bash 上再加東西，值得嗎？
主標：看不出好處，也還沒被否定
表列：帶走一｜加 typed tools、自造工具，分數看不出好處｜四個區間都跨過 0，token 多半變多
表列：帶走二｜看不出差異，不等於沒有差異｜只能排除大於約 2 到 3 個百分點的好處
表列：帶走三｜評估「A 贏 B」，先問 3 個問題｜基準線誰設計的、有沒有同等力氣、有沒有另一個來源可交叉驗證
表列：來源｜論文：Is Bash All You Need?（Microsoft、CMU）
表列：連結｜完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
表列：收藏標題｜下次讀實驗結果前，先收藏這篇
表列：收藏內文｜追蹤 @datasciocean，每天拆一篇 AI 論文
引用：c1, c8, c9, baseline-who-built-it:c9, baseline-who-built-it:c10

## Threads 串文

### 正文
在 Bash 上再加 typed tools，分數會變高嗎？

相對純 Bash 的配對分數差（百分點）：
加 typed tools：TheAgentCompany −0.6 [−3.0, +1.9]、APEX-Agents −0.2 [−2.4, +1.9]
加自造腳本：TheAgentCompany −1.6 [−3.6, +0.3]、APEX-Agents −0.2 [−2.4, +2.0]
四個區間都跨過 0，看不出差異；token 多半變多，例如 264k 變 569k（TheAgentCompany／Opus-4.8，純 Bash 對 Bash+Tool）。

但看不出不等於沒有：以區間寬度，只能排除大於約 2 到 3 個百分點的好處。

評估任何「A 贏 B」，先問三件事：基準線是誰設計的、有沒有被投入同等的力氣、有沒有另一個來源的基準線可以交叉驗證。

你們的 agent 有 exec 嗎？typed tools 還當權限邊界用嗎？
引用：c1, c6, c7, c8, c9, baseline-who-built-it:c9, baseline-who-built-it:c10

（Threads 這則是輪播：正文下附與 IG 相同順序的全部 8 張圖，沒有逐張串文）

### 最後一則（置頂）
Is Bash All You Need? 在 Bash 上加 typed tools 或自造工具都看不出分數好處；但能排除的只是大於約 2 到 3 pp 的好處。

要注意三件事：
1. token 變多有一個例外：TheAgentCompany／Opus-4.8 的 Bash+Synthesis 比純 Bash 便宜。
2. 似乎每個任務乘模型只跑一次（blog 的推論），單次執行的隨機性沒有被單獨量化。
3. 論文沒有報告重複執行同一任務的變異；有做輸出整理的 typed tool 能不能帶來穩定度，論文既沒有支持也沒有反駁。

完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
同系列：拿掉 60 個專用工具，只給 AI 一個 Bash
https://www.threads.com/@datasciocean/post/Dgco7SYgYCS
同系列：讓 500 筆資料進上下文，之後每一輪都在付錢
https://www.threads.com/@datasciocean/post/DggaHUTH50G
引用：c1, c8, c9, c14, c16

## IG caption

在 Bash 上再加 typed tools，分數看不出好處、token 多半變多？先別急著下結論

・反轉：看不出差異，不等於沒有差異
・代價：分數沒看到好處，token 卻多半變多
・權限邊界：agent 有 exec 時，typed tool 不能單獨當權限邊界
・存起來 · 三問檢查法：評估任何「A 贏 B」，存下這 3 個問題

圖片來源：第 3 張（表 9）、第 5 張（表 5）改繪自原始論文的圖表

先收藏，下次讀「A 贏 B」的實驗結果時拿出來對一下 📌
你們的 agent 有給 exec 嗎？typed tools 還當權限邊界用嗎？留言聊聊 👇
完整白話拆解：datasciocean.com/paper-intro/is-bash-all-you-need

#BashAgent #AIAgent #實驗設計 #AI工程師 #論文拆解

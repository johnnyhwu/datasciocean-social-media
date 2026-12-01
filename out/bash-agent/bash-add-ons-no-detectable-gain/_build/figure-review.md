# 重製圖審查材料：bash-add-ons-no-detectable-gain

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 3 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/bash-agent/bash-add-ons-no-detectable-gain/ig/03.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：context
  - 小標籤：成績單
  - 主標：加 typed tools、加自造腳本，
四個區間都跨過 0
  - 補充：配對分數差：同一題、同一模型，兩種介面的分數相減再取平均，單位是百分點。橫線是 bootstrap 信賴區間，跨過 0 就分不出好壞。
  - 表列：軸｜配對分數差（百分點）：0 ＝ 和純 Bash 一樣
  - 表列：範圍一｜加 typed tools · TheAgentCompany｜−0.6｜−3.0｜+1.9
  - 表列：範圍二｜加 typed tools · APEX-Agents｜−0.2｜−2.4｜+1.9
  - 表列：範圍三｜加自造腳本 · TheAgentCompany｜−1.6｜−3.6｜+0.3
  - 表列：範圍四｜加自造腳本 · APEX-Agents｜−0.2｜−2.4｜+2.0
  - 表列：所以呢｜自造腳本是 shell 加一個持久資料夾，prompt 鼓勵 agent 把常用步驟寫成可重用腳本；這個介面額外加了專屬的 prompt 指示。

### 原圖 is-bash-all-you-need/table9.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/is-bash-all-you-need/table9.png
- blog 圖說原文（不是主張）：表 9 — 各介面兩兩比較的配對分數差，正數代表前者較好，括號內為 95% bootstrap 信賴區間（來源：原始論文 Table 9。）
- 附這張圖的主張：c6, c7

### 這張引用的主張（圖要以它們為準）
- **c2**（設計參數）：論文〈Is Bash All You Need? An Empirical Study of Tool Interfaces for Enterprise Digital Worker Agents〉（Microsoft、CMU）比的是企業 agent 的工具介面（tool interface），也就是 agent 用什麼方式對環境下動作：一端是 typed tool，預先定義好名稱與參數格式的函式，模型一次呼叫一個；另一端是直接給一個 bash shell（命令列），讓模型自己寫指令。論文作者用同一個模型、同一份任務文字、同一份基礎 prompt、同一套停止條件，只改變「agent 能怎麼動手」
- **c3**（設計參數）：這裡比較的三種介面：Bash 只有 shell；Bash+Tool 是 shell 加 typed tools，兩者並存，agent 自己選；Bash+Synthesis 是 shell 加一個持久資料夾，prompt 鼓勵 agent 把常用步驟寫成可重用腳本，後續任務直接呼叫，任務依序執行，資料夾會保留
  - 限定條件 c3#1：Bash+Synthesis 額外加了介面專屬的 prompt 指示，Bash 與 Bash+Tool 共用同一份基礎 prompt
- **c5**（設計參數）：配對分數差是同一題、同一模型、兩種介面的分數相減，再對所有題取平均，單位 pp 是百分點；信賴區間用 bootstrap 算，是從配對任務重複抽樣、重算平均差，看結果散布的範圍
- **c6**（實驗結果）：加 typed tools（Bash+Tool − Bash）的配對分數差：TheAgentCompany −0.6 pp [−3.0, +1.9]，APEX-Agents −0.2 pp [−2.4, +1.9]
- **c7**（實驗結果）：加自造腳本（Bash+Synthesis − Bash）的配對分數差：TheAgentCompany −1.6 pp [−3.6, +0.3]，APEX-Agents −0.2 pp [−2.4, +2.0]
- **c8**（部落格考證）：這四個區間都跨過 0，看不出差異；但「看不出」不等於「證明沒有」：以這些區間的寬度，這個實驗只能排除大於約 2 到 3 pp 的好處，比這小的效果它量不出來
  - 限定條件 c8#1：似乎每個「任務乘模型」只跑一次（blog 的推論，論文未說明），信賴區間是對任務取樣，「看不出差異」的那幾組結論能排除的效果大小因此有限

## 第 5 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/bash-agent/bash-add-ons-no-detectable-gain/ig/05.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：代價
  - 主標：分數沒看到好處，
token 卻多半變多
  - 表列：卡一標題｜token 多半變多
  - 表列：卡一內文｜TheAgentCompany／Opus-4.8：純 Bash 264k → Bash+Tool 569k。八格裡只有加自造腳本那一格（249k）比純 Bash 便宜，論文也列為唯一例外。
  - 表列：卡二標題｜剩下的 shell 呼叫沒有更可靠
  - 表列：卡二內文｜shell 呼叫失敗率，Bash+Tool 對純 Bash：10.8% 對 7.9%（TheAgentCompany）、9.3% 對 4.4%（APEX-Agents）。
  - 表列：卡三標題｜這份資料裡，自造工具看不到價值
  - 表列：卡三內文｜TheAgentCompany 上 Opus-4.8 造了 21 個工具，12 個被再用到；有呼叫自造工具的任務，相對純 Bash 的平均分數差是 −0.6（TheAgentCompany）與 +0.1 個百分點（APEX-Agents），兩個模型合併計算。

### 原圖 is-bash-all-you-need/table5.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/is-bash-all-you-need/table5.png
- blog 圖說原文（不是主張）：表 5 — Bash+Synthesis 相對 Bash 的配對差，依該任務有沒有呼叫自造工具分組，兩個模型合併計算（來源：原始論文 Table 5。）
- 附這張圖的主張：c11

### 這張引用的主張（圖要以它們為準）
- **c1**（部落格判斷）：在 Bash 上再加東西，沒看到分數好處：typed tools 與自造工具都只是讓 token 變多；但「看不出差異」不等於「沒有差異」，加 typed tools 或自造工具在分數上「看不出差異」，能排除的只是「大於約 2 到 3 pp 的好處」，比這小的效果，這個實驗不能證明也不能否定
  - 限定條件 c1#1：token 變多有一個例外：八格裡只有 TheAgentCompany／Opus-4.8 的 Bash+Synthesis 比純 Bash 便宜，論文自己也把它列為唯一例外
  - 限定條件 c1#2：這篇沒有量測 typed tool 的輸出整理、權限控管、稽核，這些好處不在分數裡，不能視為被否定
- **c9**（實驗結果）：加了東西之後，每題總 token 多半變多，例如 TheAgentCompany／Opus-4.8 從 Bash 的 264k 變成 Bash+Tool 的 569k；八格裡只有 TheAgentCompany／Opus-4.8 的 Bash+Synthesis（249k）比純 Bash 便宜，論文自己也把它列為唯一例外，其餘都是 token 變多
- **c10**（實驗結果）：有了 typed tools，剩下的 shell 呼叫沒有更可靠：shell 呼叫的失敗率 Bash+Tool 對純 Bash 是 10.8% 對 7.9%（TheAgentCompany）、9.3% 對 4.4%（APEX-Agents）；加 typed tools 只是少用 shell，剩下的沒變好
- **c11**（實驗結果）：Opus-4.8 在 TheAgentCompany 創造了 21 個工具，其中 12 個在後續任務再被用到；有呼叫自造工具的任務，相對純 Bash 的平均分數差是 −0.6 pp（TheAgentCompany）與 +0.1 pp（APEX-Agents），APEX-Agents 的 token 中位數還多 31.4k；這份資料裡看不到自造工具的價值
  - 限定條件 c11#1：有沒有呼叫自造工具的分組比較，是兩個模型合併計算（來源：圖說）

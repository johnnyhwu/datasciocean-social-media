# 重製圖審查材料：taste-privileged-teacher-distillation

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 4 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-privileged-teacher-distillation/ig/04.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：成績單
  - 主標：沒見過的工程題，
選對率 30.0% → 47.9%
  - 補充：390 道工程題依任務切成兩份，在一份上訓練、另一份上測試；學生考的都是訓練時沒見過的任務。
  - 表列：圖例一｜基礎模型 Qwen3.6-27B
  - 表列：圖例二｜學生
  - 表列：組一｜嚴格準確率：兩種順序都答對｜30.0%｜47.9%
  - 表列：組二｜平均準確率：兩種順序各算一次｜42.7%｜62.4%
  - 表列：所以呢｜放進工程題排名：和 GLM-5.2 的 47.9% 相當，高於 Claude Opus 5 的 46.7%，低於 GPT-5.6 Sol 的 56.9%。
  - 圖註：這一張與下一張的數字，目前只能當方向性的訊號

### 原圖 tasteful-agent/figure7.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/figure7.png
- blog 圖說原文（不是主張）：圖 7 — 蒸餾結果。左圖：在 390 題 held-out 工程題上，蒸餾後的學生準確率高於基礎模型，虛線是 GPT-5.6 Sol 的 56.9%；右圖：在 held-out 的 SWE-bench Pro 任務上，使用學生建議的執行 agent 成功率達到上限（虛線長條，也就是每個岔路口建議都正確）的大部分。（來源：原始論文 Figure 7。）
- 附這張圖的主張：c11

### 這張引用的主張（圖要以它們為準）
- **c4**（設計參數）：訓練資料是 Taste-Bench 502 題中的 390 道工程題，依任務切成兩份（各 195 題），學生在一份上訓練、在另一份上測試，所以測試題的任務學生訓練時沒見過（held-out）；兩份的結果合併成 390 題的成績
- **c11**（實驗結果）：在學生沒見過的那份工程題上（兩份合併共 390 題），嚴格準確率（A、B 兩種順序都答對才算對）從基礎模型的 30.0% 升到學生的 47.9%；平均準確率（兩順序各算一次）從 42.7% 升到 62.4%
  - 限定條件 c11#1：校準這一步直接用了標準答案，正文沒提、只在附錄寫到；論文也沒有報告校準前後的準確率差異
  - 限定條件 c11#2：後面兩個訓練實驗的數字，目前只能當方向性的訊號
  - 限定條件 c11#3：推理裡的轉述擋不到，學生學到的有多少是真判斷，要看沒見過的那份題目上的結果
- **c14**（部落格考證）：學生的 47.9% 放在工程題排名上：低於 GPT-5.6 Sol 的 56.9% 與 GPT-5.6 Terra 的 50.0%，和 GLM-5.2 的 47.9% 相當，高於 Claude Opus 5 的 46.7%；基礎模型的 30.0% 則略低於 GPT-5.4 Nano 的 32.1%
  - 限定條件 c14#1：後面兩個訓練實驗的數字，目前只能當方向性的訊號
- **c3**（設計參數）：做法是讓一個「偷看過答案」的老師（privileged teacher，輸入裡多了學生拿不到的正確答案）寫出解題推理，再訓練一個「沒看過答案」的學生，在自己的輸入下寫出同樣的推理與選擇。老師和學生是同一個基礎模型 Qwen3.6-27B（凍結，用 LoRA 訓練額外加上的小型低秩矩陣），差別只在輸入：老師的輸入是題目加 demonstration（寫明這個岔路口正確的做法是哪個候選、要避開另一個），學生的輸入是題目本身，跟評測時受測模型看到的一模一樣

## 第 5 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-privileged-teacher-distillation/ig/05.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：幫別人做
  - 主標：學生給建議，
另一個 agent 成功率 14.6% → 33.7%
  - 補充：學生不親自寫程式，只在每個岔路口給一則建議；另一個固定的 agent 讀完建議，再去做 41 個沒見過的任務。
  - 表列：圖例｜SWE-bench Pro 任務成功率
  - 表列：橫條一｜沒有建議｜14.6%
  - 表列：橫條二｜學生選的建議｜33.7%
  - 表列：橫條三｜上限：每個岔路口都給正確候選｜39.0%
  - 表列：所以呢｜學生在 98 個岔路口選對 77 個（78.6%）；成功率提升約達上限的 78%（19.1 / 24.4）。

### 原圖 tasteful-agent/figure7.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/figure7.png
- blog 圖說原文（不是主張）：圖 7 — 蒸餾結果。左圖：在 390 題 held-out 工程題上，蒸餾後的學生準確率高於基礎模型，虛線是 GPT-5.6 Sol 的 56.9%；右圖：在 held-out 的 SWE-bench Pro 任務上，使用學生建議的執行 agent 成功率達到上限（虛線長條，也就是每個岔路口建議都正確）的大部分。（來源：原始論文 Figure 7。）
- 附這張圖的主張：taste-advice-deployment-gap:c6

### 這張引用的主張（圖要以它們為準）
- **taste-advice-deployment-gap:c3**（設計參數）：流程：41 個 held-out 任務事先已有 98 個岔路口，岔路口與兩個候選的文字是造題流程從這些任務的舊執行挖出來的；學生對每個岔路口選一個候選（建議由沒有訓練過這個任務的那個學生產生），每個岔路口寫成一則建議筆記（情境、要避開的候選、要採用的候選），所有筆記放在 executor 的第一則訊息裡、問題描述之前；executor 獨立完成整個任務，用官方 SWE-bench Pro 的測試判定 patch 是否被接受
- **taste-advice-deployment-gap:c6**（實驗結果）：41 個沒見過的 SWE-bench Pro 任務、同一個固定的 executor：沒有建議的成功率 14.6%，每個岔路口都給正確候選的成功率 39.0%，給學生選的候選的成功率 33.7%
  - 限定條件 taste-advice-deployment-gap:c6#1：岔路口與候選是事先從同一任務的舊執行挖出來的，這個實驗測的是「有了現成的候選對，建議有沒有用」，不是「agent 遇到新任務時，自己判斷」
  - 限定條件 taste-advice-deployment-gap:c6#2：這 41 個任務都是「至少挖出一個岔路口」的任務，等於只挑了確實有決策分歧的任務
  - 限定條件 taste-advice-deployment-gap:c6#3：後面兩個訓練實驗的數字，目前只能當方向性的訊號
- **taste-advice-deployment-gap:c7**（部落格考證）：正確建議對沒建議的差距是 24.4 個百分點，論文把它當作這種建議的上限；學生建議的差距是 19.1 個百分點，約達上限的 78%（19.1 / 24.4）。學生在這 98 個岔路口中選對 77 個（78.6%）
  - 限定條件 taste-advice-deployment-gap:c7#1：岔路口與候選是事先從同一任務的舊執行挖出來的，這個實驗測的是「有了現成的候選對，建議有沒有用」，不是「agent 遇到新任務時，自己判斷」

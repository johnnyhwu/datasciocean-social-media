# 重製圖審查材料：taste-bench-frontier-results

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 4 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-bench-frontier-results/ig/04.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：成績單
  - 主標：14 個前沿模型，最高 59.7%，
沒有模型接近解完
  - 補充：計分照第 1 則：對調順序考兩次、兩次都答對才算對，亂猜的基準線是 25%。
  - 表列：圖例｜Taste-Bench 準確率（Average）
  - 表列：橫條一｜GPT-5.6 Sol｜59.7%
  - 表列：橫條二｜GPT-5.5｜59.5%
  - 表列：橫條三｜Claude Opus 5｜55.5%
  - 表列：基準｜亂猜的基準線｜25%
  - 表列：所以呢｜Average 是工程、研究兩類各算再 1:1 平均：工程 56.9%、研究 62.5%。502 題直接合併算，GPT-5.6 Sol 是 58.2%。

### 原圖 tasteful-agent/table4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/table4.png
- blog 圖說原文（不是主張）：表 3 — 14 個模型的完整結果。P 與 D 代表平行與繞路，Eng 與 Res 代表工程與研究；Unparsed 是 1,004 次作答中無法解析出答案的次數。（來源：原始論文 Table 4。）
- 附這張圖的主張：c5, c6

### 這張引用的主張（圖要以它們為準）
- **c1**（實驗結果）：14 個前沿模型在 Taste-Bench 上最高只有 59.7%（隨機基準 25%），沒有模型接近解完；而且決定性證據出現得越晚，模型越答不準
  - 限定條件 c1#1：59.7% 是 Average：工程 56.9%、研究 62.5% 取 1:1 平均；同一模型用 502 題直接合併算的嚴格準確率是 58.2%
- **c4**（數學推導）：計分方式：每一題都考兩次、把 A、B 的順序對調，兩次都答對才算對，無法解析出答案的回應算錯；在這個計分下，每次各 1/2 機率亂猜的隨機基準線是 25%，永遠選同一個位置是 0%
- **c5**（部落格考證）：標題的 59.7% 是 Average：研究類與工程類各自算嚴格準確率後取 1:1 平均（研究只有 112 題、工程有 390 題，兩個領域各占一半權重）。以 GPT-5.6 Sol 驗算：502 題直接合併的嚴格準確率是 292/502 = 58.2%；工程 56.9%、研究 62.5%，取 1:1 平均得 59.7%
- **c6**（實驗結果）：14 個模型的準確率（Average）：最好的 GPT-5.6 Sol 59.7%，其次 GPT-5.5 59.5%、Claude Opus 5 55.5%；隨機基準 25%，沒有模型接近解完
  - 限定條件 c6#1：排名後段的 Grok 4.20 Reasoning、GPT-5.4 Mini、GPT-5.4 Nano 分別有 459、112、93 次（共 1,004 次）作答無法解析而被計為答錯，分數混入了格式遵循的因素
  - 限定條件 c6#2：59.7% 是 Average：工程 56.9%、研究 62.5% 取 1:1 平均；同一模型用 502 題直接合併算的嚴格準確率是 58.2%

## 第 5 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-bench-frontier-results/ig/05.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：越晚越難
  - 主標：決定性的證據出現得越晚，
模型越答不準
  - 補充：每一題依「要看到多遠的未來，才能確定答案」分成四級。
  - 表列：圖例｜14 個模型的平均準確率
  - 表列：橫條一｜前綴裡已經有決定性的事實｜62.3%
  - 表列：橫條二｜前綴裡的線索合起來就夠｜42.9%
  - 表列：橫條三｜岔路口後第一個觀察就確定｜31.5%
  - 表列：橫條四｜要做更多工作才確定｜21.0%
  - 圖註：標註者 GPT-5.5 看過正確答案才判斷；最後一級由兩級合併

### 原圖 tasteful-agent/table6.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/table6.png
- blog 圖說原文（不是主張）：表 5 — 每個模型在各時間跨度等級的準確率。準確率要求兩種呈現順序都答對。（來源：原始論文 Table 6。）
- 附這張圖的主張：c11

### 這張引用的主張（圖要以它們為準）
- **c10**（設計參數）：論文替每一題標註時間跨度（要看到多遠的未來，才能確定正確答案），分成四級：in prefix（前綴裡已經有決定性的事實）158 題、inferable（前綴裡的線索合起來就足以判斷）219 題、next step（岔路口之後的第一個觀察結果就能確定）56 題、more work（要做完一次本地檢查，或更長的後續工作才能確定）69 題。標註者是 GPT-5.5，它讀題目、前綴、兩個候選以及正確答案來判斷
  - 限定條件 c10#1：more work 是原本最高的兩級合併而成；更長後續工作才確定的最高級只有 13 題，單獨拆出來樣本太少，所以合併
- **c11**（實驗結果）：14 個模型的平均準確率，隨時間跨度等級升高依序是 62.3%、42.9%、31.5%、21.0%：證據已經在前綴裡的題平均答對 62.3%，要做更多工作才看得出答案的題只剩 21.0%，越晚才看得出答案的題越難
  - 限定條件 c11#1：排名後段的 Grok 4.20 Reasoning、GPT-5.4 Mini、GPT-5.4 Nano 分別有 459、112、93 次（共 1,004 次）作答無法解析而被計為答錯，分數混入了格式遵循的因素
  - 限定條件 c11#2：時間跨度的標註者是 GPT-5.5，它讀題目、前綴、兩個候選以及正確答案來判斷

## 第 6 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-bench-frontier-results/ig/06.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：最難的題
  - 主標：工程題裡最難的是「繞路」：
要比當時的 agent 更早看出會失敗
  - 補充：岔路口有兩種來源：兩次獨立嘗試走向不同方向是「平行」；同一次嘗試走錯後自己改正是「繞路」。
  - 表列：欄一｜工程
  - 表列：欄二｜研究
  - 表列：列一｜平行
  - 表列：列二｜繞路
  - 表列：平行工程｜58.1%｜124 題
  - 表列：平行研究｜50.9%｜48 題
  - 表列：繞路工程｜35.9%｜266 題
  - 表列：繞路研究｜50.8%｜64 題
  - 表列：格子標題｜14 個模型的平均準確率
  - 表列：所以呢｜題目怎麼造（平行／繞路）的差距，大於工程還是研究的差距；繞路工程題最難，只有 35.9%。

### 原圖 tasteful-agent/table4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/table4.png
- blog 圖說原文（不是主張）：表 3 — 14 個模型的完整結果。P 與 D 代表平行與繞路，Eng 與 Res 代表工程與研究；Unparsed 是 1,004 次作答中無法解析出答案的次數。（來源：原始論文 Table 4。）
- 附這張圖的主張：c7

### 這張引用的主張（圖要以它們為準）
- **c3**（設計參數）：岔路口有兩個來源：parallel（平行軌跡）是兩次獨立嘗試走向不同方向；detour（繞路軌跡）是同一次嘗試裡 agent 走錯後自己改正。502 題分成四格：平行工程 124、繞路工程 266、平行研究 48、繞路研究 64
- **c7**（實驗結果）：哪一類題最難：14 個模型平均，平行工程 58.1%、平行研究 50.9%、繞路研究 50.8%、繞路工程 35.9%；構造（parallel／detour）的差距大於領域（工程／研究）的差距，繞路工程題最難
  - 限定條件 c7#1：排名後段的 Grok 4.20 Reasoning、GPT-5.4 Mini、GPT-5.4 Nano 分別有 459、112、93 次（共 1,004 次）作答無法解析而被計為答錯，分數混入了格式遵循的因素
- **c8**（部落格推論）：為什麼難度差這麼多，blog 的推論是：parallel 測的是「兩條分支裡誰的方向比較好」，兩條路都是 agent 真的走完的；detour 測的是「能不能比當時行動的 agent 更早看出這個方向會失敗」，這需要預見後果，而不是比較兩個結果
- **taste-fork-outcome-labels:c7**（設計參數）：岔路口有兩個來源。parallel（平行軌跡）是兩次獨立嘗試走向不同方向：在同一個任務裡挑一次成功、一次失敗的嘗試配成一對，出題模型（generator，這裡是 GPT-5.6 Sol）讀完兩份完整軌跡找出岔路口，成功那次在岔路口之前的部分當作前綴，兩個方向各寫成一段簡短、中性的描述當作兩個候選，成功的那條分支就是答案；它抓的是 agent 一路都沒發現的錯誤
- **taste-fork-outcome-labels:c8**（設計參數）：detour（繞路軌跡）是同一次嘗試裡 agent 走錯後自己改正：generator 讀一份完整軌跡和它的結果，依序找出「agent 選了某個方向、觀察到的失敗讓這個方向結束、agent 改走另一個方向並完成任務」；岔路口放在 agent 開始走被放棄方向的前一步，兩個候選是被放棄的方向和後來的改正，改正的方向是答案。這個構造測的是受測模型能不能比當時行動的 agent 更早看出失敗
  - 限定條件 taste-fork-outcome-labels:c8#1：blog 的推論（不是論文原文）：detour 標籤的可信度，比 parallel 更依賴 generator 的規則與後面的過濾

## 第 7 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/out/tasteful-agent/taste-bench-frontier-results/ig/07.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：存起來 · 造題配方
  - 主標：想從自家 agent 紀錄挖評測題？
存下這份配方
  - 表列：漏斗一｜候選岔路口｜4,657
  - 表列：漏斗二｜通過出題模型自己的檢查｜1,809
  - 表列：漏斗三｜通過「太簡單」過濾｜729
  - 表列：漏斗四｜通過「無法判定」過濾｜502
  - 表列：漏斗結語｜只留下 10.8%
  - 表列：原料一｜同一個任務的多次執行紀錄
  - 表列：原料二｜每次執行一個可信的結果訊號
  - 表列：原料三｜一個能讀完整軌跡、負責出題的模型
  - 表列：提醒｜準備大約十倍的候選量；過濾用的裁判模型不能包含出題模型本身
  - 表列：原料來源｜原料：工程題是 GPT-5.4 與 GPT-5.5 的 agent 在 517 個 SWE-bench Pro 任務跑出的 2,677 條軌跡；研究題是 METR 公開的 MALT 資料集裡 47 個任務的 1,132 次執行。

### 原圖 tasteful-agent/figure8.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/worktrees/datasciocean-social-media-bash-and-tasteful-series/concept-wiki/wiki/figures/tasteful-agent/figure8.png
- blog 圖說原文（不是主張）：圖 3 — 每一格題型的篩選產出。帶子寬度正比於各階段剩下的候選數量：4,657 個候選中，1,809 個通過 generator 的 rubric，729 個通過 trivial 過濾，最終釋出 502 題。（來源：原始論文 Figure 8。）
- 附這張圖的主張：taste-fork-outcome-labels:c13

### 這張引用的主張（圖要以它們為準）
- **taste-fork-outcome-labels:c12**（設計參數）：論文再用四個裁判模型（都不是 generator）過濾兩次：trivial（太簡單）過濾只給裁判兩個候選的文字、沒有任務和軌跡，四個裁判全部答對就剔除，擋的是光看措辭就能猜到答案的題；undecidable（無法判定）過濾給裁判完整紀錄，只要有一個裁判不同意標籤就剔除，擋的是標籤和完整紀錄對不上的題。所以釋出的每一題，把軌跡藏起來時至少有一個裁判答錯，把完整紀錄攤開時四個裁判都認同標籤
- **taste-fork-outcome-labels:c13**（實驗結果）：用這個方法造出的評測集 Taste-Bench：generator 提出的 4,657 個候選岔路口中，1,809 個通過 generator 自己依 rubric（評分準則）的檢查，729 個通過 trivial 過濾，最後通過 undecidable 過濾的剩 502 題，只有 10.8%
  - 限定條件 taste-fork-outcome-labels:c13#1：工程類原料是論文作者自己讓 GPT-5.4 與 GPT-5.5 的 agent 在 517 個 SWE-bench Pro 任務上跑出的 2,677 條有評分的軌跡
  - 限定條件 taste-fork-outcome-labels:c13#2：研究類原料是 47 個 AI R&D 任務的 1,132 次 agent 執行，軌跡取自 METR 公開釋出的 MALT 資料集
- **taste-fork-outcome-labels:c14**（部落格判斷）：實務上要預期的產出率：論文從 4,657 個候選只留下 502 題（10.8%），所以要準備大約十倍的候選量；裁判不能包含 generator 本身
- **taste-fork-outcome-labels:c19**（部落格判斷）：blog 認為「同一個任務的兩次嘗試如果在中途分歧之前完全相同，結果的差異就主要來自分歧點的那個決定，所以誰的結果好可以當成這個決定好不好的標籤」這個推論不依賴特定模型，也不依賴特定領域，所以耐久；要用這套配方，需要的原料有三樣：同一個任務的多次執行紀錄、每次執行一個可信的結果訊號（測試通過與否、評分）、一個能讀完整軌跡的 generator 模型

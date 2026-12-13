# 進度

## 現況（2026-12-13 改版 v2）
- 人審閱第一版後要求改版（零前情提要、痛點標題、第 2 張懶人清單、超白話 caption／Threads）；本則 6 張，系列共 4 則。
- 程式 A、B 全過；逐張看過 PNG；batch_check PASS（WARN 存量 6 < 7）。
- 審查：忠實者 r2 通過、讀者 r1 通過、編輯 r1 已處理。
- ig_publish prepare 完成；IG／Threads dry-run 的 problems 只有圖片網址 404（ig/jpg 還沒 push 到 main），warning 只有 members_locked。
- 等人決定：review 成品 → state.py ready（兩格式，--hook-accepted）、series.md 加 members_locked: true → 同意 push ig/jpg/ 到 main → 說「發」才 --confirm。
- 沒採用的編輯建議：「清單排在問題前面」（人指定第 2 張先給懶人清單）。

---

## 歷史

## 現況（2026-12-13）
- 9 張；程式 A、B 全過；prepare 完成（ig/jpg/ 9 張，未 commit／push）。
- 審查：忠實者 r2 通過、讀者 r2 通過、編輯 r1 已處理；`spec_diff.py --mark` 已記。
- dry-run：唯一 problems 是圖片網址 404（未 push）；warning＝members_locked 未設。
- 等人決定：review 成品、hook（H1）；push；發布。

## 歷史
- r1：忠實者擋第 1 張（記憶規則誤歸 Rubric Labs／Anthropic）、第 3 張（c4 訓練範式誤歸 Rubric Labs）、第 4 張（卡上沒有「核准卡」）、第 8 張（刪 codebase 例子沒標假設、c8 高自主性條件漏、硬限制未歸 LangChain、目標工程定義說死）；讀者：查不回來的判準、Actively／Motion 沒定義；編輯：封面與第 3、4 張重複、「沉默是被允許的結果」三次。
- 改：封面右卡改「安靜起步」三步、副標改情境；第 3 張歸因改「原作者的解讀」並拆兩個極端標籤；第 4 張拿掉核准卡；第 5 張拿掉階梯縮排、結論改「主動權一點一點賺來」；第 6 張補鐵律；第 7 張補所以呢；第 8 張刪 KPI 代價模組（獎勵駭客／codebase 例子不放進貼文）、目標工程照卡寫成「更核心的問題」。
- 沒採用：Actively／Motion 的身分說明（卡上沒寫它們是什麼，只標「銷售 Agent 的例子」）；第 9 張主標換句（避免加卡上沒有的「越來越準」）。

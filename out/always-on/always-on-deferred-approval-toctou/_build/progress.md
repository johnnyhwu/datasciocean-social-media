# 進度

## 現況（2026-12-13 改版 v2）
- 人審閱第一版後要求改版（零前情提要、痛點標題、第 2 張懶人清單、超白話 caption／Threads）；本則 8 張，系列共 4 則。
- 程式 A、B 全過；逐張看過 PNG；batch_check PASS（WARN 存量 6 < 7）。
- 審查：讀者 r3 通過、重製圖 r2 通過、編輯 r1 已處理；忠實者 r3 剩 2 個措辭 blocker（第 2 張清單五「設定檔」、第 8 張主標「在模型外面擋死」），已照卡上原句改成「外層控制面的設定檔」「權限別寄望模型守規矩，靠系統外部強制執行」，輪數用完、未再審，等人確認；因此還沒 spec_diff --mark。
- ig_publish prepare 完成；IG／Threads dry-run 的 problems 只有圖片網址 404（ig/jpg 還沒 push 到 main），warning 只有 members_locked。
- 等人決定：review 成品 → state.py ready（兩格式，--hook-accepted）、series.md 加 members_locked: true → 同意 push ig/jpg/ 到 main → 說「發」才 --confirm。
- 沒採用的編輯建議：「清單排在問題前面」（人指定第 2 張先給懶人清單）。

---

## 歷史

## 現況（2026-12-13）
- 9 張；程式 A、B 全過；`ig_publish.py prepare` 完成（ig/jpg/ 9 張，未 commit／push）。
- 審查：忠實者 r3 通過、重製圖 r3 通過（第 5、7 張 fig_refs）、讀者 r2 通過、編輯 r1 已處理。`spec_diff.py --mark` 已記。
- dry-run（IG、Threads）：唯一 problems 是圖片網址 404（ig/jpg 還沒 push 到 main）；warning＝members_locked 未設。
- 等人決定：review 成品、hook（H1）；push ig/jpg 到 main；發布。

## 歷史
- r1：忠實者擋第 5 張防線四漏「只催辦不撤回仍會抵達」（c11）、第 7 張漏 insider c5#1（LangChain 沒詳述）；讀者／編輯：v3/v4 沒說是版本、第 5 張 4→1→3→2 亂序、第 5／7 張同叫四道防線、caption 寫「改繪自原始論文」錯（原圖是 blog 自繪概念圖）、「審批」是中國用語。
- 改：第 5 張拿掉編號改圓點、依核准走過的路排並寫明；第 7 張改名「各被一層權限擋下」；全篇「審批」→「核准」；`build_package.py` 圖說含「本站」時 caption 改寫「改繪自原文章的概念圖」（補 tests/test_figures.py 案例，全部回歸測試通過）。
- r2：重製圖擋第 5 張「硬副作用靠版本鎖這一道擋死」（原圖是 TTL 與版本鎖一起）→ 拿掉該句；讀者指出防線四與「任何一道單獨生效」矛盾 → 改成「只催辦、不撤回，這道就沒擋住」。
- 沒採用：編輯建議把封面時間線縮掉（封面的 Day 1/2/4 是停滑主體，第 4 張補 TOCTOU 定義與地雷）。

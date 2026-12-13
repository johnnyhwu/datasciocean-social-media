# 進度

## 現況（2026-12-13 改版 v2）
- 人審閱第一版後要求改版（零前情提要、痛點標題、第 2 張懶人清單、超白話 caption／Threads）；本則 7 張，系列共 4 則。
- 程式 A、B 全過；逐張看過 PNG；batch_check PASS（WARN 存量 6 < 7）。
- 審查：忠實者 r2 通過、讀者 r2 通過、編輯 r1 已處理。
- ig_publish prepare 完成；IG／Threads dry-run 的 problems 只有圖片網址 404（ig/jpg 還沒 push 到 main），warning 只有 members_locked。
- 等人決定：review 成品 → state.py ready（兩格式，--hook-accepted）、series.md 加 members_locked: true → 同意 push ig/jpg/ 到 main → 說「發」才 --confirm。
- 沒採用的編輯建議：「清單排在問題前面」（人指定第 2 張先給懶人清單）。

---

## 歷史

## 現況（2026-12-13）
- 8 張，Dark Night-Shift × Bento（`series/always-on/render_slides.py`）；程式 A、B 全過。
- 審查：忠實者 r2 通過（r1 擋「算力計費歸零→不計費」與 c2 部落格考證寫法，已改）；讀者 r2 通過；編輯 r1 已處理。`spec_diff.py --mark` 已記。
- 等人決定：review 成品、hook（H1）、系列名與各則標題；之後 `state.py ready … --hook-accepted`、`members_locked: true`。
- 下一步：系列讀者測試 → 發布前 dry-run（停在 `--confirm` 之前）。

## 歷史
- 2026-12-13 初稿 8 張。第 1 輪：忠實者 2 個 blocker（第 6 張「休眠不計費／不花錢」範圍被放大；第 2 張 c2 是部落格考證未標明整理）、讀者（第 5 張圖沒畫出「只准一個 Worker」、第 7 張單位不清、第 8 張「心跳／審批結果」前面沒講）、編輯 26 條。
- 改：第 2 張主標改成「只會等 Webhook 叫醒？」並標「整理各家的說法」；第 5 張重畫（收件匣三筆 pending＋Worker A 上鎖、Worker B 進不來，小模型分流改成文字卡）；第 6 張主標改「靠重播接著做」，休眠寫「算力計費歸零」；第 7 張加單位說明、情境 B 也畫成橫條、加「只折尾巴」結論；第 8 張拿掉心跳／審批、Checkpoint 改「檢查點」；Threads 改寫成踩坑場景。
- 沒採用：編輯建議把小模型分流移到第 3 張（第 3 張已有「→ 小模型先分流」標籤，第 5 張以文字卡交代）；Durable Object 白話（卡上沒有「是什麼」的說明，只寫特性）。

# 進度：pairwise-eval-swap-order-twice（獨立貼文）

## 現況（覆寫）
- 做到：審查全過（忠實者 r2、讀者 r2、重製圖 r2 通過；編輯 r1 建議已處理），`spec_diff.py --mark` 已記審查版本，batch_check PASS（WARN：存量 4 < 7）。
- 等人決定：人 review 成品（hook 候選與理由見 hook-candidates.md）；人接受後 `state.py ready … --hook-accepted`（兩格式）。發布前照 publish-flow.md（prepare → push ig/jpg → preflight → dry-run → 人說「發」）。
- 成長實驗：A5、A6（沿用 A3、A4），已記 growth/experiments.md。

## 歷史
- 2026-12-01 選卡：未做過的卡裡，這張最「脫離論文也成立」、讀者能在腦中驗算（永遠選 A 也拿 50%），且有真實數據（GPT-5.6 Sol 2×2）可做反轉頁；適合獨立貼文。
- 視覺：Dark Editorial × Bento，自寫 `standalone/<id>/render_slides.py`（沿標竿做法），但改成圖上文字全部讀 spec `rows`、內建程式 B（含 DSO_NO_NUMBIND=1 壞版本驗證）。發現標竿腳本用 set_content 載 file:// 字型會失敗（NotoTC status=error），本則改為寫檔後 goto file://，並把「字型已內嵌載入」列入程式 B。
- 書目：外部查證 arXiv 2609.25804（Wenbo Pan 等，2026-09），非卡；`latin_allow` 放行。
- 第 1 輪：忠實者 blocker 1（第 3 張「二選一的分數要跟 25% 比」範圍放大 → 改成「用這種嚴格計分」）；讀者 4 條看不懂、編輯 33 條建議。處理：封面拿掉底部條、補 ✓／✗ 與正解換位圖註；第 3 張數值標到條尾、去重複；第 4 張補充白話化（去「種子順序」）、58.2% 對照 25%、列軸橫排、59.7% 限定條件移到 Threads 最後一則；第 5 張第三卡改「補救」不與代價並列；第 6 張改「3 個改法」；第 7 張改圓點、回扣封面、不再重複檢查表；Threads「樸素→簡單」「冷靜前提→要注意兩件事」；caption 第一句放「位置偏誤」。
- 未採用：編輯「副標別把解法講完」（hooks.md：副標＝答案骨架，人偏好清楚直白）；編輯「右卡只留 0%」（讀者需要逐題看出為何 0%）；讀者 r2「候選方向是什麼」（卡上用語，補解釋會加卡上沒有的內容）。
- 第 2 輪全過後只刪不加：第 4 張補充刪「沒答出 A 或 B 的算錯」（讀者 r2：太密），程式 A、B 重跑通過，免重審。

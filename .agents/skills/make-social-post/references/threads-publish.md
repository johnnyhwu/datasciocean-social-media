# 用 Threads 官方 API 發佈串文

走 Meta 官方 Threads API（host: `graph.threads.net`，官方頁面也出現 `graph.threads.com`，可用 `THREADS_API_HOST` 切換），不使用任何第三方封裝服務。

**發布照 `publish-flow.md` 做**；這份只放 Threads 的設定、官方限制與實測結果。發布授權與憑證規則見 `AGENTS.md` 規則 9、16。

## 一次性設定（人做）

依官方文件 `threads/get-started`；實際畫面可能略有不同，以 Meta 的畫面為準。**Threads 的 token 和 IG 的是兩組，不能共用。**

1. 在 developers.facebook.com 你原本的 App（或新建一個）裡，加入 **「Access the Threads API」use case**。官方說會拿到「兩組 App ID 與 secret，要用 Threads 專屬的那組」。
2. **加入 Threads Tester**：App Dashboard > App roles > Roles > Add People > 選 **Threads Tester** > 輸入你的 Threads 帳號 username。
3. **在 Threads 接受邀請**：Threads app 或網站 > 帳號設定 > **Website permissions**（網站權限）> 接受邀請。
4. 在 Use cases > Access the Threads API > Customize > **Settings**，確認權限有 `threads_basic`、`threads_content_publish`；**建議再勾 `threads_delete`**（測試後可以用 API 刪除、發到一半失敗時可以 rollback）。
5. 同一頁底部的 **Generate Access Token**，產生 token（會以 `TH` 開頭）。複製到 `.env` 的 `THREADS_ACCESS_TOKEN=`。**不要把 token 貼進聊天。**
6. 驗證：`uv run python .agents/skills/make-social-post/scripts/threads_publish.py whoami --no-write`，成功會印出 username 與 user id；確認後再執行不加 `--no-write` 的版本，或自己把 user id 補進 `.env`。

**已驗證**：Dashboard 的 Generate Access Token 產生的是 **60 天長效 token**（`token-info` 查到的 `expires_at` 約 60 天後），不需要 `THREADS_APP_SECRET`。若哪天拿到的是短效 token（`token-info` 顯示不到 2 天），才需要 App Secret 與 `exchange-token`。

**查 token 實際被授予哪些權限與到期時間**：`threads_publish.py token-info`（用官方 `GET /debug_token`，不需要 App Secret；`--write` 會把 `THREADS_TOKEN_REFRESHED_AT` 校正成到期時間減 60 天）。**權限是在產生 token 時決定的**：要用 `rollback`／`delete`，必須先在 App 的 Threads 設定頁把 `threads_delete` 加進權限清單，**再重新產生 token**；`token-info` 的 `can_delete` 要是 `true`。

## 流程

**預設是輪播模式**（2026-10-12 起；沒寫 `mode` 是舊的逐張串文，只留給 jev-cascade 與測試）：

```
（圖要先 prepare 並 push：Threads 沿用 IG 的 ig/jpg/NN.jpg，公開網址是這個 repo 的 raw 網址）
publish  → dry-run：列出每一則的文字、字數、圖片網址、將送出的請求，檢查網址公開可抓、有沒有發布過
人看 threads/post.md 確認，說「發」
publish --confirm →
    每張圖建一個子項 container（IMAGE，is_carousel_item=true）
    建輪播本體（CAROUSEL，children=子項、text=正文）→ 等完成 → threads_publish
    （有 last 時）一則 TEXT，帶 link_attachment（文章連結預覽），reply_to_id = 輪播貼文
  每一則發完立刻把 id 寫進 _build/threads-progress.json
  全部完成 → 取根貼文的 permalink → state.py record（threads_thread 變 published）→ 寫 state/threads-publish-log.jsonl
```

**第二波連結卡**（`link-post`，2026-12-27）：建一則 TEXT、帶 `link_attachment`（自動加 `utm_medium=post`）→ 等完成 → `threads_publish` → 回讀 `link_attachment_url`。紀錄寫 `state/threads-publish-log.jsonl`（`format: threads_link_post`，用 `media_id`，不用輪播的 `root_id`），不改 `state/<觀念>.yaml`。要撤掉用 `delete <media_id>`；`rollback` 只管輪播那一串。

**跨發 IG 限時動態**（`publish --crossreshare-to-ig`，2026-12-29，預設關閉；實驗 E6）：根貼文建 container 時多送 `crossreshare_to_ig=true`，發佈時平台同時把它分享成已連結 IG 帳號的限時動態（24 小時後消失）。
- **前提**（人做一次）：IG 與 Threads 帳號已連結；在 App 的 Threads 設定頁加入 `threads_share_to_instagram` 權限，**再重新產生 token**。dry-run 用 `token-info` 同一個端點查權限，沒有就列為 problem 擋下。
- **結果**：`threads_publish` 的回應帶 `crossreshare_to_ig_status`（`SUCCESS`／`FAILED`），寫進發佈紀錄；沒有這個欄位記 `unknown`。限時動態失敗不影響 Threads 貼文，不重發。
- 只放根貼文，回覆與輪播子項不送。發到一半續發時，參數要和第一次一樣。

- **中途失敗**：修好問題後再執行同一個指令，會從下一則繼續，不會重複發。內容在發到一半後被改過會被擋下。
- **撤掉整串**：`rollback --confirm`（`DELETE /{id}`，由後往前刪；需要 `threads_delete` 權限，每天 100 次）。
- 與 IG 不同：Threads 的串文**無法預檢**（回覆需要前一則「已發佈」的 id），所以沒有 preflight；風險由 dry-run、進度檔、rollback 承擔。
- 第一次實測用 `--no-record`，並用 `rollback` 或 `delete` 清掉測試串文。

**實測**：2026-10-12 用真實帳號發了 19 張輪播＋1 則回覆（`skillopt-overview`），API 全程成功。

## 官方限制（已查證；來源是官方文件）

| 項目 | 內容 |
|---|---|
| 發文 | `POST /{id}/threads`（建 container）→ `POST /{id}/threads_publish`；`media_type`：TEXT、IMAGE、VIDEO、CAROUSEL |
| 輪播 | 2～20 個子項；子項不放文字、不單獨發佈 |
| 文字 | 500 字元；emoji 以 UTF-8 位元組計；每則最多 5 個不同連結；文字中的第一個網址會成為連結預覽；`link_attachment` 只限純文字貼文（程式在送出前就擋，不會默默丟掉）；用 `GET /{id}?fields=link_attachment_url` 讀回 |
| 圖片 | JPEG 與 PNG、8 MB 以內、寬 320～1440、比例最多 10:1、sRGB。我們的 IG JPEG 直接可用 |
| 標籤 | `topic_tag`（建 container 時的參數）：1～50 字元，不可含 `.` `&`；每則 1 個。沒用這個參數時，正文第一個有效的 `#字詞` 會自動變成標籤（純數字不算）。用 `GET /{id}?fields=topic_tag` 讀回，沒有標籤就沒有這個欄位 |
| 跨發 IG | `crossreshare_to_ig`（建 container 時的布林參數，預設 false；2026-03-25 推出）：分享成限時動態，支援文字、圖片、影片、輪播；需要 `threads_share_to_instagram`；沒有連結 IG 帳號時，建立 container 就會被拒絕。另有 `crossreshare_to_ig_dark_mode`（只換深色樣式，程式沒支援）。來源：官方 `create-posts/share-to-ig-stories`（2026-12-29 查） |
| 成效 | 單則：views、likes、replies（根貼文含所有層級的回覆，也含自己的）、reposts、quotes、shares，**沒有 clicks**。帳號：另有每日 views、`clicks`（依連結）、`follower_demographics`（一次一種 breakdown，要滿 100 個追蹤者） |
| 等待 | 官方：建好 container 後平均約等 30 秒再發佈 |
| 發文上限 | 250 則／24 小時（輪播算 1 則） |
| 回覆 | `reply_to_id`；官方寫需為根貼文擁有者，或有 `threads_keyword_search`／`threads_manage_mentions` |
| 刪除 | `DELETE /{threads-media-id}`，需要 `threads_delete`；每天 100 次 |
| token | 短效 1 小時；長效 60 天；`GET /refresh_access_token?grant_type=th_refresh_token`（token 存在滿 24 小時、未過期）；`GET /access_token?grant_type=th_exchange_token&client_secret=…`（短效換長效，只在本機）；60 天沒 refresh 就失效 |

## 還沒驗證（要實測）

1. container 的 `status` 值官方沒列全：程式把 `FINISHED`／`PUBLISHED` 視為完成，`ERROR`／`EXPIRED` 視為失敗，其餘繼續等。
2. `topic_tag` 參數還沒有用真實貼文發過；官方也沒寫格式錯誤或回覆帶標籤會怎樣，所以發布後一定回讀。
3. `crossreshare_to_ig` 還沒有用真實貼文發過；輪播分享成限時動態會長什麼樣子、有沒有連回 Threads，官方頁沒寫。目前的 token 有沒有這個權限也還沒查。
4. 圖片的替代文字：官方參數表沒有 `alt_text`，所以 Threads 附圖沒有替代文字。

## 已實測驗證（2026-10-07，帳號 @datasciocean）

1. **每則回覆前一則，會形成「同一串」**（人在 Threads app 確認），附圖與連結預覽（`link_attachment`）都正常。
2. `graph.threads.net` + `v1.0` 可用；額度端點 `threads_publishing_limit` 可用：貼文 250、**回覆 1000**／24 小時。
3. Dashboard 產生的 token 是 60 天長效。
4. `DELETE` 需要 `threads_delete`：沒有時回 `HTTP 403｜code 10｜Application does not have permission for this action`，程式會回報並提示，不會假裝成功。
5. （2026-12-26，唯讀）目前的 token 有 `threads_manage_insights` 與 `threads_read_replies`：帳號 clicks、每日 views、輪廓、`/{id}/conversation`（含 `is_reply_owned_by_me`）都讀得到。每日 views 的 `end_time` 實際是那一天的**起點**（美國太平洋時間 0 點）。
6. （2026-12-26，唯讀）`topic_tag` 讀得回來：正文寫了 `#engineering` 的 `always-on-discernment-start-quiet` 讀到 `engineering`，沒有 # 的貼文沒有這個欄位。
7. （2026-12-27，唯讀）`link_attachment_url` 讀得回來，而且和送出的網址一字不差（含 UTM）；沒有連結卡的貼文沒有這個欄位。獨立貼文（不是回覆）帶連結卡還沒有實際發過。

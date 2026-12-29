# 發布流程（IG 與 Threads）：從「發布包完成」到「寫回狀態」

這份是**可以照著做的完整程序**。兩個平台的設定、官方限制、錯誤碼細節在 `instagram-publish.md` 與 `threads-publish.md`；這裡只講順序、誰要確認、出錯怎麼辦。

```
S=.agents/skills/make-social-post/scripts      # 下面指令的簡寫；一律 uv run python $S/<name>.py
P=out/<系列>/<觀念>                              # 要發的發布包資料夾
```

## 0. 發文前的前提

| 前提 | 怎麼確認 |
|---|---|
| 系列成員已定案（`series.md` 有 `members_locked: true`；第 1 則發布前） | dry-run 的 `warnings` 沒有「成員清單還沒定案」 |
| 貼文已做完並經人 review | `state.py status` 該觀念兩個格式都是 `ready`，**而且** `docs/status.md` 沒有標「待人 review」（有些系列為了排程先標了 `ready`，`ready` 不等於人看過） |
| `.env` 有憑證 | 有 `IG_ACCESS_TOKEN`、`IG_USER_ID`、`THREADS_ACCESS_TOKEN`、`THREADS_USER_ID`（範本 `.env.example`）。**不要 `cat .env`，也不要請人貼 token**；只用下面的指令檢查 |
| `.env` 不存在或缺欄位 | 停下來，請人照 `instagram-publish.md`「一次性設定」與 `threads-publish.md` 設定；token 由人自己貼進 `.env` |
| token 還有效 | `ig_publish.py token-status`、`threads_publish.py token-status`（剩不到 14 天會警告，並在發文前自動 refresh）；`threads_publish.py token-info` 可查實際權限與到期時間 |
| 帳號正確 | `ig_publish.py whoami`、`threads_publish.py whoami --no-write`，確認是 `datasciocean` |
| 發文額度 | `ig_publish.py limit`、`threads_publish.py limit`（兩邊各有上限，我們一天頂多 1 則） |

## 1. 流程

**每一個 `--confirm` 之前（只有步驟 9 的 Threads 回補除外），都要先把 dry-run 的結果用白話給人看，等人明確說「發」。不可以在同一輪裡自己決定發。不可以用真實貼文做測試；測試用專用的測試包與 `--no-record`，測完把測試包刪掉。**

**Root 派工代為發布時**：簡報要寫明人已同意發哪一則、是只發還是整串授權；沒寫明就當作沒有授權，停下來問。

**人一次授權整串（2026-10-10 人同意）**：人在同一則訊息明確說「prepare、push `ig/jpg/`、發佈到兩個平台」（或等義，例如「直接發 threads 和 IG」「發佈完 commit and push」）時，視為已經說了「發」和同意 push，可以連續執行：前提檢查 → `prepare` → push `ig/jpg/`（只 add 這個資料夾）→ IG 預檢 → IG dry-run → IG `--confirm` → Threads dry-run → Threads `--confirm`。**每一個 dry-run 都還是要跑、要看**；只要出現 `problems`、`warnings`、圖片網址抓不到、額度不足，或內容和人確認的不一樣，就**停下來問人**。人只說「ready」或「準備發」不算授權發布。

**標 `ready`**：人 review 成品說沒問題，就視為接受 hook、系列名與標題，`state.py ready … --hook-accepted`。標 ready 的回報裡順便問要不要整串授權，附上現成那句話（「prepare、push `ig/jpg/`、發佈到兩個平台」）；人只說「發」（沒有整串）時，prepare 做完、push 前還是要問。

| # | 做什麼 | 指令 | 誰 |
|---|---|---|---|
| 0 | **補「同系列」連結**（系列第 1 則沒有已發布的同系列貼文，跑 `series_links.py` 會說沒有要補的）：最後一則回覆裡已發布的同系列貼文，Threads 網址放在標題下一行。腳本從 `state/` 讀網址，改完要重跑 check_a、build_package。**要在 IG `--confirm` 之前做**（例如和 `prepare` 一起）：IG 發佈後 build_package 會拒絕重組，`threads/post.md` 就和實際發出的不一致（2026-11-07 第 2 則遇到，手動補回）；Threads dry-run 發現「已發布卻還寫尚未發布」會列為 problem 擋住 | `series_links.py $P/_build/spec.json`（dry-run）→ `--write` | Claude |
| 0.5 | **Threads 標籤**：這則登記在 `growth/experiments.md` 的 E1 時，「有」組在 spec 寫 `threads.topic_tag`，「無」組不寫；改完重跑 check_a、build_package。沒登記的不寫。要在 IG `--confirm` 之前做（理由同步驟 0） | `spec-json.md`「threads」 | Claude |
| 1 | 把投影片轉成 IG 與 Threads 都能用的 JPEG，驗證官方限制 | `ig_publish.py prepare $P` | Claude |
| 2 | **commit 並 push `$P/ig/jpg/`**（Meta 要從這個公開 repo **main 分支**的 raw 網址抓圖，`hosting.py` 固定用 main；沒 push 到 main 就抓不到）。只 add 這個資料夾，commit message 簡短說明。**在 `.worktrees/<task>` 的 feature branch 上**：用 `git push origin HEAD:main` 把這一個只含 JPEG 的 commit 直接推上 main（`git push origin main` 推的是本機 main ref，不是目前分支，會推錯或推不上）；推之前先 `git fetch origin && git rebase origin/main`，確認 `git log origin/main..HEAD` **只有這一個 JPEG commit**（分支上還有別的未合併 commit 時，它們會一起被推上 main：先停下來，請 Root 開一個乾淨的 worktree 只做這個 commit）。**這是「一律走 PR」（`AGENTS.md` 規則 15）的唯一例外**，只限 `ig/jpg/`；state、發佈紀錄、README 等其餘變更照常走 PR（第 10 步）。**被本機權限擋下時**（auto mode 曾兩次擋 push）不要重試或繞路，直接把整行 `! git add … && git commit … && git push origin HEAD:main` 給人跑，人跑完就接著做 3 | `git add $P/ig/jpg && git commit … && git push origin HEAD:main` | Claude，**push 前先問人** |
| 3 | **IG 預檢**：建好所有 container、等到 FINISHED，**但不發佈**（帳號上看不到；23 小時內有效；19 張要 2 分鐘以上，用背景執行） | `ig_publish.py preflight $P` | Claude |
| 4 | **IG dry-run**：印出將送出的請求、檢查網址與額度、報告預檢能不能沿用。把 caption、張數、預檢狀態用白話給人。**加 `--summary`**：只印 problems、warnings、張數、caption、額度（網址檢查只留數量與失敗的），不用另外寫程式摘要 | `ig_publish.py publish $P --summary` | Claude → 人看 |
| 5 | 人說「發」→ **IG 發佈**（沿用預檢，只送一個 `media_publish`）；成功後自動寫回 state 與 `state/ig-publish-log.jsonl` | `ig_publish.py publish $P --confirm` | 人確認，Claude 執行 |
| 6 | **Threads dry-run**：列出每一則的完整文字、字數、附圖、連結預覽、標籤（`topic_tag`，`null` 是沒有）、額度（輪播模式只有 2 則：輪播貼文＋連結回覆）。把完整文字給人（同樣加 `--summary`） | `threads_publish.py publish $P --summary` | Claude → 人看 |
| 7 | 人說「發」→ **Threads 發佈**：依序發，每一則回覆前一則，每一則發完立刻記錄 id（輪播：先建每張圖的子項 container，再建輪播本體；整串約 1 到 2 分鐘）；有標籤時會回讀確認（輸出的 `topic_tag_check`）；成功後自動寫回 state 與 `state/threads-publish-log.jsonl` | `threads_publish.py publish $P --confirm` | 人確認，Claude 執行 |
| 7a | **跨發 IG 限時動態**（選用、預設不做；只有登記在 `growth/experiments.md` E6「跨發」組的貼文）：步驟 6、7 的指令都加 `--crossreshare-to-ig`。限時動態是另一個公開發布，**人的整串授權不包含它**，要明確說可以。結果看 `crossreshare_to_ig_status` | `threads_publish.py publish $P --crossreshare-to-ig --summary` → `--confirm` | 人確認，Claude 執行 |
| 8 | 驗證：`state.py status` 該觀念兩格式都是 `published`；`state/<觀念>.yaml` 有兩個網址；把網址給人。**貼文 `README.md` 與 `out/` 索引會在 `--confirm` 成功後自動更新**（`build_package.py --refresh`，兩個格式都發完才會顯示「已發布」與網址）；不用再手動 `build_package.py --force` | | Claude |
| 9 | **Threads 回補**（**不用問人**，人 2026-11-22）：`state/backfill.md` 有項目時，跑 dry-run 自己看；沒有 problems、warnings，內容只是同系列標題＋網址，就直接 `--confirm`，回報時列出回補了哪幾則。dry-run 有問題才停下來問。成功後自動標記已回補。IG 與其他事項不做（見下） | `threads_publish.py backfill`（dry-run）→ `threads_publish.py backfill --confirm` | Claude（不用問人） |
| 9.5 | **流量追蹤與改進**：兩個平台都發完後跑 `insights.py pull`，和上一份快照比、判讀 `trying` 的 action、更新 `growth/plan.md` 與 `growth/experiments.md`；回報發布結果時附 2～4 行流量追蹤。抓不到數據就說一聲、跳過，不擋發布 | `insights.py pull`，流程見 `growth-loop.md` | Claude（不用問人） |
| 10 | 把這次的 state、發佈紀錄、快照與 README commit，push 分支並開 PR（不自行 merge）。授權照 `AGENTS.md` 規則 15：人或派工簡報已說就直接做，否則先問 | | Claude |
| 11 | **第二波連結卡**（只有登記在 `growth/experiments.md` E3 的貼文）：輪播發布滿 24 小時、48 小時內做。dry-run 會檢查時間、重複、文章網址與 UTM，把全文與連結給人看。人說「發」才 `--confirm`；**輪播的整串授權不包含這一則**。發完在「套用紀錄」那則的 actions 加上 A12 | `threads_publish.py link-post $P --summary` → `--confirm` | 人確認，Claude 執行 |

IG 與 Threads **可以各自獨立發**，順序由人決定（目前慣例是先 IG 再 Threads）。其中一個失敗不影響另一個。

## 2. 發布後：誰做什麼（人 2026-10-10 決定：人不做手動事項，所以「Claude 做」或「不做」，不當成待辦提醒人）

| 事項 | 做法 |
|---|---|
| Threads 回補 | Claude 做，不用問人：上表第 9 步 |
| IG 回補、限時動態（E6 的 Threads 跨發除外）、精選集、置頂、帳號設定 | **不做**，也不提醒（`AGENTS.md`「範圍外」）。已發布貼文的 IG 系列地圖維持原樣 |
| 刪除貼文（IG 沒有 API；Threads 需 `threads_delete` 權限，目前 token 沒有） | 發現錯誤時**只報告給人**，由人決定要不要處理；不列為待辦 |

## 3. 出錯怎麼辦

| 情況 | 做法 |
|---|---|
| dry-run 說圖片網址抓不到（HTTP 404） | 還沒 push `ig/jpg/`，或 push 剛完成 CDN 尚未更新；等幾秒重跑 |
| IG 預檢／發佈失敗 | 看輸出的 `error` 與 `hint`（9004 抓不到圖、9007 容器未完成、9 超過上限、190 token 失效）。**可重試的錯誤（網路、HTTP 5xx）程式會自動重試最多 3 次**，其他不重試 |
| IG 預檢過期（超過 23 小時）、預檢後改了內容 | 發佈時自動重建 container，不必手動處理；想強制重建加 `--no-reuse` |
| IG 已發出後發現有錯 | 只能人到 app 手動刪或編輯 caption（API 沒有）；**絕不要為了重發而再 `--confirm`**，程式本來就會因 state 已是 published 而拒絕 |
| Threads 發到一半失敗 | 輸出會寫「已發佈 k/N 則」。修好問題後**再執行同一個指令**，會從第 k+1 則繼續，不會重複發。內容在發到一半後被改過會被擋下 |
| Threads 發布成功，但 `topic_tag_check` 不是 `kept` | 貼文已經發出去，**不要重發、不要刪**。`dropped`（平台丟掉）、`changed`（變成別的）、`unknown`（讀不到）都已寫進發佈紀錄；`insights.py pull` 會再讀一次，E1 判讀會自動排除不符的。回報給人即可 |
| Threads 發布成功，但 `crossreshare_to_ig_status` 不是 `SUCCESS` | Threads 貼文已經發出去，**不要重發**。`FAILED`（限時動態沒分享成功）、`unknown`（回應沒寫）都已寫進發佈紀錄；API 沒有補發，回報給人即可 |
| 跨發的 dry-run 說沒有 `threads_share_to_instagram` | 請人照 `threads-publish.md`「跨發 IG 限時動態」加權限並重新產生 token；或拿掉參數，只發 Threads |
| 連結卡發布成功，但 `link_check` 不是 `kept` | 貼文已經發出去，**不要重發**。`dropped`（連結卡不見）、`changed`（連結不同）、`unknown`（讀不到）都已寫進發佈紀錄；回報給人，這一對不計入 E3 |
| 連結卡在發布時中斷（輸出說「還沒有寫發佈紀錄」） | 先到帳號看有沒有出現，**確認沒有才重跑**；已經出現就回報給人補紀錄 |
| Threads 要撤掉已發的 | `threads_publish.py rollback $P --confirm`（整串，由後往前刪）。**需要 `threads_delete` 權限**；沒有時 API 回 403（`token-info` 的 `can_delete: false`），這時請人在 Threads app 手動刪（或典藏）。要開權限：在 App 的 Threads 設定頁加入 `threads_delete` 後**重新產生 token** |
| token 失效或快到期 | 剩不到 14 天且 token 存在滿 24 小時時，指令會自動 refresh 並寫回 `.env`。已失效（超過 60 天沒 refresh）就必須由人重新產生：IG 在 App Dashboard 的「API setup with Instagram business login」按 Generate token；Threads 在 Use cases > Access the Threads API > Settings 的 Generate Access Token。**請人貼進 `.env`，不要貼進聊天** |
| dry-run 說「已發布過」 | state 顯示該格式已 published，不會重複發。若 state 錯了（例如測試時漏了 `--no-record`），要人確認後再修 `state/<觀念>.yaml` |

## 4. 測試與安全（修改發布程式時）

- 發布程式的回歸測試用假的 transport，不連網：`tests/test_ig_publish.py`、`tests/test_threads_publish.py`。改了發布程式就要跑，並為新行為補「故意做壞的版本」。
- 要對真的 API 實測，必須：先告訴人要發什麼、發到哪個帳號、之後怎麼清、請人明確同意；用專用測試包（`out/_test/…`，用完刪）與 `--no-record`。
- 任何輸出、log、紀錄都不得出現 token；token 與 App Secret 只在 `.env`。
- 發佈紀錄 `state/*-publish-log.jsonl` 是追溯用的真實紀錄（含曾經的測試發文），不要刪。

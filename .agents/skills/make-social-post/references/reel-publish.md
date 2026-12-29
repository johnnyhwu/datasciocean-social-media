# Reels／Threads Video 外掛發布（`publish_reel.py`）

**誰會用**：根目錄主控代理的 `distribute` skill，把 `datasciocean-video` 做好的 Short 發到 IG Reels 與 Threads Video。本 repo 只提供這個介面與憑證，不製作影片、不維護交接契約；發完的紀錄 commit、PR 合併與 worktree 收尾由 Root 照 `distribute` 做。

```
S=.agents/skills/make-social-post/scripts
H=/abs/path/to/repos/datasciocean-video/videos/<id>/short/handoff.json
```

## 邊界（誰的 SSOT）

| 事項 | SSOT | 本 repo 做什麼 |
|---|---|---|
| `handoff.json` 欄位 | 根目錄 `docs/contracts.md` 契約 2 | 照讀；選填欄位沒填也能發（下表） |
| UTM 參數 | 根目錄契約 6 | `utm.py` 自動、冪等附加，只動 `datasciocean.com` 連結 |
| 成效快照 | 根目錄契約 5 | `insights.py pull` 把 Reels／Threads Video 以 `video_id` 為 key 寫進 `growth/snapshots/*.json` 的 `videos` |
| 片尾口播、caption、留言文案 | `datasciocean-video` 的 `make-short` | 不改寫，只檢查長度與附 UTM |
| 發布授權、dry-run 規則 | 本 repo `AGENTS.md` 規則 9 | 同輪播：預設 dry-run，人明確說「發」才 `--confirm` |

## `handoff.json` 讀哪些欄位

| 欄位 | 必填 | 用途 |
|---|---|---|
| `video_id`、`mp4_path`、`ig_caption`、`threads_text` | 是 | `mp4_path` 可絕對或相對 video repo 根目錄；檔名不是 `short-social.mp4` 會警告（契約 2：不可送有 YouTube 箭頭片尾的版本） |
| `threads_reply_text` | 否 | Threads Video 底下的回覆（長片連結） |
| `ig_comment_text` | 否 | IG Reels 第一則留言全文 |
| `long_video_url` | 否 | 沒有 `ig_comment_text` 時，留言組成「完整動畫解說看這裡：＋網址」 |

IG 第一則留言的文案：`ig_comment_text` ＞ `long_video_url` ＞ `threads_reply_text`；三個都沒有就只警告、不留言。**為什麼要留言**：`short-social.mp4` 片尾口播說「連結我也放在留言區了」，IG 不留言就和影片對不上。IG 留言裡的網址不能點，只是讓說法成立；可點的連結在個人檔案。

## 流程

| # | 做什麼 | 指令 |
|---|---|---|
| 1 | 前提：`ig_publish.py token-status`、`threads_publish.py token-status`；帳號 `whoami` | 同 `publish-flow.md` §0 |
| 2 | **dry-run**：印出 IG caption、IG 留言、Threads 主文與回覆**全文**（已附 UTM）、MP4 大小、problems／warnings。不送任何 API、不上傳暫存。把全文用白話給人看 | `uv run python $S/publish_reel.py --handoff $H` |
| 3 | 人說「發」→ `--confirm`：用 `gh release` 把 MP4 暫存到公開 repo `johnnyhwu/datasciocean-video-staging` → IG Reels 容器、等 FINISHED、發佈 → **留第一則留言** → Threads VIDEO、等好、發佈 → 回覆 → 無論成敗都刪掉暫存 release 與 tag | `… --confirm`（只發一邊：`--platform ig|threads`；不要留言：`--no-ig-comment`） |
| 4 | 驗證：輸出的 `published` 有兩個 permalink、`staging_cleaned: true`；紀錄寫在 `state/ig-publish-log.jsonl`（`kind: reel`）與 `state/threads-publish-log.jsonl`（`kind: short_video`）。Reels 不寫 `state/<觀念>.yaml`（不是觀念卡貼文） | |
| 5 | 流量追蹤：`insights.py pull`，看快照 `videos` 區塊 | `growth-loop.md` |

## 出錯怎麼辦

| 情況 | 做法 |
|---|---|
| IG 留言失敗（缺 `instagram_business_manage_comments` 權限、網路等） | **Reel 照樣算發布成功**，紀錄寫 `comment_error`、輸出有 warning。補權限（重新產生 token 時勾選）後，用下面的補留言 |
| 已發出的 Reel 要補第一則留言 | `publish_reel.py --handoff $H --backfill-ig-comment`（dry-run，會唯讀查重：紀錄已有 `comment_id`、或帳號底下已有一模一樣的留言就擋）→ 人說「發」→ 加 `--confirm`，寫一筆 `kind: reel_comment` |
| 已發布過 | 依 `video_id` 查發布紀錄，兩邊各自擋下，不重發 |
| 暫存清理失敗 | warning 會列出 tag，手動 `gh release delete <tag> --repo johnnyhwu/datasciocean-video-staging --yes --cleanup-tag` |

## 試用 Reel（`--trial`，2026-12-29，預設關閉）

用來測影片開頭：試用 Reel **只給非追蹤者看**，表現不好也不會打擾追蹤者。

```
uv run python $S/publish_reel.py --handoff $H --platform ig --trial            # dry-run；等於 --trial SS_PERFORMANCE
uv run python $S/publish_reel.py --handoff $H --platform ig --trial MANUAL     # 不自動轉正
```

| 轉正方式（官方 `trial_params.graduation_strategy`） | 意思 | 什麼時候用 |
|---|---|---|
| `SS_PERFORMANCE`（只寫 `--trial` 的預設） | 表現好時，平台**自動**轉成一般 Reel 給追蹤者看，不會再問 | 只有一個版本，表現好就想直接推 |
| `MANUAL` | 由人在 IG app 手動轉 | 同一支影片比較多個開頭，避免好幾個版本都被推給追蹤者 |

- **發布規則不變**：預設 dry-run，人說「發」才 `--confirm`。給人看 dry-run 時要說明是試用 Reel，以及會不會自動轉正。
- **只發 IG**：要加 `--platform ig`，沒加就擋下（不然測試影片會同時公開發到 Threads）。
- **比較多個開頭**：發布紀錄以 `video_id` 防重發，所以每個版本要有自己的 `handoff.json` 與 `video_id`，由 `datasciocean-video` 產出。同一支試用過之後，也不能再用一般 Reel 重發，要靠轉正。
- **失敗時不會改發一般 Reel**：平台拒絕就停下，輸出 `error`、結束碼 1、暫存照樣清掉。發佈那一步才失敗時不能確定有沒有發出，先到帳號看。
- **紀錄**：`state/ig-publish-log.jsonl` 那筆多一個 `trial`，快照 `videos` 多一個 `ig_trial`。**試用 Reel 不計入 E4**，它的觸及只有非追蹤者，不能和一般 Reel 混著比。
- **還沒驗證**：沒有真的發過。官方頁沒寫帳號資格、最低 API 版本（官方範例是 v27.0，程式預設 v25.0，可用 `IG_API_VERSION` 換）、能不能留言。`trial_params` 官方範例是 JSON body；程式走表單編碼，送 JSON 字串。`share_to_feed` 照官方範例不送。

## 發布節奏（實驗 E4，2026-12-27 起）

目標每週 2～3 支，兩支之間隔 48 小時以上；長片還沒公開的不發（留言會附長片連結）。基準、庫存、每週紀錄與判讀門檻都在 `growth/experiments.md` 的 E4。每發一支，就在那張每週節奏表補「實際」。

## 測試

`tests/test_publish_reel.py`（假 transport、假暫存，不連網）：dry-run 全文與不送請求、confirm 的呼叫順序與紀錄、留言缺權限不中斷、試用 Reel 的參數與失敗處理、補留言查重、已發布不重發、輸出不含 token。改了 `publish_reel.py`、`ig_api.py`、`threads_api.py` 或 `utm.py` 都要跑。

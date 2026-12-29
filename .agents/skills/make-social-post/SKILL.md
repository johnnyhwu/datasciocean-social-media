---
name: make-social-post
description: 把 concept-wiki 的觀念卡做成 IG 輪播與 Threads 串文的發布包，並用官方 API 發布到 IG 與 Threads（Stage 2）。使用者要「做貼文」「產生 IG／Threads」「為某個觀念出貼文」「規劃系列」「寫 hook」「渲染投影片」「審貼文」「發布到 IG／Threads」「記錄已發布」「下一則貼文」時使用。涵蓋選觀念、系列規劃、hook、內容規格 JSON、程式 A、渲染與程式 B、忠實者與讀者審查、批次檢查、發布包、IG 與 Threads 發佈、寫回狀態。新系列的視覺設計用 design-series-visuals。
---

# make-social-post：觀念卡 → 發布包 → 發布到 IG 與 Threads

輸入 `concept-wiki/` submodule 裡的觀念卡，輸出 `out/<series>/<concept>/` 發布包，經人確認後用官方 API 發布，並寫回狀態。**規則（只讀卡、卡是事實錨點 Fact Anchor、發布要經人確認、憑證只放 `.env`…）全部在 `AGENTS.md`，這裡不重複；違反任何一條就是做錯。**

## 開始前（新 session 從這裡起手，每次都做）

1. 環境與 submodule 照 `references/setup.md`（worktree、軟連結、`concept-wiki` 更新到最新、Chromium）。腳本一律在 repo 根目錄 `uv run python .agents/skills/make-social-post/scripts/<name>.py`；下面只寫腳本名。
2. **看現況**：`state.py status`（每個觀念各格式的狀態、存量）、`docs/status.md`（各系列進度與等人 review 的）。
3. **（新系列／規劃時）** 照 `references/batch-and-publish.md` §1 做多卡彈性合併規劃（貼文不需跟卡 1 對 1），決定合併方案、系列名與各則標題，理由寫進 `series.md` 的規劃備忘；整個系列做完、人 review 成品接受後才加 `members_locked: true` 並發第 1 則（同檔 §2）。
4. **決定這次做哪一則**：照系列檔 `series/<id>/series.md` 的 `members` 順序，找第一個還是 `not_tried` 的觀念；**先排除 `docs/status.md` 標「待人 review」、或 `out/` 已有發布包的**（做完但還沒標 `ready` 也會顯示 `not_tried`）。全都做完就回報，不重做。開工時從 `growth/plan.md` 挑 1～2 個 action 做實驗，記進 `_build/progress.md` 與 `growth/experiments.md`（`references/growth-loop.md` §3–4）。
5. 要做的觀念，**只讀它的卡**（`concept-wiki/wiki/concepts/<id>.md`），不讀 blog。同時讀 `concept-wiki/docs/card-format.md`（卡格式與 status 語意）。**卡上主張若附 `figures`，用 Read 實際打開圖檔看**（路徑 `concept-wiki/wiki/<file>`），不要只看路徑或圖說；圖只是參考，貼文要用就重製（`references/anchor-writing-rules.md`「參考圖」）。
6. 如果這次要**發布**，先看 `references/publish-flow.md` 的「發文前的前提」。

## 流程

```
[1] 選觀念、系列規劃 → [2] hook 候選（Claude 選一個）→ [3] 寫內容規格 spec.json
 → [4] 程式 A（check_a）→ [5] 渲染 + 程式 B（render）→ [6] 組發布文字（build_package）
 → [7] 自檢 + 審查：忠實者（嚴格）、讀者（要看圖）、編輯（不擋，但易懂／圖／所以呢／制式要處理；要看圖）→ [8] 批次層檢查（batch_check）
 → [9] 人最後確認 → [10] state.py ready → [11] 發布到 IG 與 Threads（人確認後）→ 寫回狀態
```

**先渲染、先過程式 B，再讓 subagent 審查**：版面檢查若逼撰寫者縮短文字，已通過的審查會作廢。subagent 審的是版面已定案的最終文字。程式 A、B 不算輪數，撰寫者可以自己先跑到通過。

| 步驟 | 做什麼 | 細節 |
|---|---|---|
| 1 | 選觀念、決定獨立或系列、系列檔 | `references/batch-and-publish.md` §1–3 |
| 2 | 5～6 個大膽的 hook 候選（至少 3 種樣態），最多一次小模型讀者參考，**Claude 選一個放封面，候選存 `_build/hook-candidates.md`，交成品時列出** | `references/hooks.md` |
| 3 | **先做版型規劃再寫字**：每張選好版型與「畫面」、術語在哪張定義、連續兩張不同圖型（`references/ig-carousel.md` §0）；選好哪一張是**可轉傳頁**、傳給誰（每則剛好一張，不放追蹤 CTA，同檔 §3b）；機制類的圖看 `design-series-visuals/references/brand-and-layouts.md` §4.2「機制 → 圖型」，沒有合適的就發明；帶數字的圖先過 `chart-thinking`；卡上附圖的主張先看圖再決定要不要重製（`fig_refs`，`references/anchor-writing-rules.md`「參考圖」）；獨立貼文的轉折張、延伸閱讀、導流連結、Threads 回覆自己決定，交成品時列出（`references/spec-json.md`「獨立貼文」）。Threads 預設輪播。再寫 `_build/spec.json`：投影片、Threads、caption，每個區塊標引用的 claim id | `references/spec-json.md`、`references/ig-carousel.md`、`references/threads-and-caption.md`、`references/anchor-writing-rules.md` |
| 4 | `check_a.py <spec.json>`，ERROR 清零 | `references/program-a.md` |
| 5 | 渲染：米色模板系列用 `render.py <spec.json>`；Dark Editorial × Bento 系列用 `uv run python series/<系列 id>/render_slides.py <spec.json>`（獨立貼文在 `standalone/<觀念 id>/`）。程式 B 全過；`contact_sheet.py <發布包資料夾>` 拼縮圖；**自己逐張用 Read 看渲染後的 PNG** | `references/program-b.md`、`design-series-visuals/references/dark-editorial-bento.md` |
| 6 | （在 `contact_sheet.py` 之後）`build_package.py <spec.json>`：產生人看的 `README.md`、`ig/post.md`、`threads/post.md`、審查用的 `_build/post-with-refs.md`／`post-reader.md`，並更新 `out/README.md` 索引 | `references/threads-and-caption.md` |
| 7 | **先照 `references/self-check.md` 自檢**，再派忠實者、讀者（附圖）、編輯（附圖）；**有 `fig_refs` 再派重製圖審查者**（`references/figure-prompt.md`，看原圖＋主張＋重製圖）；`verify_faithful.py`、`verify_reader.py`、`verify_figure.py`。**審查全過就 `spec_diff.py --mark`**；之後再新增文字或改數字，用 `spec_diff.py` 列出範圍重審 | `references/review-loop.md`、`references/self-check.md` |
| 8 | `batch_check.py <spec>...`（參數順序 = 預計發文順序） | `references/batch-and-publish.md` §4 |
| 9–10 | 給人看貼文 `README.md`（含縮圖）、`ig/post.md`、`threads/post.md`；交成品時列出 hook 候選與選擇理由、可轉傳頁是第幾張與傳給誰、新增的圖型、沒採用的審查建議與理由；人 review 說沒問題後 `state.py ready <觀念> <格式> <發布包> --hook-accepted`（兩個格式各一次） | `references/batch-and-publish.md` §5–6 |
| 11 | **發布**：`series_links.py --write`（系列已有發布的前幾則時；要在 IG `--confirm` 之前）＋ `prepare` → push `ig/jpg/` → IG `preflight` → IG dry-run → 人說「發」→ `--confirm` → Threads dry-run → `--confirm`；成功後自動寫回 state；**發完跑 `insights.py pull` 做流量追蹤與判讀**（`growth-loop.md` §1–2） | **`references/publish-flow.md`**（照做）、`references/instagram-publish.md`、`references/threads-publish.md` |

**Reels／Threads Video**（Short 影片，不走上面的流程）：由根目錄 `distribute` 呼叫 `publish_reel.py --handoff <handoff.json>`，照 `references/reel-publish.md`。

新系列的視覺（哲學、風格、模板）用 `design-series-visuals` 做，不先出草圖與樣張給人（`AGENTS.md` 規則 12，人只 review 成品）；系列已有模板就直接用，同一系列的所有貼文用同一版模板。

## 新增格式

格式是插件：每種格式各自定義結構規則、寫作規則、審查清單、輸出欄位；格式之間共用 hook 候選、引用標記機制、回歸測試。新格式加進來時，所有觀念的該格式自動視為 `not_tried`（`state/` 裡沒有該格式的鍵就是 not_tried），成為候選。觀念卡不用改。目前只有 `ig_carousel` 與 `threads_thread`（Reels／Threads Video 走外掛介面，不是觀念卡格式）。

## 腳本（`scripts/`）

| 腳本 | 用途 |
|---|---|
| `check_a.py` | 程式 A：引用標記、比較詞、限定條件、數字、字數、重疊率、用語… |
| `render.py`、`diagrams.py` | 米色模板系列的渲染引擎與程式 B：spec.json + 系列模板 → 1080×1350 PNG，並做版面檢查，寫 `_build/checks-b.json`、`alt-text.json`；`diagrams.py` 是 `diagram` 各圖型的畫法，**開頭的說明是圖型欄位的唯一清單** |
| `bento.py` | Dark Editorial × Bento 的共用渲染核心與程式 B，由各系列的 `render_slides.py` import，不單獨執行 |
| `build_package.py` | 由 spec.json 產生人看的入口（`README.md`、`ig/post.md`、`threads/post.md`）、審查用貼文文字，並更新 `out/README.md` 與系列索引；`--refresh` 只重寫 README 與索引（發布成功後由發布程式自動呼叫） |
| `contact_sheet.py` | 把投影片拼成縮圖總覽 |
| `verify_faithful.py`、`verify_reader.py`、`verify_figure.py` | 驗證忠實者／讀者／重製圖審查者的 JSON：引用逐字出自卡或貼文、分級、陷阱題；重製圖要有原圖位置與讀到的內容 |
| `batch_check.py` | 批次層檢查：相鄰 hook 樣態、相鄰系列色、模板 hash、標題一致、存量 |
| `ig_publish.py`、`ig_api.py` | IG 官方 API 發佈：prepare／preflight／publish（dry-run 預設，`--confirm` 才發）、token 管理 |
| `threads_publish.py`、`threads_api.py` | Threads 官方 API 發佈整串：publish／link-post／rollback／delete／token-info（dry-run 預設；中途失敗可續發；選填 `topic_tag`，發布後回讀）。`link-post` 發第二波「原生文字＋連結卡」（E3，`publish-flow.md` 步驟 11）。`publish --crossreshare-to-ig` 同時分享成 IG 限時動態（預設關閉，E6，步驟 7a） |
| `publish_common.py`、`hosting.py` | 兩個平台共用：`.env` 讀寫、token 效期與自動 refresh、JPEG 驗證；圖片託管介面（GitHub raw 網址） |
| `spec_diff.py` | 審查後的改動範圍：目前 spec 與上次審查通過的版本差在哪些區塊（給忠實者的 `{ONLY_BLOCKS}`）；`--mark` 記下通過版本；也記每張 PNG 的雜湊，審查後圖變了會列「圖變了」 |
| `series_links.py` | Threads 最後一則的「同系列」：把已發布的貼文從「（尚未發布）」補成標題＋網址（dry-run／`--write`）；發布 dry-run 會擋沒補的 |
| `series_deps.py` | 系列規劃：列出該合併成一則的候選（輔助，不是偵測器；最後由 Claude 判斷） |
| `state.py` | 各觀念各格式的狀態（`not_tried`／`ready`／`published`／`unsuitable`）、發布紀錄、回補清單（`state/`）；`schedule list／due／add／insert` 維護發文排程（`batch-and-publish.md` §3） |
| `insights.py` | 流量追蹤（唯讀）：抓每則已發布貼文（`posts`，觀念 id）、第二波連結卡（`link_posts`，觀念 id）與 Reels／Threads Video（`videos`，`video_id`）的指標、帳號追蹤數與 Threads 帳號層級數據，寫 `growth/snapshots/`；固定印第 3／7 天對齊表與對照實驗（`align` 只印這兩段）；輸出前拿掉 token |
| `publish_reel.py` | 外掛介面：吃 `datasciocean-video` 的 `handoff.json`，發 IG Reels（含第一則留言、`--backfill-ig-comment` 補留言）與 Threads Video（dry-run 預設，`--confirm` 才發）；`--trial` 發成只給非追蹤者看的試用 Reel（預設關閉）；給根目錄 `distribute` 用，流程見 `references/reel-publish.md` |
| `utm.py` | 根目錄契約 6：對 `datasciocean.com` 連結冪等附加 UTM（`threads_publish.py`、`publish_reel.py` 自動呼叫） |
| `cardlib.py` | 共用：唯讀解析觀念卡（含主張附的 `figures`：圖路徑、缺檔報錯、sha256 核對）、系列與發布包路徑、文字正規化與逐字比對 |

**腳本參數**：`check_a`、`render`、各系列的 `render_slides.py`、`build_package`、`spec_diff`、`series_links` 吃 `_build/spec.json`；`contact_sheet`、`ig_publish`、`threads_publish`、`state.py ready` 吃發布包資料夾。跑超過 2 分鐘的指令（`ig_publish.py preflight`、全部回歸測試）用 Bash 的 `run_in_background`（不要自己串 `&`）。`state.py ready` 的格式名是 `ig_carousel`／`threads_thread`（打錯會報錯）。改 spec 的中文文字用 Python 取代，不用 `sed -i`（macOS 的 BSD sed 要 `-i ''`，中文與引號容易出錯）。**全篇換詞**（例：人要「把握」改「信心」，2026-11-17）：不動引用的原文標題（`series.md` 的「文章標題」、caption 導流行）；換完搜尋疊字（「信心（信心）」），用 `diff` 逐行看過；被換掉的詞加進 `config/terms.yaml`，程式 A 才擋得住下次。

`render.py`、`build_package.py` 對**已發布**的貼文預設拒絕，要重做才加 `--force`（發布後要更新 README 與索引用 `--refresh`，不用 `--force`）。`ig_publish.py`、`threads_publish.py` 的 `publish` 與 `link-post` 都有 `--summary`（縮短版輸出，給人看 dry-run 用）。

改了任何腳本或審查流程，跑 `AGENTS.md`「測試」列的全部回歸測試。

## 派發 subagent 的做法

- 提示詞在 `references/*-prompt.md`：把全文貼進派發訊息、填好檔案路徑（審查者只准讀指定的檔案，讀不到提示詞檔）；放行項逐項列出（`review-loop.md`）。審查者看不到撰寫者推理，每輪用全新 subagent。
- 並行上限 20；派完用檔案數核對應到／實到。
- 審查者遇到用量限制或電腦睡眠中斷時，用 `SendMessage` 對同一個 subagent 說「繼續」，它會接著跑；不要重派（會多花一輪）。
- **做系列時並行**（2026-11-10）：第 N 則的審查在背景跑時就先寫第 N+1 則；第 N 則審查學到的寫法（用語、節奏、標題句型），派第 N+1 則審查之前先套用，省一輪。
- 審查產出（JSON）放 `_build/reviews/`；每則貼文在 `_build/progress.md` 記進度，對話被壓縮或換 session 才接得上。**格式**：最上面固定一個「現況」區塊（10 行內，每次更新時覆寫，不累加）——做到哪一步、各審查者通過的輪次、**等人決定的事**、下一步；下面才是依日期累加的歷史（改了什麼、為什麼、不採用的建議與理由）。接手時只讀現況區塊，需要細節再往下找。hook 候選另存 `_build/hook-candidates.md`。

## 範例

- **首選**：`out/bash-agent/bash-vs-typed-tools-results/`（Dark Editorial × Bento 視覺、7 張高完讀弧線、封面對照、作弊插曲、冷靜濾鏡、可收藏選型決策圖、Threads 工程師原生節奏）。
- **既有米色系列參考**：skillopt 第 2、3 則（雙卡）、SAG 第 1～3 則（`recap`、`scoreboard`、`rails`、`gate`）、Cerebras 三則（敘事順序）、Bradley-Terry（LaTeX）。jev-cascade 寫法過時，不當範例；`tests/fixtures/` 只給測試用。

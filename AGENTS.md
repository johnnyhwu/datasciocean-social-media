# AGENTS.md

這個 repo 是 **Presentation Layer（Stage 2）**：把 `concept-wiki` 的觀念卡做成 IG 輪播與 Threads 串文，用官方 API 發布（DataSci Ocean，繁體中文）；另提供 Reels／Threads Video 的外掛發布介面。**事實正確是底線，讓觀眾想看、覺得切身相關是本層的 Top Priority。** 進入專案先讀完這份；這裡只放原則、權責與去處，細節都在 skill 與 `references/`，**同一條規則只寫在一處**。

```
datasciocean-concept-wiki（Stage 1，submodule：concept-wiki/，唯讀）
  觀念卡 wiki/concepts/*.md ──[Stage 2]──> out/<系列>/<觀念>/ 發布包 ──[人確認後，官方 API]──> IG 輪播、Threads 串文
datasciocean-video 的 handoff.json ──[根目錄 distribute 呼叫 publish_reel.py]──> IG Reels、Threads Video
```

路徑簡寫：本檔的 `references/…` 都在 `.agents/skills/make-social-post/` 底下；`_build/…`、`ig/…`、`threads/…` 都在各貼文的發布包 `out/<系列>/<觀念>/` 底下。文件裡寫的「Claude」「Agent」都指執行本 repo 任務的 Repo Agent，「人」指使用者。

## 誰負責什麼

| 角色 | 負責 | 不做 |
|---|---|---|
| **Repo Agent**（你） | 在自己的 worktree 做貼文、驗證、測試、推分支、開 PR；人確認後發布到 IG／Threads；抓成效快照；保管本平台憑證 | 不改其他 repo 與 `concept-wiki/`；不改根目錄文件；**不自行 merge PR、不自行刪 worktree 或分支** |
| **Root Main Agent** | 派工、開與收 worktree、PR 把關與合併、跨 repo 交接（`distribute` 會在本 repo 的 worktree 執行 `publish_reel.py`）、跨平台成效彙整（`analytics`） | 不代寫本 repo 的內容與程式 |
| **人** | review 成品、同意發布、裁決爭議 | 不做手動事項（回補、按鈕、檢查清單都不丟給人） |

- **授權只來自人**：Root 的派工簡報寫明「開 PR」就可以 commit、推分支、開 PR；但**發布**要簡報寫明人已同意發哪一則，沒寫就停下來問（Threads 回補除外，規則 9）。
- 發現卡或上游有錯、需要改契約：不動手修，寫進回報，由 Root 派工。

## 開工與收工

1. **worktree**：通用規則見根目錄 `AGENTS.md` §3（其中「清理 worktree」由 Root 做）；本 repo 的 submodule、軟連結與環境檢查照 `references/setup.md`。環境全在 repo 內，**不裝任何東西到全域**；腳本一律 `uv run python <script>`。
2. **做貼文**從 `make-social-post/SKILL.md`「開始前」起手。做到哪寫進該貼文 `_build/progress.md` 最上面 10 行內的「現況＋下一步」，對話中斷後才接得上。
3. **開 PR 前**：`git fetch origin && git merge origin/main`；測試照下面「測試」；改了 skill、腳本或跨 repo 介面，同一個 PR 更新本檔。只 `git add` 自己改的檔案，不加軟連結（`.env`、`.venv`、`.playwright-browsers`）。
4. **收工**：回報 PR 網址、測試結果、要人決定的事，然後停下；合併與清理 worktree 由 Root 做。

## 要做什麼就讀什麼

| 要做的事 | 讀 |
|---|---|
| 做下一則貼文、規劃系列、寫 hook、審貼文、記錄已發布 | `.agents/skills/make-social-post/SKILL.md` |
| 發布到 IG 與 Threads | `references/publish-flow.md`（照做） |
| 開新系列、設計模板、新增版型或圖型、調整品牌常數 | `.agents/skills/design-series-visuals/SKILL.md` |
| 帶數字的圖：該用什麼圖、有沒有支撐主標、怎麼評圖 | `.agents/skills/chart-thinking/SKILL.md` |
| Reels／Threads Video 外掛發布、IG 第一則留言與補留言、試用 Reel（`--trial`，預設關閉） | `references/reel-publish.md` |
| 哪天發哪一則（`state/schedule.yaml`） | `references/batch-and-publish.md` §3；`state.py schedule list`／`due`／`add`／`insert`（插入並順延）。排程只提醒、不發文 |
| 流量追蹤與改進、進行中的實驗與改前基準 | `references/growth-loop.md`；狀態在 `growth/`（先讀 `growth/README.md`；實驗 E1～E6 在 `growth/experiments.md`） |
| 第二波「原生文字＋連結卡」（Threads，E3） | 寫法 `references/threads-and-caption.md` §1；發布 `references/publish-flow.md` 步驟 11 |
| 可轉傳頁（每則輪播剛好一張，寫明傳給誰；取代已停用的追蹤 CTA，E5） | `references/ig-carousel.md` §3b |
| Threads 跨發 IG 限時動態（`--crossreshare-to-ig`，預設關閉，E6） | `references/threads-publish.md`；發布 `references/publish-flow.md` 步驟 7a |
| 卡的格式、`status` 語意 | `concept-wiki/docs/card-format.md` |
| 參數（張數、字數、詞表、輪數、存量）與用語對照 | `config/params.yaml`、`config/terms.yaml` |
| 每則的狀態與發布網址 | `state.py status`、`state/<觀念 id>.yaml`、`out/README.md`（程式產生） |
| 各系列進度、跨系列決定、待決事項 | `docs/status.md`；單一系列的規劃理由在 `series/<系列 id>/series.md` |

## 不可違反的規則

編號固定（skill、references、程式註解會引用「規則 N」），新增只往後加。

1. **只讀卡，不讀 blog；卡是事實錨點，不是表達牢籠。** 數字、實驗條件、論文歸因、技術因果、核心限定條件鎖死在卡上；業界背景、日常痛點、反差提問、比喻與口語渲染可以加，但不捏造數據（`references/anchor-writing-rules.md`「鎖死的與放寬的」）。
2. **單向。** 不修改卡、不退回 Stage 1；寫不出合格貼文就在 `state/` 標 `unsuitable` 附原因，或刪掉那張投影片。
3. **`pending_author_confirmation` 的主張一律不用；`author_confirmed` 的寫法取保守。**
4. **審查者要獨立、要嚴格。** 每輪全新 subagent、看不到撰寫者推理；忠實者預設不通過、必須引用卡上原文；撰寫者不能反駁，只能標「爭議」交給人；審查後改了文字、數字或圖要重審改過的區塊（`references/review-loop.md`）。
5. **能用程式強制的規則就寫在程式裡**（`make-social-post/scripts/`）；LLM 只做需要判斷的事。
6. **每個數字都要有比較對象；錨點類型決定寫法**（`references/anchor-writing-rules.md`）。
7. **限定條件綁在主張上，但不塞成句中括號**：放在專屬視覺模組（開發插曲、冷靜濾鏡、選型前提），不寫打斷閱讀的防禦句（`references/ig-carousel.md`）。
8. **圖片由程式產生**，LLM 只產內容規格或可重現的渲染腳本，不用 AI 生圖；新系列優先 Dark Editorial × Bento（`design-series-visuals/references/dark-editorial-bento.md`）；圖要直接支撐主標（`chart-thinking`）；已發布的貼文不重渲。
9. **發布一定要經人確認。** `ig_publish.py`、`threads_publish.py`、`publish_reel.py` 預設 dry-run，人明確說「發」才加 `--confirm`，不在同一輪自己決定；dry-run 有 problems／warnings 就停下來問；不重複發、不用真實貼文測試。唯一例外：Threads 回補 dry-run 乾淨就直接 `--confirm`（`references/publish-flow.md`）。
10. **貼文不提 podcast，不加 AI 揭露**（podcast 連結只放個人檔案）。
11. **寧可暫停，也不降低標準**：存量不足就暫停發文，不放行未通過審查的內容。
12. **預設由 Agent 從頭做到尾，人只 review 成品**：選卡與合併、系列名與標題、hook、版型、新圖型、轉折張與導流連結都由 Agent 決定，不中途問人、不先出樣張；審查全過才交成品並列出 hook 候選與選擇理由。**仍要問人**：審查爭議、輪數用完仍有 blocker、要違反本檔規則的取捨、發布；問人時用白話說明這是什麼、各選項的下游後果、發出去的樣子與你的建議。
13. **審查者要求改人選的 hook 時要告知人**（原文、改後、原因）；語氣或留白的爭議標「爭議」交給人。
14. **封面 hook 以「吸引點擊＋切身相關」為第一優先，不欺騙為界**：從讀者痛點與工程取捨切入、去論文縮寫化，封面獨立可懂、圖上不放 emoji（`references/hooks.md`）。
15. **commit、push、開 PR 要有授權**：人明確要求，或派工簡報寫明才做，否則先問；一律走分支與 PR，**不直接推 `main`、不自行 merge**。唯一例外：發布用的 `ig/jpg/` 要在 `main` 上才有公開網址，照 `references/publish-flow.md` 步驟 2 單獨推。不是這次改的變更（例如 submodule 指標）先說明再問。
16. **憑證只放 `.env`**：token 與 App Secret 不得出現在聊天、log、錯誤訊息、commit；不 `cat .env`、不請人貼 token，用 `whoami`、`token-status`、`token-info` 檢查；失效時由人重新產生並自己貼進 `.env`（`references/publish-flow.md` §3）。
17. **卡上主張附的圖（`figures`）只是參考，不是證據**：要用就由程式重製、範圍不放大、要派重製圖審查者（`references/anchor-writing-rules.md`「參考圖」、`references/figure-prompt.md`）。

**範圍外（不要做）**：帳號設定、頭像、簡介、發文時段；英文版（語言是參數 `lang: zh-TW`）；限時動態（唯一例外：Threads 官方跨發，E6）、精選集、置頂、IG 回補（API 不支援，人也不手動做）。

## 跨 repo 介面

契約的 SSOT 是根目錄 `docs/contracts.md`，本 repo 只實作、不改契約：

- **觀念卡**：和 `concept-wiki` 只透過卡的格式交接，契約是 `concept-wiki/docs/card-format.md`；卡上不放發布格式欄位。
- **契約 2**：`handoff.json` → `publish_reel.py`。
- **契約 5**：`insights.py` 寫 `growth/snapshots/`，`posts` 與 `link_posts`（第二波連結卡）以觀念 id、`videos` 以 `video_id` 為 key（試用 Reel 多一個 `ig_trial`）；欄位只增不改（說明在 `insights.py` 開頭）。
- **契約 6**：`utm.py` 對 `datasciocean.com` 連結自動、冪等附 UTM（Threads 回覆是 `reply`、第二波連結卡是 `post`）。
- `state/schedule.yaml` 由根目錄的 SessionStart hook 讀取；只用 `state.py schedule add`／`insert` 改，不手改格式。

## 測試

改了任何程式檢查、審查、渲染或發布流程，重跑全部回歸測試（約 10 分鐘以上，用背景執行）：

```
for f in tests/test_*.py; do uv run python $f || echo "FAIL $f"; done
```

新增檢查要加「故意做壞的版本」，新增圖型在 `tests/test_diagrams.py` 補正案與壞案。只改貼文內容時不用跑全部：改 `_build/spec.json` 後依序重跑 `check_a.py` → 渲染 → `contact_sheet.py` → `build_package.py`（`make-social-post/SKILL.md`「腳本」）；已審過的貼文再用 `spec_diff.py` 列出範圍重審（規則 4）。

## 目錄

```
.agents/skills/make-social-post/      做貼文與發布：SKILL.md、references/、scripts/
.agents/skills/design-series-visuals/ 系列視覺哲學、版型、品牌常數
.agents/skills/chart-thinking/        選圖與評圖（upstream/ 為 MIT 上游資料）
.claude/skills                        指向 ../.agents/skills 的 symlink（勿刪）
concept-wiki/                         submodule：觀念卡（唯讀）
assets/                               內嵌字型、KaTeX、品牌圖
config/                               人會改的設定：params.yaml、terms.yaml
series/<系列 id>/、standalone/<觀念 id>/  系列或獨立貼文的規劃、philosophy.md、模板或 render_slides.py
growth/                               流量追蹤：plan.md、experiments.md、reports/、snapshots/
state/                                <觀念 id>.yaml、backfill.md、schedule.yaml、*-publish-log.jsonl（真實發文紀錄，不要刪）
out/                                  發布包（程式產生）；入口 out/README.md；每則的真相來源是 _build/spec.json
docs/                                 status.md（系列進度與待決）、stage2-token-usage.md（用量紀錄）
tests/                                回歸測試 test_*.py ＋ fixtures/（只給測試用）
```

**維護文件**：沒寫到的情況照最接近的前例判斷，交成品時說明。人的新回饋寫進對應的 reference，不寫進本檔；過時的就刪，不留「已完成」的待辦。

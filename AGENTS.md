# AGENTS.md

這個 repo 是 **Presentation Layer（Stage 2）**：把 `concept-wiki` 的觀念卡做成 IG 輪播與 Threads 串文，用官方 API 發布（DataSci Ocean，繁體中文）；另提供 Reels／Threads Video 的外掛發布介面。**事實正確是底線，讓觀眾想看、覺得切身相關是本層的 Top Priority。** 進入專案先讀完這份；細節都在 skill 與 `references/`，**同一條規則只寫在一處**，這裡只放原則與去處。

```
datasciocean-concept-wiki（Stage 1，submodule：concept-wiki/，只讀）
  觀念卡 wiki/concepts/*.md ──[Stage 2]──> out/<系列>/<觀念>/ 發布包 ──[人確認後，官方 API]──> IG 輪播、Threads 串文
datasciocean-video 的 handoff.json ──[根目錄 distribute 呼叫 publish_reel.py]──> IG Reels、Threads Video
```

兩個 repo 只透過觀念卡格式交接（契約：`concept-wiki/docs/card-format.md`）。格式是插件（`make-social-post/SKILL.md`「新增格式」），觀念卡不放格式欄位。

## 要做什麼就讀什麼

| 要做的事 | 讀 |
|---|---|
| 做下一則貼文、規劃系列、寫 hook、審貼文、發布到 IG 與 Threads、記錄已發布 | `.agents/skills/make-social-post/SKILL.md`（新 session 從「開始前」起手；發布照 `references/publish-flow.md`） |
| 開新系列、設計模板、新增版型或圖型、調整品牌常數 | `.agents/skills/design-series-visuals/SKILL.md` |
| 帶數字的圖：該用什麼圖、有沒有支撐主標、怎麼評圖 | `.agents/skills/chart-thinking/SKILL.md` |
| **Reels／Threads Video 外掛發布**（根目錄 `distribute` 呼叫）、IG 第一則留言與補留言 | `make-social-post/references/reel-publish.md` |
| 卡的格式、`status` 語意 | `concept-wiki/docs/card-format.md` |
| 流量追蹤與改進（目標：讀者與追蹤人數變多） | `make-social-post/references/growth-loop.md`；狀態在 `growth/`（先讀 `growth/README.md`） |
| 參數（張數、字數、詞表、輪數、存量）與用語對照 | `config/params.yaml`、`config/terms.yaml` |
| 各系列進度、發布網址、待決事項 | `docs/status.md`、`state.py status` |
| 哪天發哪一則（每天 1 則的發文排程，根目錄 SessionStart hook 讀它提醒） | `state/schedule.yaml`；`state.py schedule list`／`due [--date D]`／`add <觀念> [--date D]`（沒給日期就接在最後一天隔天；只收 ready、有獨立發布包的主卡）。排程只提醒、不發文：到期照 `publish-flow.md` 跑 dry-run，人說「發」才 `--confirm`。格式固定（`cadence`、`timezone`、`queue` 每項 `date`／`concept`／`series` 三行），不用 YAML 套件也能解析，不要手改成別的寫法 |

環境全在 repo 內（`.venv/`、`.uv-cache/`、`.playwright-browsers/`），**不要裝任何東西到全域**；腳本一律 `uv run python <script>`（`references/setup.md`）。

## 不可違反的規則

編號固定（skill 與 references 會引用「規則 N」），新增只往後加。

1. **只讀卡，不讀 blog；卡是事實錨點，不是表達牢籠。** 數字、實驗條件、論文歸因、技術因果、核心限定條件鎖死在卡上；業界背景、日常痛點、反差提問、比喻與口語渲染可以加，但不捏造數據（`references/anchor-writing-rules.md`「鎖死的與放寬的」）。
2. **單向。** 不修改卡、不退回 Stage 1；寫不出合格貼文就在 `state/` 標 `unsuitable` 附原因，或刪掉那張投影片。
3. **`pending_author_confirmation` 的主張一律不用；`author_confirmed` 的寫法取保守。**
4. **審查者要獨立、要嚴格。** 每輪全新 subagent、看不到撰寫者推理；忠實者預設不通過、必須引用卡上原文；撰寫者不能反駁，只能標「爭議」交給人；審查後改了文字、數字或圖要重審改過的區塊（`references/review-loop.md`）。
5. **能用程式強制的規則就寫在程式裡**（`scripts/`：引用、數字、字數、座標軸、重疊、對比度、用語、批次、發布前檢查）；LLM 只做需要判斷的事。
6. **每個數字都要有比較對象；錨點類型決定寫法**（`references/anchor-writing-rules.md`）。
7. **限定條件綁在主張上，但不塞成句中括號**：放在專屬視覺模組（開發插曲、冷靜濾鏡、選型前提），不寫打斷閱讀的防禦句（`references/ig-carousel.md`）。
8. **圖片由程式產生**，LLM 只產內容規格或可重現的渲染腳本，不用 AI 生圖；新系列優先 Dark Editorial × Bento，自訂 `render_slides.py` 的工程鐵則見 `design-series-visuals/references/dark-editorial-bento.md`；圖要直接支撐主標（`chart-thinking`）；已發布的貼文不重渲。
9. **發布一定要經人確認。** `ig_publish.py`、`threads_publish.py`、`publish_reel.py` 預設 dry-run，人明確說「發」才加 `--confirm`，不在同一輪自己決定；dry-run 有 problems／warnings 就停下來問；不重複發、不用真實貼文測試。例外：Threads 回補 dry-run 乾淨就直接 `--confirm`（`references/publish-flow.md`）。
10. **貼文不提 podcast，不加 AI 揭露**（podcast 連結只放個人檔案）。
11. **寧可暫停，也不降低標準**：存量不足就暫停發文，不放行未通過審查的內容。
12. **預設由 Agent 從頭做到尾，人只 review 成品**（人 2026-11-10）：選卡與合併、系列名與標題、hook、版型、新圖型、轉折張與導流連結都由 Agent 決定，不中途問人、不先出樣張；審查全過才交成品並列出 hook 候選與選擇理由。**仍要問人**：審查爭議、輪數用完仍有 blocker、要違反本檔規則的取捨、發布；問人時說明選項的下游後果並附發出去的樣子。
13. **審查者要求改人選的 hook 時要告知人**（原文、改後、原因）；語氣或留白的爭議標「爭議」交給人。
14. **封面 hook 以「吸引點擊＋切身相關」為第一優先，不欺騙為界**：從讀者痛點與工程取捨切入、去論文縮寫化，封面獨立可懂、圖上不放 emoji（`references/hooks.md`）。
15. **不要自己 commit 或 push**，時機由人決定（人明確要求時例外；不是這次改的變更，例如 submodule 指標，先說明再問）。發布前 push `ig/jpg/` 見 `publish-flow.md`。
16. **憑證只放 `.env`**：token 與 App Secret 不得出現在聊天、log、錯誤訊息、commit；不 `cat .env`、不請人貼 token，用 `whoami`、`token-status`、`token-info` 檢查。
17. **卡上主張附的圖（`figures`）只是參考，不是證據**：要用就由程式重製、範圍不放大、要派重製圖審查者（`references/anchor-writing-rules.md`「參考圖」、`figure-prompt.md`）。

## 範圍外（不要做）

帳號設定、頭像、簡介、發文時段；英文版（語言是參數 `lang: zh-TW`）；限時動態、精選集、置頂、IG 回補（API 不支援，人也不手動做）。

## 跨 Repo 介面與 Worktree（只列本 repo 的差異）

- **跨 repo 契約的 SSOT 在根目錄 `docs/contracts.md`**：契約 2（`handoff.json` → `publish_reel.py`）、契約 5（`insights.py` 寫 `growth/snapshots/`，`posts` 以觀念 id、`videos` 以 `video_id` 為 key）、契約 6（`utm.py` 自動冪等附 UTM）。本 repo 只實作，不改契約；跨平台總成效與選題由根目錄 `analytics` 唯讀彙整。
- **Worktree 開工**（通用規則見根目錄 `AGENTS.md` §3、`docs/concurrency-and-herdr.md`）：`git submodule update --init`；軟連結主 clone 的 `.env`、`.venv`、`.playwright-browsers`（已在 `.gitignore`），移除 worktree 前 `rm -f` 這些軟連結。**例外**：發布用的 `ig/jpg/` 要在 main 上才有公開網址，worktree 內以 `git push origin HEAD:main` 單獨推（`publish-flow.md` 步驟 2）。

## 目錄

```
.agents/skills/make-social-post/      做貼文與發布：SKILL.md、references/、scripts/
.agents/skills/design-series-visuals/ 系列視覺哲學、版型、品牌常數
.agents/skills/chart-thinking/        選圖與評圖（upstream/ 為 MIT 上游資料）
concept-wiki/                         submodule：觀念卡（唯讀）
config/                               人會改的設定：params.yaml、terms.yaml
series/<系列 id>/、standalone/<觀念 id>/  系列或獨立貼文的 series.md／standalone.md、philosophy.md、templates/
growth/                               流量追蹤：plan.md、experiments.md、reports/、snapshots/
state/                                <觀念 id>.yaml、backfill.md、schedule.yaml（發文排程）、*-publish-log.jsonl（真實發文紀錄，含測試與 Reels，不要刪）
out/                                  發布包（程式產生）；入口 out/README.md → 各貼文 README.md；真相來源是 _build/spec.json
docs/                                 status.md（進度與網址）、stage2-token-usage.md
tests/                                回歸測試 test_*.py ＋ fixtures/（只給測試用）
```

改內容就改該貼文 `_build/spec.json`，依序重跑 `check_a.py` → `render.py` → `contact_sheet.py` → `build_package.py`；各腳本吃 spec.json 還是發布包資料夾見 `make-social-post/SKILL.md`「腳本」。`config/`、`series/`、`state/` 放根目錄，是因為它們是人會改、會審、會長期累積的資料；`.agents/` 只放 Agent 的流程與腳本。

## 工作方式

- **流程**：`make-social-post/SKILL.md`；寫法（2026-12-01 定案基準：3 秒掃描、5～9 張高濃度弧線、Threads 工程師口吻）在 `references/ig-carousel.md`、`threads-and-caption.md`；多卡彈性合併（貼文不必跟卡 1 對 1）在 `references/batch-and-publish.md` §1–2。
- **腳本行為補記（2026-12-13，always-on）**：系列檔 `recap: false` → 程式 A 不要求系列第 2 則以後放回顧頁（零前情提要的系列，`ig-carousel.md`「第 2 張」）；caption 的圖片來源行，參考圖圖說都標「本站」時寫「改繪自原文章的概念圖」，否則照舊寫「改繪自原始論文的圖表」（`anchor-writing-rules.md`「參考圖」第 5 點）。
- **送審前自檢** `references/self-check.md`；**流量追蹤**每次發布後由 Agent 自己做（`growth-loop.md`）。
- **進度寫進檔案**：每則 `_build/progress.md` 最上面是 10 行內的「現況＋下一步」，對話中斷後才接得上。
- **要問人時用白話說清楚**（這是什麼、選了會怎樣、代價、建議）；人不做手動事項。
- **改了任何程式檢查、審查或發布流程，重跑全部回歸測試**（約 10 分鐘以上，用背景執行）：`for f in tests/test_*.py; do uv run python $f || echo "FAIL $f"; done`；新增檢查要加「故意做壞的版本」，新增圖型在 `tests/test_diagrams.py` 補正案與壞案。改了 skill、腳本或跨 repo 介面，同一個 PR 更新本檔。
- skill 與 `references/` 是依實測整理的，有疑問以它們為準；沒寫到的照最接近的前例判斷，交成品時說明。整理 repo 時順便檢查：回饋是否已寫進對應的 reference、有沒有過時內容、memory 有沒有和 repo 重複（重複的刪 memory）。範例貼文見 `make-social-post/SKILL.md`「範例」。

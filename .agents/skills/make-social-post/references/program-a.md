# 程式 A：標記與格式檢查（`check_a.py`）

貼文被改寫過，不能比對字面，所以靠「標記編號」：每個區塊（hook、投影片、Threads 的正文／每則串文／最後一則、caption 第一句）都要標它引用的 claim id，或標「結構」。**引用只證明「有對應」，不證明意思沒走樣**；走樣由忠實者判斷。

`uv run python .agents/skills/make-social-post/scripts/check_a.py out/<series>/<concept>/_build/spec.json`：ERROR 清零才算過；HINT 交給忠實者重點檢查。程式 A 不算審查輪數，撰寫者可自己先跑到通過。

## ERROR（退回）

| 檢查 | 抓什麼 |
|---|---|
| 每個區塊至少引用一條主張，或標「結構」 | 撰寫者自己加的內容 |
| 引用的主張必須存在 | 引用錯 id |
| 引用的主張必須是 `normal` 或 `author_confirmed` | 用了 pending 的主張 |
| 結構區塊不得含數字；字數不得超過 `structure_text_max_chars`（12 字） | 把主張偷偷標成結構來躲檢查 |
| 區塊裡每個數字（逐欄位抽取，不得串接）所屬的引用主張必須有 `comparison_target`（或 `numeric_kind: non_comparative`） | 沒有比較對象的數字 |
| 圖上出現的名稱（拉丁字詞：模型名、系統名）要被引用的主張涵蓋；人決定放在圖上、但卡上沒有的（例如論文網址）用 spec 頂層 `latin_allow: ["arxiv.org", "abs"]` 放行（只在人要求時用） | 名稱沒有來源 |
| 比較詞與全稱詞（`comparative_words`）出現在貼文，卻不在引用主張的 text、source_quotes、qualifiers 裡（`comparative_exempt` 裡的詞先去掉再比，例如「最後」的「最」） | 派生的比較判斷是最常見的走樣來源 |
| 中文 AI 腔黑名單（`ai_tone_blacklist`）；出現「podcast」 | 風格與規則違反 |
| 前向指稱（`ambiguous_forward_refs`：「系列後面」「後面會再細講」「後面幾則」…） | 會被讀成這則的後面幾頁；寫成「此系列的後續 post」（2026-10-15 人的回饋） |
| 被使用的主張，它的每條限定條件（`cid#k`）必須在整則貼文某處被 `quals` 標記帶出 | 壓縮時限定條件被砍 |
| 投影片的 `fig_refs`（選用）：每張必須是這張 `refs` 的主張所附的圖、檔案存在、sha256 與卡上一致；引用 pending 主張（連同它的圖）照樣擋 | 引用了不是這張該用的圖；圖檔被動過或缺檔（`tests/test_figures.py`） |
| 卡的 `context_type` 是 `evidence_from_single_source` 或 `bound_to_source` 時，脈絡張必須引用 `role: context` 的主張 | 漏交代方法來源 |
| 貼文或系列檔的 `planned_title` 出現 `config/terms.yaml` 左邊的詞（例如「判官」，應寫 Judge） | 用語不一致（導流行引用的文章原標題不檢查） |
| 圖註（`note`）超過單行寬度 `note_max_units`（中文字寬 1、ASCII 0.55） | 圖註不換行，超過會被程式 B 的左右邊界擋，先在這裡擋省一次渲染（2026-11-17） |
| 圖註（`note`）以「；」「：」「、」「，」「與」「和」「在」結尾 | 被截斷成片段（人的回饋，2026-10-27）；寫成完整的一句，或搬到別頁 |
| 張數不超過 `slides_max`；文字張補充 40～110 字；圖表與對照表補充不超過 110 字（`chart_body_max_chars`）；脈絡張補充不超過 140 字（數字在 `config/params.yaml`） | 超長 |
| Threads：正文不超過 500 字；連結只放最後一則；串文與內容投影片一對一；串文描述與圖上文字的二連詞重疊率不超過 40% | 格式違規；描述只是重述圖 |
| Threads `topic_tag`（選用）：1 個字串、1～50 字、不含 `.` `&` `#` 與分隔符號；寫了它，正文就不能有 `#字詞` | 標籤被平台拒絕、丟棄，或被正文的 # 取代 |
| caption：第一句不超過 50 字；hashtag 不超過 5 個；系列貼文含系列標籤；整份 spec 不出現 podcast | 格式違規 |
| 系列地圖的 `current` 必須是該系列的成員 | 設定錯誤 |
| 雙卡貼文：`also_concepts` 必須與系列檔成員的 `also` 一致；引用併入卡的主張要用「卡id:cN」 | 設定錯誤；併入卡的主張被當成不存在 |

## HINT（不退回，交忠實者）

| 檢查 | 為什麼不擋 |
|---|---|
| 區塊裡的數字不在引用主張的原文裡 | 寫法可能不同（「八分之一」與 1/8）；要看意思有沒有走樣 |
| 主標字數超過預檢上限 + 10 | 以渲染後的行數為準（程式 B） |
| 圖註（`note`）以「的」「上」結尾 | 可能是被截斷的片段（以「；：、，與和在」結尾則是 ERROR）；人確認是完整的一句就放行 |
| 示意圖上的文字與同張標題＋補充的二連詞重疊率超過 `diagram_text_overlap_hint`（40%） | 圖只是把文字重講一遍；換成具體例子、關係或對比（`ig-carousel.md` §0） |

## 回歸測試

`uv run python tests/test_check_a.py`：故意做壞的貼文必須被抓到、正確貼文（含獨立貼文）必須通過（測誤殺）。新增或改動檢查時，先加一個壞貼文案例確認抓得到，再改程式。

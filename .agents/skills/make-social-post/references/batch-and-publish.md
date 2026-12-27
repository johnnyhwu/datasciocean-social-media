# 批次、系列、發布包、寫回

## 1. 選觀念與獨立或系列

選觀念：依系列規劃與存量（`state.py status`）。同一個觀念預設每種格式都做；做不出合格版本的格式標 `unsuitable`。新增格式（Reels、Shorts）時，所有觀念的該格式自動視為 `not_tried`。

| 卡的情況 | 處理 |
|---|---|
| `bound_to_source`、`evidence_from_single_source` | 預設組成系列（同一篇文章的觀念） |
| `standalone_classic` | 預設獨立 post |
| 系列只剩一則 | 視為獨立 post |
| 兩張卡互相依賴、分開發都不好懂 | **合成一則**（Claude 決定）（雙卡貼文，spec 與 state 的做法見 `spec-json.md`「雙卡貼文」）。例：`judge-readable-vs-derive` 後半要用到 AUROC，AUROC 在 `confidence-three-metrics` 才定義 |

### 規劃系列時決定：哪些卡要合併？

做系列規劃（決定成員與發文順序）時，**一定要走這一步，不論腳本有沒有信號**：
1. 跑 `uv run python .agents/skills/make-social-post/scripts/series_deps.py <系列 id>`，列出候選（重複的主張、用到對方主題術語…）。**它不是偵測器**：2026-10-08 實測，它挑不出我們後來合併的那一對，真正的理由靠讀者角度判斷。
2. 用讀者的角度逐則看：這則的圖上會出現哪些術語？各在哪一則定義？只要有兩個以上的關鍵術語要靠別則才懂，或兩則的後半段在講同一件事，就是合併候選。
3. 自己決定（合併、調整發文順序、維持分開），理由寫進 `series.md` 的規劃備忘，交成品時說明；合併做法見 `spec-json.md`「雙卡貼文」。
4. **多卡彈性合併規劃（人 2026-12-01 定案）**：**貼文不需跟 wiki 卡 1 對 1**。面對同一主題／同一篇論文產出的 N 張卡（例如 5 張卡），應視資訊密度與敘事張力，**彈性規劃成 1～3 篇高濃度貼文**（每篇整合 1～3 張相關卡）：
   - **目標**：涵蓋整組卡的重要觀念、關鍵數據與實戰取捨，**不浪費已產出的 wiki 卡**，同時避免「把單張偏薄的卡硬拉成 7 張、重複同一句口訣四頁」，或「為了一張卡開一則、寫成沒人想追的建圖教學」。
   - **判斷標準**：逐卡問「一般科技讀者與工程師看完帶走什麼？跟同主題其他卡的關係是什麼？」；核心結論＋受控實測＋機制可合為一篇高濃度主力貼文，獨立的實戰陷阱、安全插曲或進階架構取捨再另拆第 2～3 篇（或依主題密度全部收斂成 1 篇深度獨立貼文）。
   - **狀態與引用**：合併多卡的貼文在 `spec.json` 與 `state/` 照 `spec-json.md`「雙卡貼文」擴充做法（多卡各自標 `卡id:cN`，`state/` 同步標記被涵蓋的卡）；真的沒有讀者價值的卡仍可維持未做，但優先思考「能否併入主軸貼文的一張卡片或冷靜濾鏡模組」，不要輕易丟棄整張卡的洞見。
   - 第 1 則已給出結論時，後面幾則不要回頭教怎麼做那件「效果很小」的事。

## 2. 系列檔 `series/<series-id>/series.md`（同資料夾還有 `philosophy.md`、`templates/`）

```yaml
id: jev-cascade
name: JEV 串接 Judge 系列        # 每張投影片的系列標籤，必須與此完全相同
philosophy: series/jev-cascade/philosophy.md
color: teal-mid                  # 封面海浪色帶，相鄰系列不同色
members:                         # 發文順序
  - concept: jev-cascade-overview
    planned_title: 便宜的 Judge 先判，沒把握才轉給 GPT-6
hashtag: DSO_LLMJudge
members_locked: true             # 第 1 則發布前定案（含合併）
status: planning                 # planning | publishing | done
```

**成員清單（含哪些卡合併）要在第 1 則發布前定案**，並加 `members_locked: true`：IG 系列地圖發布後改不了圖。`ig_publish.py`、`threads_publish.py` 的 dry-run 會在還沒鎖定、也沒有成員發布過時警告。**預設整個系列的 spec 都做完、張數與標題都定案、人 review 接受，才鎖定並發第 1 則**；鎖定後不改成員與 `planned_title`。人明確要求先發第 1 則時可以，鎖定前用一句話講明代價：系列名與後面各則的預定標題從此印在圖上、不能改。

**鎖定後才又合併**：已發布的系列地圖會永遠列著舊的成員數。照常改系列檔，但**不重渲已發布的貼文**（本機的圖要和網路上一致），回補時把連結指向合併後的那一則，並在報告裡告訴人。

`planned_title` 在系列規劃時就定下，系列地圖與 Threads 最後一則都用它。獨立 post 沒有系列檔。系列檔、視覺哲學與模板都在本 repo；**觀念卡在 concept-wiki submodule，不得修改**。

## 3. 發文順序

1. 概覽先發。
2. 其後「被依賴的先發」（例如 confound 先於 efficiency）。
3. 相鄰兩則（含跨系列）的 hook 樣態不同。
4. 同時只進行一個系列，系列內連續每天一則；獨立 post 安插在系列之間或填補空檔。**例外（2026-12-27，人同意）**：對照實驗 E2 期間，每 2 則 Agent 之間插 1 則 RAG，順序照 `growth/experiments.md` 的 E2 登記表；RAG 還沒 `ready` 就不插，Agent 照原順序發。
5. 相鄰系列的封面色不同。

### 發文排程（`state/schedule.yaml`）

每天 1 則，用 `state.py schedule` 維護：`list`、`due [--date D]`、`add <觀念> [--date D]`（沒給日期就接在最後一天隔天；只收 `ready`、有獨立發布包的主卡）、`insert <觀念> --date D`（插到 D，那天起還沒發布的依序順延；遇到空檔就停，已發布的不動；先加 `--dry-run` 看會怎麼改）。做完但還在等人 review 的，`insert` 加 `--pending-review` 先佔位：**不會標成 `ready`**，`list`／`due` 會寫「待人 review，還不能發」，人接受後照 §6 標 `ready`，日期不用再動；到期還沒接受就不發，把它往後挪或先發下一則（問人）。**排程只提醒、不發文**：到期照 `publish-flow.md` 跑 dry-run，人說「發」才 `--confirm`。根目錄的 SessionStart hook 不用 YAML 套件直接解析它，所以格式固定（`cadence`、`timezone`、`queue` 每項 `date`／`concept`／`series` 三行），不要手改成別的寫法。

## 4. 批次層檢查（`batch_check.py`）

每週批次約 7 則，交給人確認之前跑一次，參數順序 = 預計發文順序：相鄰 hook 樣態不同、相鄰系列封面色不同、同系列「還沒發布」的貼文模板 hash 相同（已發布的不比對）、串文裡的「同系列：…」標題與 `planned_title` 一致、存量（`state/` 裡 ready 的觀念數）低於 `min_stock`（7）就提醒、為 0 就暫停發文。

**系列層讀者測試**（人 2026-11-21）：每則各自通過讀者審查，不代表整個系列讀起來好。系列全部做完、交成品之前，派**一個全新的讀者 subagent（設定同 `reader-prompt.md`）照發文順序讀完所有則**（每則看 `contact-sheet.png`＋`post-reader.md` 的 IG 部分），回答：每則封面點擊意願（1～5）、用自己的話講每則重點、讀到第幾張想滑走、每兩則之間接得順不順、哪一則可以不要或合併、會不會追完；存 `out/<系列>/_series-reader-test.json`。有封面 ≤2 分、或「講不出重點」、或明顯跳主題的，先改系列規劃再交成品。（RAGU 首測：六則封面 4/4/2/1/2/3，第 3～5 則像建圖教學，讀者在第 3、4 則流失。）

**存量不夠時，寧可跳過一天，也不降低審查標準。** 「每天一則」是內部目標，不對外公開承諾。

## 5. 交成品、人 review

交給人看：每則貼文的 `README.md`（含縮圖）、`ig/post.md`、`threads/post.md`；報告裡說明：被審查者改過的 hook、被刪掉的投影片、HINT 與未解決的 minor、任何和先前慣例不同的地方（例如導流行寫法）。人 review 說沒問題，就視為接受 hook、系列名與標題（`AGENTS.md` 規則 12）。

## 6. 輸出

發布包（`out/<series-or-standalone>/<concept-id>/`）的結構見 `spec-json.md`「發布包結構」。人只需要看三個檔案：

- `README.md`：入口。縮圖、檢查結果、發布前後待辦（`- [ ]` 清單，由 `build_package.py` 產生，不用另外寫 checklist）
- `ig/post.md`：IG 每一頁的圖與文字、替代文字、整段 caption
- `threads/post.md`：Threads 輪播貼文（正文＋全部投影片）、（有 last 時）一則回覆

`out/README.md` 是全部貼文的總入口（待發布清單與各系列狀態），`out/<series>/README.md` 是系列的發文順序。

確認後：`state.py ready <concept> <format> <pack-dir> --hook-accepted`（每個格式各一次），接著依 `publish-flow.md` 發布（標 ready 的回報裡順便問人要不要整串授權，見該檔 §1）。

## 7. 發布後：寫回狀態

**用 API 發布（`ig_publish.py`、`threads_publish.py` 的 `--confirm`）時，成功後會自動寫回**，不需要手動 `state.py record`（流程見 `publish-flow.md`）。只有人手動發布時，才在人回報網址與時間後執行：

```
uv run python .agents/skills/make-social-post/scripts/state.py record <concept> <format> \
    --url <網址> --published-at <ISO 時間> --series-id <系列 id> --hook-type <hook 樣態> --mentions <觀念 id,…>
```

寫入 `state/<concept>.yaml` 的 `posts[]`（必須記錄：觀念 id、系列 id、格式、網址、發布時間、hook 樣態、提及的觀念；成效分析另做獨立系統，這些識別碼事後很難補），格式狀態改 `published`，並重算 `state/backfill.md`（已發布、但缺少「之後才發布的同系列或提及觀念」連結的貼文）。

**回補只做 Threads**：照 `publish-flow.md` 步驟 9。它在原串文最後一則下面接一則回覆，列出之後才發布的同系列貼文（標題＋Threads 連結；缺幾則就合成一則回覆），成功後自動寫 `state/<觀念>.yaml` 的 `backfilled`、清單就會消失。

## 8. 未驗證事項（結果影響參數，不影響產出內容；人不做手動驗證，所以只在有機會順便看到時記錄）

系列 hashtag 頁面能否完整顯示、手機上 caption 中文大約在哪裡摺疊、blog 搜尋功能是否可用、手機實機顯示。數字參數（補充 40～110 字、`slides_max` 20 張、重疊率 40%、caption 第一句 50 字）皆為判斷值，非實測。

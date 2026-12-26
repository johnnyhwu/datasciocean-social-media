---
name: design-series-visuals
description: 設計 IG 輪播與 Threads 附圖的視覺：新系列的視覺哲學、版型模板、品牌常數、選圖規則。使用者要「開新系列」「設計模板」「改版型」「新增圖表類型」「調整配色或字級」「產生版型樣張」時使用。日常把觀念做成貼文用 make-social-post，不用這個。
---

# design-series-visuals：系列視覺哲學與模板

日常做貼文時模板已經存在，直接用 `make-social-post`。只有下列情況才用這個 skill：

- 開一個**新系列**（需要新的視覺哲學、系列色、模板或 `render_slides.py`）
- 新增或改**版型／圖表類型**（現有版型與 `diagram` 圖型清單見 `references/brand-and-layouts.md`）。**選圖與評圖的想法在 `chart-thinking` skill**，新圖型先讀它再做
- 調整品牌常數、字級、對比度規則

## 設計之前必讀

1. **`references/dark-editorial-bento.md`（2026-11-30 起新系列與獨立貼文首選）**：Dark Editorial × Bento 視覺系統（深炭黑網格底＋Bento 卡片＋語意霓虹色碼＋7 大高完讀頁面原型＋零孤字視覺自檢）。標竿成品：`out/bash-agent/bash-vs-typed-tools-results/`。
2. `references/principles.md`：IG 圖片設計原則（先哲學後畫面、暗藏主題參照、文字是視覺元素、工藝感、不重疊不出框、最後一步只減不加、高對比停滑力與 3 秒掃描）。
3. `references/brand-and-layouts.md`：畫布與邊界、既有米色系列品牌常數與字型字級、對比度、版型與選圖對照。
4. `references/series-philosophy-and-templates.md`：兩層視覺哲學、模板怎麼來、做新系列的步驟。
5. 想看既有米色系列範例：`series/sag/`（探照燈 `spotlight`）、`series/skillopt/`（等深線 `contour`）、`series/claude-code/`（視窗 `window`）。jev-cascade 已過時。
6. 需要原始設計哲學時再讀 `references/canvas-design-original.md`（上游 skill 原文；授權見 `references/canvas-design-LICENSE.txt`）。

## 鐵則

- **圖片由程式產生**（HTML 模板加 Playwright 截圖）；LLM 只產出內容規格 JSON。數據圖與文字圖**不用 AI 生圖**（文字常出錯、數字可能畫錯）。
- 同一系列用同一份視覺哲學與同一套模板；改模板會改 template hash，同系列還沒發布的貼文都要重渲（已發布的不重渲），所以不要為單一貼文改模板。
- 精確優先於藝術：長度、刻度、間距由程式依數值計算，不由 LLM 決定。
- **新系列與新圖型都不先出草圖、樣張給人**（`AGENTS.md` 規則 12，2026-11-10 起；UniversalRAG、Prompt Repetition、CER 都這樣做）：Claude 自己定風格，直接在貼文裡做，附程式 B 檢查與回歸測試（`tests/test_<style>_style.py`、`tests/test_diagrams.py`），交成品時明講新風格與新圖型，人 review 成品一併審。檢查全過不代表好看：自己把新封面和相鄰兩個系列的封面並排看（`references/series-philosophy-and-templates.md` 5b 的判準），圖要大膽、有故事（`references/principles.md` 十）。人要求看草圖時才照 5b 出 3 個方向。
- 字型內嵌（Noto Sans CJK TC，`assets/fonts/`），不依賴系統字型；字重只用 400 與 700。字級：米色系統只用 {28, 34, 38, 40, 56, 72, 76}，Dark Editorial × Bento 照它自己的階梯（`references/dark-editorial-bento.md` §3）。
- 米色系統：金色只給一個元素，且**禁止用於米色底上的文字**（對比度 1.7）。

## 做完要驗證什麼

- 程式 B 全過（檢查項目見 `make-social-post/references/program-b.md`；Bento 見 `references/dark-editorial-bento.md` §5）。新增檢查要用「故意做壞的版本」確認抓得到。
- 重渲既有的**未發布**發布包，PNG 的 md5 應與先前相同（除非你有意改版面）。**已發布的貼文不要 `--force` 重渲到 repo**（會改本機的圖，和網路上對不上）；要驗證確定性，複製到暫存目錄再渲。
- 用 `make-social-post/scripts/contact_sheet.py` 拼縮圖給人看。

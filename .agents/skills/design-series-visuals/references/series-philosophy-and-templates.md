# 新系列：視覺哲學與模板

## 兩層視覺哲學

| 層 | 內容 | 由誰寫 |
|---|---|---|
| 品牌哲學（固定） | 海、鉛錘、四個品牌色（`brand-and-layouts.md` §2） | 不隨系列變動 |
| 系列哲學（每系列一份） | 在品牌語言之內，**暗藏該系列主題的參照**。例：Jev 系列的主題是「數字要知道分母才有意義」，對應「測深」 | 系列規劃時由 Claude 產生，人 review 成品時一併看，之後固定 |

- 系列哲學存成 `series/<series-id>/philosophy.md`。範例：`series/sag/philosophy.md`（「探照燈」）。系列檔 `series/<id>/series.md` 的 `philosophy` 欄指向它。
- 哲學的格式：運動名稱（1～2 個詞）加 4～6 段，依序談空間與形式、色彩與材質、尺度與節奏、構圖與層次、工藝。每個面向只講一次。**哲學只談形式，不談主題本身。**
- **同一系列的所有貼文、所有投影片，共用同一份哲學與同一套模板。** 每張可以不同，但是同一種語言（像一本書的頁面）。
- 做完後的最後一步只減不加：問「怎麼讓現有的更像一件作品」，不問「還能加什麼」。

## 模板

**模板由哲學導出一次，存進 repo**（`series/<series-id>/templates/`：`style.css` 加每種版型一個 `.html`），之後每則貼文只填內容 JSON，不重新設計。風格調整只改哲學檔與模板，不用重新生成內容。

範本（以最早的 `series/jev-cascade/templates/` 為例，各系列的版型檔名相同）有：`cover.html`、`context.html`、`text.html`、`table.html`、`chart_bars.html`（成對橫條圖共用同一個模板，幾何在 `render.py`）、`chart_sounding.html`（只有 jev-cascade 有）、`takeaway.html`、`series_map.html`、`style.css`。模板用 `{{PLACEHOLDER}}` 接 `render.py` 填入的內容；`render.py` 的 `build()` 負責各版型的幾何（海浪、測深圖的水面與刻度、表格列高）。

**模板版本 hash**：`render.py` 對 `series/<series-id>/templates/` 全部檔案算 hash，寫進 `checks-b.json`；同一系列所有貼文必須是同一個 hash。**改模板就會改 hash**；已發布的貼文不重渲（網路上的圖已定，`batch_check.py` 也不比對已發布貼文的 hash），所以影響的只有還沒發布的貼文。模板定案後仍不要為單一貼文隨意改它；非改不可（例如 2026-10-10 加成對橫條圖的 `.num2`），要重跑回歸測試，並在報告裡告訴人。

## 獨立貼文的視覺（沒有系列；2026-10-18 起）

`standalone_classic` 的卡獨立發文，**每一則各有自己的視覺，不共用**（人決定：Decision Transformer 選「地平線」，Bradley-Terry 要獨立重做）。檔案放 `standalone/<觀念 id>/`：`standalone.md`（front matter：`style`、`color`）、`philosophy.md`，加上模板或渲染腳本。做法與系列相同（下面的步驟；預設不出草圖）。

**Dark Editorial × Bento（預設）**：不做 `templates/`、`sketches/`，改寫 `standalone/<觀念 id>/render_slides.py`；範例 `standalone/discard-history-relevance-at-the-time/`。

**米色模板系統**和系列的差別：
- 只比 IG 首頁 3×3 格裡和**相鄰既有系列**分得開不開；不用再顧「同系列的其他則」。
- `render.py` 的 `load_visual()` 在 `series` 為 null 時讀 `standalone/<觀念>/`；`SERIES_COLORS` 要加這個風格的色；模板沒有系列標籤與色帶，`series_map` 變成「延伸閱讀」（`items`）。
- 風格的回歸測試：`tests/test_standalone_style.py`（地平線 `horizon`：九個版型、封面副標固定在地平線下、故意做壞三種）；檢查項目的獨立貼文案例在 `tests/test_check_a.py`。
- 第二個例子：`standalone/bradley-terry-pairwise-preference/`（「蹺蹺板」`seesaw`：米色底、封面下半一座蹺蹺板，一端疊 8 塊、一端疊 2 塊，梁向重的一邊傾斜、金色只給輕的一端；內頁頂端右側一個小蹺蹺板，傾斜角隨頁數轉向；帶走張深海底。2026-10-22 人從三個草圖（蹺蹺板／對戰網／八比二）選 S1；回歸測試 `tests/test_seesaw_style.py`，含三種新示意圖 `seesaw`、`hidden`、`cycle`）。
- 第一個例子：`standalone/decision-transformer-reward-conditioning/`（「地平線」：先把目標放在地平線上，再一步一步走向它；封面上深下淺、半個金太陽在地平線上；內頁頂端一條帶進度點的深海細帶）。

## 做一個新系列的步驟

**Dark Editorial × Bento（預設）**：讀 `dark-editorial-bento.md`；寫 `series/<id>/philosophy.md` 與 `series.md`（`style`、`color`、成員…）；不做 `templates/`，改寫 `series/<id>/render_slides.py`（只寫每張怎麼排的 builder，import `make-social-post/scripts/bento.py`；從最近的系列例如 `series/active-saddler/render_slides.py` 起手）；新風格有新圖型就補 `tests/test_<style>_style.py`。和相鄰系列的封面並排看，骨架與強調色要分得開。

**米色模板系統**（人要求沿用時）照下面做：

1. 讀 `principles.md`（IG 設計原則）與 `brand-and-layouts.md`；想看範例讀 `series/sag/`；需要原始設計哲學時讀 `canvas-design-original.md`（Anthropic canvas-design skill，授權見 `canvas-design-LICENSE.txt`）。
2. 寫系列哲學：從系列主題推出一個暗藏的參照，只談形式。存 `series/<id>/philosophy.md`。
3. 選系列色（四層海浪深淺，相鄰系列不同色）。**新色要加進 `render.py` 的 `SERIES_COLORS`（現有清單看該檔）。**新的風格（像 `contour`、`cards`）要在 `render.py` 的 `build()` 加對應分支（封面、`text`、`takeaway`、`series_map` 的 SVG 背景；`cards` 的元件是 `slide_card()`、`source_doc()`、`stagger()`、`rail()`），並補回歸測試（`tests/test_cards_style.py` 是範例）。**新系列的外觀判準**：顏色留在米色、深海漸層、金色（平塗的藍綠底人說「顏色怪怪的」）；**構圖要和相鄰系列分得開**，比的是整張封面的骨架，不只配色，否則 IG 主頁縮圖會像同一家。窄欄的代價是 `keep-all` 下標題要每約 9 個字、補充每約 13～15 個字就有標點。
4. 從哲學導出所有版型的模板，放 `series/<id>/templates/`。可以複製既有系列的 `templates/`（例如 `series/sag/templates/`）後改外觀，但幾何與檢查改動要同步改 `render.py` 與程式 B，並確認：不重疊、對比度、換行不拆詞。
5. 建 `series/<id>/series.md`（成員、`planned_title`、hashtag、色）。
5b. **草圖流程**（只在人要求看草圖時做；預設跳過，見步驟 6）：
   - **一次出 3 個方向**，不要一個一個試。方向要在**構圖骨架**上不同（文字欄的位置、色塊怎麼切、主視覺放哪），不只換色。
   - 每個方向都做成**IG 首頁 3×3 格模擬**：把這個系列的封面和**相鄰兩個系列**的封面並排（至少 9 格，三個系列各 3 格），人看的是「縮圖會不會混淆」，這一點單張草圖看不出來。
   - 草圖存到 `series/<id>/sketches/`（repo 內），並把**路徑**告訴人。
   - 人選中的方向，把它的**動感元素逐項列出來**（錯開、跨界、歪放…），做成模板時逐項照做，不要「整理」成規矩版本（第一次做成整齊的直欄，人說「好醜」）。
   - **方向定案後才寫 `tests/test_<style>_style.py`**：測試是為被選中的外觀寫的，不要為還在試的方向寫。
6. 預設不出樣張（`AGENTS.md` 規則 12）：直接用 `make-social-post` 做貼文，`tests/test_<style>_style.py` 用一副涵蓋所有版型的假想 spec 驗過程式 B；人 review 成品時一併看外觀。

## 設計上的經驗

- 渲染引擎中途改過幾次：文字框重疊判定要含線寬、裝飾圖形不算圖表元素（class `deco`）、keep-all 對中文的斷行會讓長串超出版心、對照表列高要模擬斷行估算。這些都已寫進 `render.py` 與程式 B。

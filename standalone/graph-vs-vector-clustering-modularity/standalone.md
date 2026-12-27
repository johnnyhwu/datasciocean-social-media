---
style: dark-constellation-bento   # 自訂 Bento 渲染（共用核心 scripts/bento.py）
color: obsidian-constellation     # 前後是 harness-tax（obsidian-lime）與 harness-design
renderer: standalone/graph-vs-vector-clustering-modularity/render_slides.py   # uv run python <renderer> out/standalone/<觀念>/_build/spec.json
---

# 同一張圖，照語意分還是照關係分（圖分群 vs 向量分群，獨立貼文）

E2 實驗（`growth/experiments.md`）的 RAG 第 3 則，插在 2027-01-06，前一則是 harness-tax 第 4 則、後一則是 harness-design 第 1 則，所以不組系列。

主卡 `graph-vs-vector-clustering-modularity`，以 `cite_concepts` 借用 `ragu-results-peeling-confounds`（加圖的淨貢獻、評分的限制）與 `ragu-pipeline-two-stage-extraction-consolidation`（只借「Ritchie 創造了 C 語言」）。

- 一個例子貫穿全則：Dennis Ritchie 和他爸爸。`ragu` 系列已講過「加圖只多 1.2～4.3%」，這裡只放在冷靜濾鏡與帶走張，不再當主角。
- modularity 只用一群算一次（0.500 − 0.316 = 0.184），公式與 Louvain／Leiden 的步驟不放，留給文章。兩群的 0.184 相加會和 0.367 差在四捨五入，所以圖上只寫總分。
- 沒有系列名、系列地圖與延伸閱讀；Threads 有最後一則回覆（但書＋文章連結）。
- E2 規定 RAG 不加 `topic_tag`、不發第二波連結卡。
- 用語：實體＝點、邊＝線、社群＝群；「看語意像不像」對「看關係連得多不多」。

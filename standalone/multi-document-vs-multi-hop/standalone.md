---
style: dark-thread-net-bento   # 自訂 Bento 渲染（共用核心 scripts/bento.py）
color: obsidian-thread         # 前後兩則都是 harness-design
renderer: standalone/multi-document-vs-multi-hop/render_slides.py   # uv run python <renderer> out/standalone/<觀念>/_build/spec.json
---

# 答案散在好幾份文件，Agent 不一定要一步步查（Multi-Document vs Multi-Hop，獨立貼文）

E2 實驗（`growth/experiments.md`）的 RAG 第 4 則，插在 2027-01-09，前後各是 harness-design 的一則，所以不組系列。

主卡 `multi-document-vs-multi-hop`，以 `cite_concepts` 借用兩張卡：
- `corpusmap-entity-map-method`：Atlas 那條路的細節、一個實體一頁的做法。
- `multihop-vector-vs-graphrag-pain-points`：鏈式題第一步走偏的後果。

- RAG 第 2 則（CorpusMap）已用同一個 Atlas 例子講「地圖怎麼走」，這則改講「線索寫在上一份裡」，CorpusMap 只在第 8 張出現一次。
- 第 7 張的兩套系統和答對題數是假設的例子，圖註有寫；Atlas 的問句也是假設的問法。
- 沒有系列名、系列地圖與延伸閱讀；Threads 有最後一則回覆（但書＋文章連結）。
- E2 規定 RAG 不加 `topic_tag`、不發第二波連結卡。
- 用語：鏈式＝一份接一份找，並列＝一次撈齊；英文寫 Multi-Hop、Multi-Document；召回寫成「有沒有漏」。

---
style: dark-branch-bento   # 自訂 Bento 渲染（共用核心 scripts/bento.py）
color: obsidian-emerald    # 前後兩則：clm 是 obsidian-cyan、harness-tax 是 obsidian-lime
renderer: standalone/decisionrag-tree-navigation-decision-model/render_slides.py   # uv run python <renderer> out/standalone/<觀念>/_build/spec.json
---

# RAG 答錯，換更強的 LLM 就好？（DecisionRAG，獨立貼文）

E2 實驗（`growth/experiments.md`）的 RAG 第 1 則，預定 2026-12-31，前後各接一個 Agent 系列，所以不組系列。

主卡 `decisionrag-tree-navigation-decision-model`，以 `cite_concepts` 借用 `tree-routing-bounded-by-node-descriptions`
（節點描述決定上限、純導航的漏失數字）與 `decisionrag-results-gain-source`（對 GPT-5 重排的分組差距、各組看什麼指標、MTRAG 的標註問題、哪兩組沒有額外貢獻）。獨立貼文不能用 `also_concepts`，所以兩張卡的狀態仍是 `not_tried`；
前者的重點這則已經講掉大半，之後不要再單獨做一則。

- 沒有系列名、系列地圖與延伸閱讀；Threads 有最後一則回覆（但書＋文章連結）。
- E2 規定 RAG 不加 `topic_tag`、不發第二波連結卡。
- 不用的卡：`decisionrag-speedup-deployment-fairness`（結論主張 c5 還沒確認）。`decisionrag-results-gain-source` 只借數字與但書，不把「論文數字怎麼讀」當主題（過去這類題表現普通）。

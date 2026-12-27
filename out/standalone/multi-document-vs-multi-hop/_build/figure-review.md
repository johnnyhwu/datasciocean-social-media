# 重製圖審查材料：multi-document-vs-multi-hop

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 2 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-4/out/standalone/multi-document-vs-multi-hop/ig/02.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：context
  - 小標籤：一條線
  - 主標：讀完這一份，
才知道下一份找誰
  - 補充：例子出自 CorpusMap 論文，它想幫 Agent 在大型文件庫裡找答案。這一題要靠兩份文件接起來：
  - 表列：問題｜Atlas 專案卡在哪？
  - 表列：線索一｜線索：Atlas
  - 表列：文件一｜Q3 Status Report｜Atlas owner: J. Chen｜讀到負責人是 J. Chen
  - 表列：線索二｜線索：J. Chen
  - 表列：文件二｜Nov 6 Standup｜blocked on J. Chen's infra review｜答案到手：卡在 J. Chen 的基礎設施審查
  - 表列：所以呢｜會議記錄裡沒寫 Atlas。不先讀進度報告，就不會知道要找 J. Chen。
  - 圖註：圖依論文的例子簡化，問句是假設的問法

### 原圖 corpusmap/figure2.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-4/concept-wiki/wiki/figures/corpusmap/figure2.png
- blog 圖說原文（不是主張）：圖 1 — CorpusMap 概觀：離線建立實體—文件地圖，查詢時沿連線走。（來源：原始論文 Figure 2。）
- 附這張圖的主張：corpusmap-entity-map-method:c6

### 這張引用的主張（圖要以它們為準）
- **c2**（設計參數）：這組區分出自 blog 對 CorpusMap 論文的拆解。CorpusMap 是幫 agent 在大型文件庫裡找答案的導航層，論文鎖定的任務是 multi-document 問答：答案要合併至少兩份文件的證據
- **c4**（部落格舉例）：鏈式的例子：問題提到 Atlas，agent 從 Project Atlas 的頁面進到 Status Report 才讀到負責人是 J. Chen，再跳到 J. Chen 連到的 Nov 6 Standup 找到答案；並列的例子：「列出所有關於 RRB-17 的討論串」，要的是把一組文件撈齊
- **corpusmap-entity-map-method:c6**（部落格舉例）：用論文概觀圖的例子走一遍：Q3 Status Report 同時連到 Project Atlas 與 J. Chen，它就是橋，路徑是 Atlas → Status Report → J. Chen → Nov 6 Standup；Nov 6 Standup 的內文沒有出現 "Atlas"，所以 grep Atlas 永遠找不到它，靠這座橋才接得上

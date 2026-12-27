# 重製圖審查材料：graph-vs-vector-clustering-modularity

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 2 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-3/out/standalone/graph-vs-vector-clustering-modularity/ig/02.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：context
  - 小標籤：關係圖
  - 主標：他的作品、過世日期、年齡，
語意上八竿子打不著
  - 補充：但它們連到的是同一個人。GraphRAG 就是先請 LLM 把文件裡的人、組織、產品和關係抽出來，連成這樣一張圖。
  - 表列：點一｜Dennis Ritchie
  - 表列：點二｜C 語言
  - 表列：點三｜Unix
  - 表列：點四｜Oct 12, 2011｜過世日期
  - 表列：點五｜70｜過世時的年齡
  - 表列：點六｜Alistair E. Ritchie｜爸爸
  - 表列：點七｜Bell Laboratories
  - 表列：點八｜Murray Hill
  - 表列：點九｜New Jersey
  - 表列：所以呢｜問「Dennis Ritchie 是誰」，你會希望一次撈到他的作品、過世日期和年齡。那誰跟誰該放在同一群？
  - 圖註：改繪自 GraphRAG 系統 RAGU 的論文，綠色是作品、日期與年齡

### 原圖 ragu/figure4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-3/concept-wiki/wiki/figures/ragu/figure4.png
- blog 圖說原文（不是主張）：圖三 — 從 Ritchie 段落建出的知識圖，Leiden 把它切成兩個社群：Ritchie 的專業成就，以及貝爾實驗室的地理叢集。（來源：原始論文 Figure 4）
- 附這張圖的主張：c6

### 這張引用的主張（圖要以它們為準）
- **c2**（設計參數）：這個觀念出自 blog 對 RAGU（ITMO University 團隊的 GraphRAG 引擎）的解析；GraphRAG 先請 LLM 把文件裡的實體跟關係抽出來建成知識圖，RAGU 在建圖後的社群偵測步驟用的是 Hierarchical Leiden，這部分跟 Microsoft GraphRAG 相同
- **c6**（部落格考證）：blog 拿論文自己的 demo 實算：一段關於 Dennis Ritchie 的文字建出的圖，Dennis Ritchie 連向 C 語言、Unix、過世日期 Oct 12, 2011 與 70（過世時的年齡），並經由唯一的橋連到父親 Alistair E. Ritchie，再串成 Alistair → Bell Laboratories → Murray Hill → New Jersey 的鏈；總邊數 m = 8，度數是 Dennis 5、Alistair 2、Bell Labs 2、Murray Hill 2、其餘各 1
- **c12**（部落格判斷）：blog 認為對 RAG 來說要的是圖分群給的「主題」：使用者問「Dennis Ritchie 是誰」，你希望一次撈到他的作品、死亡日期、年齡，這些東西語意上八竿子打不著，但共同構成一個可以被摘要的主題

## 第 4 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-3/out/standalone/graph-vs-vector-clustering-modularity/ig/04.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：看關係
  - 主標：圖分群看誰跟誰連得多，
收在一起的是一個主題
  - 補充：RAGU 用的是 Leiden 這類圖分群演算法。同一張圖會切成兩群：綠色跟 Dennis Ritchie 有關，紫色跟貝爾實驗室有關。
  - 表列：點一｜Dennis Ritchie
  - 表列：點二｜C 語言
  - 表列：點三｜Unix
  - 表列：點四｜Oct 12, 2011｜過世日期
  - 表列：點五｜70｜過世時的年齡
  - 表列：點六｜Alistair E. Ritchie｜爸爸
  - 表列：點七｜Bell Laboratories
  - 表列：點八｜Murray Hill
  - 表列：點九｜New Jersey
  - 表列：橋｜父子這條線被切斷
  - 表列：所以呢｜同一群裡的東西，語意可以差很多。圖分群的目的，本來就是把相關的事湊成一個主題。
  - 圖註：點和線改繪自 RAGU 論文，分群的顏色是另外加上的

### 原圖 ragu/figure4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-3/concept-wiki/wiki/figures/ragu/figure4.png
- blog 圖說原文（不是主張）：圖三 — 從 Ritchie 段落建出的知識圖，Leiden 把它切成兩個社群：Ritchie 的專業成就，以及貝爾實驗室的地理叢集。（來源：原始論文 Figure 4）
- 附這張圖的主張：c6, c11

### 這張引用的主張（圖要以它們為準）
- **c1**（部落格判斷）：社群偵測就是分群，只是輸入是圖而不是向量，差別在用什麼定義「像」：向量分群（k-means / DBSCAN）的「像」是向量距離近（語意相似），會分到一起的是同類的東西；圖分群（Leiden）的「像」是連得多（結構相關），會分到一起的是有關係的東西；向量分群給你「分類」，圖分群給你「主題」
- **c2**（設計參數）：這個觀念出自 blog 對 RAGU（ITMO University 團隊的 GraphRAG 引擎）的解析；GraphRAG 先請 LLM 把文件裡的實體跟關係抽出來建成知識圖，RAGU 在建圖後的社群偵測步驟用的是 Hierarchical Leiden，這部分跟 Microsoft GraphRAG 相同
- **c6**（部落格考證）：blog 拿論文自己的 demo 實算：一段關於 Dennis Ritchie 的文字建出的圖，Dennis Ritchie 連向 C 語言、Unix、過世日期 Oct 12, 2011 與 70（過世時的年齡），並經由唯一的橋連到父親 Alistair E. Ritchie，再串成 Alistair → Bell Laboratories → Murray Hill → New Jersey 的鏈；總邊數 m = 8，度數是 Dennis 5、Alistair 2、Bell Labs 2、Murray Hill 2、其餘各 1
- **c8**（數學推導）：0.367 大於 0，所以切成兩群比不切好；Alistair 跟 Dennis 之間那條橋被犧牲成跨社群的邊，換來兩邊各自的內聚度，這就是演算法在做的權衡
- **c11**（部落格舉例）：同一張 Ritchie 圖用兩種分法：向量分群按語意會得到 {Dennis Ritchie, Alistair E. Ritchie}（都是人）、{C 語言, Unix}（都是軟體）、{Murray Hill, New Jersey}（都是地名）、{Oct 12 2011, 70}（都是數值）；圖分群按結構會得到 {Dennis, C 語言, Unix, Oct12, 70}（都跟 Ritchie 這個主題有關）與 {Alistair, Bell Labs, Murray Hill, NJ}（都跟貝爾實驗室這個地點有關）
- **c12**（部落格判斷）：blog 認為對 RAG 來說要的是圖分群給的「主題」：使用者問「Dennis Ritchie 是誰」，你希望一次撈到他的作品、死亡日期、年齡，這些東西語意上八竿子打不著，但共同構成一個可以被摘要的主題
- **c13**（部落格判斷）：所以「一個社群內部語意差很多」不是缺陷，是設計目的；blog 認為 GraphRAG 的整個價值主張就建立在這裡：知識圖的邊帶著語意向量看不見的關聯資訊，社群偵測是把它變現的方式
  - 限定條件 c13#1：同一篇 blog 在 RAGU 自己的對照裡量到，整套 GraphRAG（含 Leiden 分群、社群摘要）相對於純向量檢索的淨貢獻只有 1.2 到 4.3 pp

# 重製圖審查材料：corpusmap-entity-map-method

原圖是 blog 從論文截來的參考圖；圖說（caption）是 blog 的圖說原文，**不是主張**。重製圖要和「原圖」與「主張文字」對得上（見 figure-prompt.md）。

## 第 2 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/out/standalone/corpusmap-entity-map-method/ig/02.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：context
  - 小標籤：地圖怎麼走
  - 主標：專案名斷掉的地方，
用同一個人接起來
  - 補充：KAIST 與 Microsoft 的論文 CorpusMap：替反覆出現的人、專案、事件各寫一個專屬頁面，叫 Entity Page，再連到提到它的文件。
  - 表列：步驟一｜專案｜Atlas 的 Entity Page｜列出提到 Atlas 的文件
  - 表列：步驟二｜文件｜Q3 Status Report｜同時提到 Atlas 和 J. Chen，它就是橋
  - 表列：步驟三｜人｜J. Chen 的 Entity Page｜列出提到 J. Chen 的文件
  - 表列：步驟四｜文件｜Nov 6 Standup｜會議記錄，沒寫 Atlas，但在 J. Chen 那頁找得到
  - 表列：所以呢｜Agent 沒有新工具，用的是 ls、grep、cat 這類指令。預設還會先附一份建議先看的文件清單，但論文正文沒寫附幾份。
  - 圖註：簡化重畫：只留論文例子裡的一條路，其他文件和連線省略

### 原圖 corpusmap/figure2.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/concept-wiki/wiki/figures/corpusmap/figure2.png
- blog 圖說原文（不是主張）：圖 1 — CorpusMap 概觀：離線建立實體—文件地圖，查詢時沿連線走。（來源：原始論文 Figure 2。）
- 附這張圖的主張：c1, c6

### 這張引用的主張（圖要以它們為準）
- **c1**（設計參數）：CorpusMap 離線把文件之間「誰跟誰有關」先算好：把反覆出現的人、專案、事件解析成實體，每個實體寫成一頁 Entity Page，再連到所有提到它的文件；查詢時 agent 沿著這些連結跳，不必每題重新發現同樣的關係
- **c2**（原作者解讀）：CorpusMap（論文 Follow the Entities，KAIST 與 Microsoft）鎖定 multi-document 問答：答案要合併至少兩份文件的證據。論文列出兩個挑戰：關鍵文件與問題之間常隔著只有這間公司才知道的關係（例如會議記錄只用專案內部代號，光靠問題字面搜不到）；每題獨立處理，agent 要重複花 token 重新發現同樣的關係
- **c5**（設計參數）：地圖是一張二部圖：一邊是實體，一邊是文件，連線只出現在實體與文件之間；兩份文件若共用一個實體就透過它相連。只保留連到至少兩份文件的實體，因為只出現在一份文件的實體串不起任何路徑；沒連到任何保留實體的文件仍在，靠一般的關鍵字搜尋找得到
- **c6**（部落格舉例）：用論文概觀圖的例子走一遍：Q3 Status Report 同時連到 Project Atlas 與 J. Chen，它就是橋，路徑是 Atlas → Status Report → J. Chen → Nov 6 Standup；Nov 6 Standup 的內文沒有出現 "Atlas"，所以 grep Atlas 永遠找不到它，靠這座橋才接得上
- **c13**（設計參數）：查詢時 agent 沒有任何新工具，用與讀原始文件相同的 shell 指令（ls、find、grep、cat 等）讀 Entity Page；兩種跳法交替：從頁面讀列出的檔案路徑打開文件，從文件搜尋「哪些頁面列了這份文件」或用文件裡的詞去搜頁面
- **c14**（設計參數）：預設設定下，系統在 agent 開始前先附一份候選文件清單：先用 BM25（只衡量字面相關的關鍵字排名公式）對所有 Entity Page 打分取前幾頁，把這幾頁連到的文件集中起來，再用 BM25 重排文件取前幾份；清單只有標題、路徑、文件 ID，沒有內文，agent 可以不照，仍能自己 grep 整個語料。實體頁在這裡把關鍵字比對的範圍從「單份文件有沒有這個字」放大成「這個實體連到的所有文件」
  - 限定條件 c14#1：論文正文沒有寫預設給 agent 幾個候選頁面與文件，只在附錄的參數掃描涵蓋 1 到 100 的範圍

## 第 5 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/out/standalone/corpusmap-entity-map-method/ig/05.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：實測結果
  - 主標：四個模型分數都變高，
輸入 token 比直接搜少 34% 到 57%
  - 補充：397 題來自三組測試，每題都要湊齊至少兩份文件。綜合品質分是三組分數的平均，沒有地圖、直接搜原始文件時是 53.85 到 67.69 分。
  - 表列：欄一｜綜合品質分，比直接搜多幾分
  - 表列：欄二｜答題的輸入 token，比直接搜少
  - 表列：模型一｜GPT-5.5｜+6.44｜−57%
  - 表列：模型二｜GPT-5.6 Luna｜+11.73｜−35%
  - 表列：模型三｜GPT-5.6 Terra｜+6.76｜−34%
  - 表列：模型四｜GPT-5.6 Sol｜+6.99｜−57%
  - 表列：所以呢｜不是多做一份目錄就有用：論文也試過替每份文件寫一頁重點，四個模型裡只有兩個贏過直接搜。
  - 圖註：論文做了顯著性檢定，重抽的單位是題目，不是獨立重跑整套實驗

### 原圖 corpusmap/table1.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/concept-wiki/wiki/figures/corpusmap/table1.png
- blog 圖說原文（不是主張）：表 3 — 主結果：三個基準、四個模型下各方法的各項指標，為三次執行的平均與標準差。（來源：原始論文 Table 1。）
- 附這張圖的主張：corpusmap-results-gain-source:c5

### 這張引用的主張（圖要以它們為準）
- **corpusmap-results-gain-source:c1**（部落格判斷）：CorpusMap 在四個 GPT 模型的整體品質都最高，同時平均 token 較低；但領先幅度是「穩定」而不是「碾壓」，且集中在兩個基準，增益有一部分來自「找得到」而不是「答得好」
  - 限定條件 corpusmap-results-gain-source:c1#1：實驗文件庫只有約 2.8k 到 6.4k 份（最大放大到約 2 萬份），遠小於真實的企業語料
  - 限定條件 corpusmap-results-gain-source:c1#2：HERB 這類瓶頸不在檢索的基準幾乎沒有好處
- **corpusmap-results-gain-source:c2**（設計參數）：實驗在三個基準上做，只取「答案標註至少兩份 gold 文件」（gold 文件指回答該題真正需要的文件）的題目，共 397 題：EnterpriseRAG-Bench 80 題（文件庫 2,819 份）、WixQA 79 題（6,221 篇客服知識庫文章）、HERB 238 題（6,365 份模擬軟體公司的 Slack、會議逐字稿等）；模型是 GPT-5.5 與 GPT-5.6 的 Luna、Terra、Sol，建構導航層與作答用同一個 LLM
- **corpusmap-results-gain-source:c3**（設計參數）：頭條指標 Overall Quality 是三個基準分數的平均，每個基準的分數是該基準所有品質指標的平均；Rel. Tok. 是各基準「該方法的輸入 token ÷ 同模型下 Raw Corpus（不加任何導航層、直接搜原始文件）的 token」的幾何平均
- **corpusmap-results-gain-source:c4**（設計參數）：六種方法的差別只有導航層用什麼單位組織語料，原始文件都保留、agent 都用同一套 shell 指令：Raw Corpus（無）、Document Page（每份文件一頁重點）、Group Page（語料自帶的分組合併成一頁）、LLM Wiki（LLM 自由寫出互相連結的頁面）、Corpus2Skill（分群成主題樹）、CorpusMap（實體）；另有只把 gold 文件直接給模型的 Oracle，論文自己說它是不可比的上限
- **corpusmap-results-gain-source:c5**（實驗結果）：CorpusMap 對 Raw Corpus 的 Overall Quality 增益是 +6.44、+11.73、+6.76、+6.99（GPT-5.5、Luna、Terra、Sol），四個模型都是最高；論文的 paired bootstrap 顯著性檢定給出的 95% 信賴區間全在 0 以上（例如 GPT-5.5 為 [4.30, 8.62]）
  - 限定條件 corpusmap-results-gain-source:c5#1：重抽樣的單位是題目，不是獨立重跑整套實驗
- **corpusmap-results-gain-source:c9**（實驗結果）：其他四種導航層沒有穩定贏過 Raw Corpus：Document Page 四個模型中只贏兩個（GPT-5.5、Luna），LLM Wiki 只贏一個（Luna，+0.54），Group Page 與 Corpus2Skill 四個都輸；論文自己的結論是，加一層導航層不保證有幫助
- **corpusmap-results-gain-source:c11**（實驗結果）：成本上，CorpusMap 的 Rel. Tok. 是 0.43、0.65、0.66、0.43（GPT-5.5、Luna、Terra、Sol），也就是輸入 token 少 34% 到 57%，省最多的是最貴的兩個模型（GPT-5.5 與 Sol）
  - 限定條件 corpusmap-results-gain-source:c11#1：逐格看不是全面更省：CorpusMap 在 Luna 的 HERB 用的 token 比 Raw Corpus 多（254.2k 對 219.4k）

## 第 6 張

- 重製後的圖：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/out/standalone/corpusmap-entity-map-method/ig/06.png
- 重製圖上的文字（貼文最終文字）：
  - 版型：table
  - 小標籤：成本
  - 主標：地圖交給便宜模型畫，
貴的模型照樣能用
  - 補充：地圖是事先離線畫好的，可以重用。論文讓最便宜的 GPT-5.6 Luna 來畫，再交給 GPT-5.5 答題。
  - 表列：圖一標題｜畫地圖的成本上限（美元）
  - 表列：成本一｜GPT-5.5 自己畫｜4,732.14
  - 表列：成本二｜Luna 畫｜74.65
  - 表列：圖二標題｜GPT-5.5 在其中一組測試的分數
  - 表列：分數一｜沒有地圖｜65.60
  - 表列：分數二｜用 Luna 的地圖｜73.59
  - 表列：分數三｜用自己畫的地圖｜76.60
  - 表列：所以呢｜預算有限，可以先讓便宜模型畫：成本上限約是 GPT-5.5 自己畫的 1.6%，分數少 3.01，還是比沒有地圖高 7.99 分。
  - 圖註：這組測試叫 EnterpriseRAG-Bench，論文只在這組試過，也沒附標準差

### 原圖 corpusmap/table4.png
- 檔案：/Users/johnnyhwu/Desktop/datasciocean/repos/datasciocean-social-media/.worktrees/feat-soc-e2-rag-2/concept-wiki/wiki/figures/corpusmap/table4.png
- blog 圖說原文（不是主張）：表 4 — 地圖跨模型重用（僅 EnterpriseRAG-Bench）：列為建圖模型，欄為作答模型，成本為一次性建構成本。（來源：原始論文 Table 4。）
- 附這張圖的主張：corpusmap-build-reuse-incremental:c3, corpusmap-build-reuse-incremental:c4

### 這張引用的主張（圖要以它們為準）
- **corpusmap-build-reuse-incremental:c1**（部落格判斷）：CorpusMap 工程上比較實用的訊息是：地圖全部離線建、可以增量更新、可以用便宜模型建一次給貴模型重用，甚至把抽取、解析、渲染三階段換成現成工具而不用 LLM
  - 限定條件 corpusmap-build-reuse-incremental:c1#1：幾乎所有延伸實驗（含地圖重用、增量更新、語料放大）都只在 EnterpriseRAG-Bench 上做
  - 限定條件 corpusmap-build-reuse-incremental:c1#2：實驗文件庫遠小於真實的企業語料
- **corpusmap-build-reuse-incremental:c3**（實驗結果）：地圖跨模型重用：用最便宜的 Luna 建的地圖，四個答題模型在 EnterpriseRAG-Bench 上都贏過 Raw Corpus（不加導航層、直接搜原始文件），增益 +7.99、+5.14、+9.89、+2.88
- **corpusmap-build-reuse-incremental:c4**（實驗結果）：Luna 建圖的一次性建構成本上限 74.65 美元，約為 GPT-5.5 建圖（上限 4,732.14 美元）的 1.6%；代價是 GPT-5.5 用 Luna 的地圖得 73.59，用自己建的得 76.60，差 3.01
  - 限定條件 corpusmap-build-reuse-incremental:c4#1：數字只在 EnterpriseRAG-Bench 上
- **corpusmap-build-reuse-incremental:c5**（部落格判斷）：地圖重用表沒有標準差，格子間的差距常在 1 分左右，所以「誰建得最好」的排序不要看太重
- **corpusmap-results-gain-source:c7**（部落格考證）：增益集中在兩個基準：GPT-5.5 下 CorpusMap 對 Raw Corpus 在 EnterpriseRAG-Bench +11.00、WixQA +6.28，HERB 是 +2.06

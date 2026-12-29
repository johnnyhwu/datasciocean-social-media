# 行動清單

來源：`reports/2026-11-21-baseline.md`。狀態：`todo`（還沒試）／`trying`（有貼文套用中）／`kept`（有效，變成固定做法，寫進對應的 reference）／`dropped`（無效或做不到，寫原因）／`decide`（要人決定）。

**主要指標**：每次快照的追蹤數變化（IG、Threads）。**次要**：Threads views／shares、IG reach／saved／shares／follows／profile_visits（對齊貼文年齡比）。

**基準**（2026-11-21，發布 2 天以上的貼文）：IG views 中位數約 190、reach 約 70、follows 0；Threads views 中位數約 250、shares 中位數 2。

## 每則挑 1～2 個 action

挑的原則：先試**證據最強、成本最低**的；同一則不要同時改太多，否則分不出是哪個有效；一個 action 至少連續套用 3 則才判讀。

| ID | 假設（為什麼可能有效） | 證據 | 怎麼做 | 怎麼判斷 | 狀態 |
|---|---|---|---|---|---|
| A1 | **主題選「真實系統怎麼分工、怎麼搭」**的卡，Threads 會被工程師轉分享 | 爆紅 5 則都是這類（報告觀察 2、3） | 規劃系列與選卡時優先；系列內先發這類的那則 | 這類貼文 Threads views／shares 中位數 ≥ 基準 2 倍 | trying（RAGU） |
| A2 | **Threads 首句用「X 不靠 A，靠 B」或「怎麼把 A、B、C 塞進同一個 D」這種系統取捨句**，讓工程師一眼看出是架構題 | SAG 7,791（不靠更強的模型，靠分工）、Cerebras 2,571 | Threads 正文第一句改寫（仍在卡的範圍內、要過忠實者） | 同上，連續 3 則 | trying（clm 第 1 則起） |
| A3 | **IG 最後一張（帶走張）加一行追蹤邀請**（例：「每天拆一篇 AI 論文，追蹤 @datasciocean」），把看完的人變成追蹤者 | IG follows 29 則全 0、profile_visits 0～5（觀察 1） | 模板在帶走張底部加固定一行（結構文字，不涉及卡） | IG follows／profile_visits 連續 3 則 > 0，且追蹤數變化比前 3 則多 | dropped（2026-12-29 停用，改做 A14；滿 7 天的 14 則 IG 追蹤全是 0、點進個人檔案 > 0 只有 5 則，`snapshots/2026-12-29.json`。已做好的貼文不改） |
| A4 | **IG 縮短到 7～9 張**，讓更多人看完、願意收藏 | 系列讀者測試三次都說 11～15 張太長；IG 看不到完讀率，只能看 saved | 規劃時以 8 張為目標，多的移到 Threads 或砍掉 | IG saved／shares 中位數高於基準 | trying（RAGU 起；12-21：10 則滿 7 天，收藏中位數 0，和基準相同） |
| A5 | **IG 第 2 張（第二封面）放一個讓人想收藏的「可以帶走的做法」**，而不是論文數字 | 收藏多半 0；收藏是 IG 推給非追蹤者的訊號（推論） | 第 2 張改成具體招式或檢查清單 | IG saved、reach | trying（always-on 起第 2 張才真的放清單；12-28：always-on 3 則收藏 3、0、1，觸及中位數 51 和之前的貼文相同，方向是看不到效果） |
| A6 | **Threads 結尾問一個工程師會想回答的問題**（例：你們的 RAG 也遇過嗎？），多一些回覆 | 回覆多半 1～3 | Threads 正文最後一句 | replies 中位數 > 基準（要先扣掉自己的連結回覆與回補回覆） | trying（bash-agent 起；agent-cost、always-on 都套用） |
| A7 | **讀者審查的讀者設定改成「懂一點技術的工程師」**（至少 Threads），不再把架構細節砍掉 | 觀察 6 | 改 reader 提示詞或分平台 | 間接：A1、A2 的貼文表現 | decide（人 2026-11-22 照 Claude 建議：先不改；同時改讀者標準會和 A1 混在一起分不出效果。RAGU 前 3 則（A1）判讀完再提一次） |
| A8 | 發文時段 | 無資料 | — | — | dropped（人 2026-11-22 照 Claude 建議：維持 `AGENTS.md`「範圍外」，不試） |
| A9 | **零前情提要＋白話痛點**：每則獨立可懂，封面與 Threads 首句直接講「AI／AI 助理」＋生活或工作痛點，非系列讀者也看得下去 | 人 2026-12-13 改版 always-on 時定的原則；成效還沒有證據 | 系列檔 `recap: false`、不放回顧頁，縮寫只留圖卡小字；第 2 張清單另記 A5 | 連續 3 則滿 7 天後，IG reach／saved 與 Threads views／shares 中位數 ≥ 同年齡前幾則的 2 倍。always-on 每則同時套用 A5，兩者分不開，只能一起判 | trying（always-on 第 1 則起；12-28：3 則到齊，觸及與 Threads views 中位數和之前的貼文相同，沒達到 2 倍，方向是看不到效果） |
| A10 | **Threads 每則加 1 個精準的 `topic_tag`**，讓追蹤該主題、還沒追蹤我們的人看到 | 官方 API 支援；成效還沒有證據 | spec 寫 `threads.topic_tag`（`spec-json.md`「threads」） | 對照實驗 E1（`experiments.md`）：12 則交替有／無，有標籤組第 7 天 views 中位數 ≥ 1.5 倍則保留 | trying（E1，2026-12-28 起；只照登記表套用，不要自己加在別則） |
| A11 | **Agent 排程裡每 2 則插 1 則 RAG／企業搜尋題**，把過去爆紅的題材接回來 | 破 1,000 看的 5 則全是 RAG；但最近的 `ragu` 4 則沒有紅（E2 基準） | 照 `experiments.md` 的 E2 登記表 | E2：RAG 第 7 天分享中位數 ≥ Agent 2 倍且 ≥ 2，並且 ≥ 1 則破 1,000 看 | trying（E2，RAG 4 則都已 `ready`；預定 2026-12-31 起） |
| A12 | **輪播後 24～48 小時，Threads 另發純文字＋連結卡**，讀者少點一層就到文章 | 連結只放回覆時，近 28 天 Threads UTM 只有 6～9 次 | spec 寫 `threads.link_post`，用 `threads_publish.py link-post` 發 | E3：28 天 Threads UTM ≥ 25，並且 6 組合計點擊 ≥ 輪播回覆 2 倍 | trying（E3，2026-12-28 起；只照登記表發） |
| A13 | **IG Reels 每週 2～3 支** | Reels 觸及中位數是輪播的 2.9 倍（158.5 對 54.5） | 照 E4 的每週節奏表，由 Root `distribute` 發 | E4：新的 8 支第 7 天觸及中位數 ≥ 200、≥ 同期輪播 2 倍、平均觀看 ≥ 8.5 秒 | trying（E4，2026-12-28 起；影片庫存只有 1 支） |
| A14 | **每則輪播一張「可轉傳頁」**，寫明傳給誰（例：「傳給正在調 Agent 的同事」），取代追蹤 CTA | 追蹤 CTA 轉換是 0；IG 分享也幾乎是 0（滿 7 天的 43 則只有 4 則有分享），成效還沒有證據 | `ig-carousel.md` §3b；程式 A 會提示 | E5：新的 8 則裡，第 7 天有 IG 分享的 ≥ 3 則 | trying（E5，2026-12-29 之後新做的輪播起） |
| A15 | **Threads 貼文跨發成 IG 限時動態**，讓 IG 追蹤者看到 Threads 的內容 | 官方 API 支援；成效還沒有證據 | `threads_publish.py publish --crossreshare-to-ig` | E6：跨發組第 7 天 Threads views 中位數 ≥ 1.5 倍 | todo（E6 規則已登記、還沒開始：要先有權限，而且等 E1～E3 判讀完；只照登記表做） |

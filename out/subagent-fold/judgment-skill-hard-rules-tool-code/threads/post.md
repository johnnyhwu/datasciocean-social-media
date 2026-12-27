# Threads：規則寫在 prompt 是拜託，寫進 tool 才擋得住

- 發文方式：**一則輪播貼文**（正文＋全部 8 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）

## 貼文正文（附下方全部圖片）

```text
Anthropic 的說法：規則寫在 prompt 裡，只是「請」模型遵守；寫在 tool 的程式碼裡，條件不符時直接擋下，並回傳模型看得懂的訊息。

「回傳模型看得懂的訊息」是什麼意思？
假設模型想退款卻還沒驗證身分，refund tool 不只擋下，還回一句「請先呼叫 verify_identity」，模型照著做就能接下去。

但硬性前置條件要盡量少，只保留真正必要的。
其他事情照「要不要判斷」分：需要判斷的交給模型或 skill；便宜、幾乎每次都用到的，例如把口語說法對應到具體訂單，就由程式碼預先載入，不值得讓模型每次都決定一遍。

權限也寫進 tool：每個 tool 自己檢查呼叫者能看什麼、能做什麼，同一個 loop 就能服務不同權限的使用者，不必每個權限等級各做一個 agent。

你們的 agent，有哪條規則現在還只寫在 prompt 裡？
```

## 附圖（依序）

![第 1 頁](../ig/01.png)
![第 2 頁](../ig/02.png)
![第 3 頁](../ig/03.png)
![第 4 頁](../ig/04.png)
![第 5 頁](../ig/05.png)
![第 6 頁](../ig/06.png)
![第 7 頁](../ig/07.png)
![第 8 頁](../ig/08.png)

## 回覆：連結與系列

```text
帶走一句：需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼。

補充：router 搬去模型，Anthropic 只說它被折進主 loop；而且不是全部都要折，Anthropic 列了三種仍該保留 subagent 的情況。

完整拆解：datasciocean.com/ai-concept/subagent-fold
同系列：每拆一個 subagent，就多一次會掉細節的傳話
https://www.threads.com/@datasciocean/post/DhX6GDHj5Q4
同系列：多切一個 agent 之前，先問它是不是組織圖
https://www.threads.com/@datasciocean/post/DhYQDznDxVo
```

## 第二波：原生文字＋連結卡（輪播發布 24～48 小時後另發）

- 連結卡：https://datasciocean.com/ai-concept/subagent-fold/（發布時自動加 UTM）

```text
把公司的 API 一支一支包成 tool 交給 agent，看起來很省事，
其實是把「要串哪幾支、照什麼順序」整包丟給模型判斷。

舉個假設的例子，使用者想知道包裹到哪了：
・get_order、get_shipment、get_carrier_status 各做一個 tool：模型得自己排出呼叫順序。
・改成一個 track_order，內部依序呼叫那三支 API：模型只要看懂對方想追包裹。

Anthropic 建議的是後面這種：依使用者的意圖分組，不要一支 API 對一個 tool。

他們也提到，system prompt 裡的 tool 定義超過 30 到 50 個，挑對工具的準確度通常會下降。不過沒說是哪個模型、哪類任務觀察到的。
不常用的 tool，就用 tool search 延後載入。

這只是 Anthropic 談「把多個 agent 折回單一 loop」的一小段。
另外兩題也很實際：哪三種情況仍該留著 subagent？團隊要貢獻的東西，該做成 MCP tool、skill，還是知識庫？
```

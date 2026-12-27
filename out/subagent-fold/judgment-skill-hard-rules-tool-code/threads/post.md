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

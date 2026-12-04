# Threads：讓 500 筆資料進上下文，之後每一輪都在付錢

- 發文方式：**一則輪播貼文**（正文＋全部 8 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）

## 貼文正文（附下方全部圖片）

```text
agent 每呼叫一次模型，系統都要把整份上下文重新送進去。

模型沒有跨呼叫的記憶。
所以一筆工具結果在第 s 輪進來，之後每一輪都要再讀一次：成本是大小乘以剩餘輪數。

自編試算：找出標題含 bug 的 open issue，500 個裡有 20 個符合。
Tool-only 讓 500 筆完整內容進上下文，之後 9 輪合計約 945,000 token；
Bash 或 PTC 只讓 20 個標題進來，約 48,600，差約 19 倍（數字都是假設）。

論文的旁證：PTC 平均每次執行只包 2.0 個呼叫；TheAgentCompany 上未快取輸入卻比 Tool-only 少了 97.6k，輸出幾乎不變。

但 PTC 整體還是輸給 Bash（TheAgentCompany +21.2、APEX-Agents +7.7 個百分點；PTC 的受限 Python 環境是作者自己實作）。兩者都能批次，差在能碰到什麼：PTC 只能呼叫固定工具目錄，Bash 能碰到 shell 碰得到的一切。

你們的 agent，工具結果是整份丟回上下文，還是先整理過？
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
帶走一句：大量中間資料進了上下文，之後每一輪都要再讀一次；Is Bash All You Need? 的作者認為 PTC 省 token 可能就是因為中間結果留在程式裡。Bash 和 PTC 差在能碰到什麼。

要注意三件事：
1. 每輪重讀的機制屬一般知識，不是論文內容；有快取時單價較低，但 token 數沒有減少。
2. 論文作者對 PTC 省 token 的解釋用的是「可能」，沒有直接驗證。
3. PTC 輸給 Bash 有一部分可能只是目錄覆蓋不夠，論文沒有拆開。

論文：Is Bash All You Need?（Microsoft、CMU）
完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
同系列：拿掉 60 個專用工具，只給 AI 一個 Bash
https://www.threads.com/@datasciocean/post/Dgco7SYgYCS
同系列：在 Bash 上再加工具，看不出分數好處（尚未發布）
```

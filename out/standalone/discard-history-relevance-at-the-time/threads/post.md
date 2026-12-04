# Threads：要不要丟掉歷史，關鍵問題不是模型夠不夠強，而是相關性能不能在資訊出現的當下就被正確判斷；拿掉「回頭核對原始資料」這條路，就等於把賭注全押在當下的判斷上

- 發文方式：**一則輪播貼文**（正文＋全部 9 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）

## 貼文正文（附下方全部圖片）

```text
Context 爆了，不是全部壓成摘要，
而是每一塊各自決定：留著、存到檔案、壓成摘要、直接刪，還是原地改。

全部留著，成本一路累積：
模型每一輪都把整份 context 重讀，
進來的每個 token，之後每一輪都要再付一次。

全部丟掉也有代價。
Google 與 Purdue 的 SKILL.state 乾脆只留一份狀態、歷史全丟：步數加倍，成本只約加倍；
但論文自己承認：早期觀察當下沒被判斷為重要、後來才發現有關，就再也找不回來。

subagent 交接是同一個坑。舉個假設的例子：
摘要寫「可退貨」完全正確，「發票要先作廢」卻沒寫進去。

所以能不能丟，不看模型多強，
看「有沒有用」能不能在資訊出現的當下就判斷對。

五格決策表在第 2 張。
你的 harness 現在預設是哪一格？只會壓成摘要，還是能存檔、原地改？踩過丟錯資料的坑嗎？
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
![第 9 頁](../ig/09.png)

## 回覆：連結與系列

```text
帶走一句：Context 一爆，先問這筆資訊有沒有用、現在判斷得出來嗎；判斷不了的地方，就還需要保留歷史或原文。

冷靜看三點：
・「每輪重付」是一般知識，論文只提供 token 拆解表當旁證；有快取時金額差距會變小。
・SKILL.state 的長任務數字，來自論文自建的合成環境。
・五格表是部落格依 Context Language Models 論文的失敗原因整理的，不是論文原文。

完整拆解：
datasciocean.com/paper-intro/skill-state
datasciocean.com/paper-intro/context-language-models
datasciocean.com/paper-intro/is-bash-all-you-need
datasciocean.com/paper-intro/skillzip
datasciocean.com/ai-concept/subagent-fold
```

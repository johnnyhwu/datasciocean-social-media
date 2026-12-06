# Threads：在 Bash 上再加工具，看不出分數好處

- 發文方式：**一則輪播貼文**（正文＋全部 8 張圖，順序與 IG 相同），再用一則回覆放連結與系列（連結只放那則回覆）
- 圖檔在 `../ig/`（與 IG 輪播共用同一套）

## 貼文正文（附下方全部圖片）

```text
在 Bash 上再加 typed tools，分數會變高嗎？

相對純 Bash 的配對分數差（百分點）：
加 typed tools：TheAgentCompany −0.6 [−3.0, +1.9]、APEX-Agents −0.2 [−2.4, +1.9]
加自造腳本：TheAgentCompany −1.6 [−3.6, +0.3]、APEX-Agents −0.2 [−2.4, +2.0]
四個區間都跨過 0，看不出差異；token 多半變多，例如 264k 變 569k（TheAgentCompany／Opus-4.8，純 Bash 對 Bash+Tool）。

但看不出不等於沒有：以區間寬度，只能排除大於約 2 到 3 個百分點的好處。

評估任何「A 贏 B」，先問三件事：基準線是誰設計的、有沒有被投入同等的力氣、有沒有另一個來源的基準線可以交叉驗證。

你們的 agent 有 exec 嗎？typed tools 還當權限邊界用嗎？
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
Is Bash All You Need? 在 Bash 上加 typed tools 或自造工具都看不出分數好處；但能排除的只是大於約 2 到 3 pp 的好處。

要注意三件事：
1. token 變多有一個例外：TheAgentCompany／Opus-4.8 的 Bash+Synthesis 比純 Bash 便宜。
2. 似乎每個任務乘模型只跑一次（blog 的推論），單次執行的隨機性沒有被單獨量化。
3. 論文沒有報告重複執行同一任務的變異；有做輸出整理的 typed tool 能不能帶來穩定度，論文既沒有支持也沒有反駁。

完整拆解：datasciocean.com/paper-intro/is-bash-all-you-need
同系列：拿掉 60 個專用工具，只給 AI 一個 Bash
https://www.threads.com/@datasciocean/post/Dgco7SYgYCS
同系列：讓 500 筆資料進上下文，之後每一輪都在付錢
https://www.threads.com/@datasciocean/post/DggaHUTH50G
```

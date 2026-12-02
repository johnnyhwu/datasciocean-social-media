---
id: bash-agent
name: "給 Agent 一個 Bash 就夠了？"
philosophy: series/bash-agent/philosophy.md   # Dark Terminal Editorial × Bento
color: obsidian-terminal   # 相鄰系列不同色（Dark Bento 已用：obsidian-emerald、obsidian-emerald-coral）
style: dark-terminal-bento
renderer: series/bash-agent/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/bash-agent/render_slides.py <spec.json>
members:
  - concept: bash-vs-typed-tools-results
    planned_title: 拿掉 60 個專用工具，只給 AI 一個 Bash
    summary: 同模型、同考題，只給 Bash 分數更高、token 更少；方向可信，幅度別照搬
  - concept: intermediate-results-out-of-context
    also: [ptc-batching-vs-reach]
    planned_title: 讓 500 筆資料進上下文，之後每一輪都在付錢
    summary: Bash 與 PTC 省 token，關鍵是讓中間資料留在模型外；兩者差在能碰到什麼
  - concept: bash-add-ons-no-detectable-gain
    also: [baseline-who-built-it]
    planned_title: 在 Bash 上再加工具，看不出分數好處
    summary: 看不出差異不等於沒有差異；有 exec 時 typed tool 不能單獨當權限邊界
hashtag: BashAgent
status: locked
members_locked: true   # 2026-12-02 人要求發第 1 則，視為接受系列名、各則標題與第 1 則 hook
---

# 給 Agent 一個 Bash 就夠了？

來源文章：`is-bash-all-you-need`（5 張卡，全部用上，做成 3 則）。
文章標題：見各卡 `sources.article_title`。
網址：https://datasciocean.com/paper-intro/is-bash-all-you-need/

## 規劃備忘（2026-12-01，Claude 依 AGENTS.md 規則 12 與 batch-and-publish.md §1 第 4 點「多卡彈性合併」決定）

- **5 張卡 → 3 則**，每張卡的重要觀念都進到某一則，沒有丟卡：
  1. `bash-vs-typed-tools-results`（主力結果）：沿用 2026-11-30 的標竿貼文內容與弧線，但改成系列模板重渲（圖上每段字進 spec、file:// 字型、內建程式 B）。舊版圖上的字是寫死在腳本裡、沒進 spec，審查者從沒看過；這次整則重審。
  2. `intermediate-results-out-of-context` ＋ `ptc-batching-vs-reach`：都在回答「Bash 為什麼省」與「另一個也能批次的 PTC 差在哪」。前者給機制（每輪重讀）與試算，後者給 PTC 的實測與「能碰到什麼」的取捨，兩張分開發都會缺一半。
  3. `bash-add-ons-no-detectable-gain` ＋ `baseline-who-built-it`：都是「怎麼讀這篇的數字」——加東西看不出差異、基準線是自己做的。合成一則「冷靜讀實驗」，結尾給能存的三問檢查法。（2026-12-01 系列讀者測試後：基準線的 +24.6／+6.2 已在第 1 則冷靜濾鏡講過，本則刪掉那頁，只保留三問檢查法。）
- 順序：結果 → 機制與替代方案 → 怎麼讀結果。第 1 則已給出結論，第 2、3 則不回頭重教「Bash 贏」。
- 視覺：Dark Terminal Editorial × Bento（philosophy.md），三則同一套模板 `render_slides.py`。

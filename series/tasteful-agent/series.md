---
id: tasteful-agent
name: "AI 的決策品味"
philosophy: series/tasteful-agent/philosophy.md   # Dark Exam Editorial × Bento（答案卷、A/B 晶片、語意色）
color: obsidian-exam   # 相鄰系列不同色（bash-agent 用 obsidian-terminal）
style: dark-exam-bento
renderer: series/tasteful-agent/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/tasteful-agent/render_slides.py <spec.json>
members:
  - concept: pairwise-eval-swap-order-twice
    planned_title: 永遠只選 A 的 AI，憑什麼二選一拿 50%？
    summary: 二選一要對調順序考兩次，兩次都對才算對；亂猜的基準線是 25%
  - concept: taste-bench-frontier-results
    also: [taste-fork-outcome-labels]
    planned_title: 最強的 AI，選對方向只有 59.7%
    summary: 用 agent 自己跑過的軌跡出題；決定性的證據出現得越晚，模型越答不準
  - concept: taste-privileged-teacher-distillation
    also: [taste-advice-deployment-gap, forward-kl-truncation-teacher-topk]
    planned_title: AI 的品味能訓練嗎？先問岔路口是誰找的
    summary: 偷看過答案的老師教學生，選對率 30.0% 升到 47.9%；但還不能直接用在新任務
hashtag: TastefulAgent
status: planning
---

# AI 的決策品味

來源文章：`tasteful-agent`（6 張卡，全部用上，做成 3 則）。
網址：https://datasciocean.com/paper-intro/tasteful-agent/

## 規劃備忘（2026-12-01，Claude 依 AGENTS.md 規則 12 與 batch-and-publish.md §1 第 4 點「多卡彈性合併」決定）

- **6 張卡 → 3 則**，每張卡的重要觀念都有位置：
  1. `pairwise-eval-swap-order-twice`（PR #5 做好的獨立貼文，改成系列第 1 則）：最通用、脫離論文也成立，而且第 2 則的「亂猜基準線 25%」要靠它先講清楚（被依賴的先發）。內容不變，只加系列標籤、hashtag 與 Threads「同系列」。
  2. `taste-bench-frontier-results` ＋ `taste-fork-outcome-labels`：成績單離不開「題目怎麼來」——岔路口、用結果當標籤、造題漏斗。分開發，第一則只有分數、第二則只有造題，讀者都抓不到為什麼。
  3. `taste-privileged-teacher-distillation` ＋ `taste-advice-deployment-gap` ＋ `forward-kl-truncation-teacher-topk`：同一批學生的兩個實驗（選對率、讓 executor 做更好），加上蒸餾實作的一個工程細節（截斷要留老師的前 K 名）。forward KL 那張卡單獨成一則太窄，放成一張「工程彩蛋」卡片。
- 視覺：Dark Exam Editorial × Bento（philosophy.md），沿用第 1 則的答案卷語言；三則同一套模板 `render_slides.py`。

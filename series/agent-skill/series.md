---
id: agent-skill
name: "Agent Skill 實測"
philosophy: series/agent-skill/philosophy.md   # Dark Playbook Editorial × Bento（步驟手冊、服務時間軸、勝負格、Skill 庫格牆）
color: obsidian-mint   # 相鄰系列不同色（前一個 Agent 系列 active-saddler 是 obsidian-rose）
style: dark-playbook-bento
renderer: series/agent-skill/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/agent-skill/render_slides.py <spec.json>
members:
  - concept: agent-skill-fixes-slips-not-judgment
    also: [agent-skill-procedural-anchor]
    planned_title: SKILL.md 治得好粗心，治不好判斷力
    summary: 把步驟固定下來，環境沒弄好的失誤幾乎消失；演算法寫錯、沒實際跑過，幾乎沒動
  - concept: agent-skill-distill-from-successes
    also: [agent-skill-gain-vs-raw-uncertain]
    planned_title: 只拿失敗案例寫 Skill，還不如不寫
    summary: 成功案例打底的 Skill 12 格全贏，只用失敗案例的 6 格全輸；每筆要標明成功還是失敗
  - concept: agent-skill-library-precision-vs-success
    planned_title: Skill 裝到 100 個，選準率掉到約九分之一
    summary: 任務成功率卻幾乎沒動；先分清楚你量的是選得準，還是做得成
hashtag: AgentSkills
recap: false   # 沿用 A9（人 2026-12-13 always-on 定的原則）：每則零前情提要
members_locked: true   # 2026-12-28 人 review 3 則成品後接受並鎖定
status: ready   # 2026-12-28 審查全過、已排程（日期看 `state.py schedule list`）
---

# Agent Skill 實測

來源文章：`demystifying-agent-skills`（5 張卡，全部用上，合併成 3 則）。
文章標題：Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
網址：https://datasciocean.com/paper-intro/demystifying-agent-skills/

## 規劃備忘

### 2026-12-28 初版（套用 A3、A4、A6、A9）

- **5 張卡 → 3 則**（`batch-and-publish.md` §1 多卡彈性合併）：
  1. 主卡 `agent-skill-fixes-slips-not-judgment` ＋ 併入 `agent-skill-procedural-anchor`：「固定步驟」是機制，「治得好粗心、治不好判斷力」是這個機制的結果，拆開發兩則都要重講一次。
  2. 主卡 `agent-skill-distill-from-successes` ＋ 併入 `agent-skill-gain-vs-raw-uncertain`：檢定不顯著的原因之一，就是把全用失敗案例做的 Skill 也平均進去；兩張卡合起來才回答得了「到底值不值得寫」。另以 `cite_concepts` 借用 procedural-anchor 的短計畫實驗（c8、c9）。
  3. `agent-skill-library-precision-vs-success`：Skill 庫變大是另一個問題，實驗也獨立，單獨一則。
- **第 2 張不放清單，清單移到倒數第二或第三張**：系列層讀者測試（active-saddler）指出，名詞還沒解釋就先丟清單，讀者會滑走；A5 到 2026-12-28 也看不到效果。所以這個系列不套用 A5，照 `ig-carousel.md` §0A 讓第 2 張直接兌現封面。
- hook 樣態：正面對決 → 反直覺斷言 → 數字落差（前一個系列最後一則是讀者疑問）。
- 用語：Raw 寫「什麼經驗都不給」；Workflow memory 寫「直接附執行紀錄」；程序錨點寫「固定步驟」；precision 寫「選準率」，第一次出現帶 Precision；準確率差距寫 %，寫清楚誰減誰。
- **沒用 `agent-skill-library-precision-vs-success` c7 的數字**：卡寫 Gemini CLI 的 precision 從 18.6% 起跳，但卡上附的原圖（Figure 3 右圖）在 5 個 Skill 時約 17%，對不上；c8 的機制改用假設例子說明。已寫進回報，由上游查。
- 論文書目（外部查證，非卡）：arXiv 2608.14036。

### 2026-12-28 審查結果

- 第 1、3 則：忠實者、讀者第 3 輪通過。
- 第 2 則：讀者通過；忠實者第 3 輪仍退回 2 處，已達輪數上限。兩處修正後，人同意加派第 4 輪，只審改過的區塊（第 3、5 張與 caption），通過。
- 系列層讀者測試：封面 4／4／3 分，三則重點都講得出來；可能不追第 3 則，因為封面就把結論講完了。沒採納的意見：第 2 則「主張剛立起來就被自己打折」，因為平均不顯著與 62% 的例外都是必須交代的限定條件。

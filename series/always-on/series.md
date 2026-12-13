---
id: always-on
name: "24 小時 AI 助理怎麼做"
philosophy: series/always-on/philosophy.md   # Dark Night-Shift Editorial × Bento（收件匣表格、睡眠時間軸、核准卡、防線閘門）
color: obsidian-indigo   # 相鄰系列不同色（Dark Bento 已用：obsidian-terminal、obsidian-exam、obsidian-violet、obsidian-cyan、obsidian-amber、obsidian-coral）
style: dark-nightshift-bento
renderer: series/always-on/render_slides.py   # 自訂渲染（共用核心 scripts/bento.py）：uv run python series/always-on/render_slides.py <spec.json>
members:
  - concept: always-on-sleep-wake-event-inbox
    planned_title: 24 小時幫你跑任務的 AI，為什麼不會整天燒錢？
    summary: 事件先寫進一張收件匣，單一 Worker 醒來做一輪就睡；沒事時 Token 消耗是零
  - concept: always-on-deferred-approval-toctou
    also: [always-on-security-insider-threat]
    planned_title: 主管晚 3 天才按「同意」，AI 會不會多退一次款？
    summary: 遲來的核准靠後端比對訂單版本擋下；AI 能改設定、寫程式，權限要放在系統外部
  - concept: always-on-discernment-start-quiet
    planned_title: AI 助理太愛插嘴？讓它該閉嘴就閉嘴
    summary: 每一輪只有三種收尾，保持沉默是其中一種；從安靜起步，靠人類反應慢慢賺主動權
  - concept: always-on-memory-anti-rot
    also: [persistent-agent-goal-engineering]
    planned_title: AI 助理越用越亂、記一堆過時資料？
    summary: 記憶只存查不回來的、索引先行；新事實覆寫舊事實；職責切對，糾正一次就夠
hashtag: AlwaysOnAgent
recap: false   # 人 2026-12-13 決定：每則零前情提要，第 2 張直接給懶人清單（check_a 不要求回顧頁）
status: planning
members_locked: true   # 人 2026-12-13 接受 4 則成品後鎖定
---

# 24 小時 AI 助理怎麼做

來源文章：`always-on-agents`（6 張卡，全部用上，做成 4 則）。
文章標題：Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解
網址：https://datasciocean.com/ai-concept/always-on-agents/

## 規劃備忘

### 2026-12-13 改版（人審閱第一版後的決定：選項 A，不限縮則數、大改標題與第 2 張）

人的四條原則：零前情提要（每則封面與 Threads 第一句自帶「AI／AI 助理／Agent」＋具體痛點）、標題走生活／工作痛點＋白話結果、第 2 張直接給可收藏的懶人清單（每則 7～8 張內）、caption 與 Threads 超白話（TOCTOU 這類縮寫只留圖卡小字）。據此：

- **6 張卡 → 4 則**（原第 3 則拆成兩則，每則只講一個痛點）：
  1. `always-on-sleep-wake-event-inbox`（7 張）：帳單為什麼不會爆 → 清單 → 四個事故 → 收件匣 → 單一 Worker → 重播與休眠 → 帶走。刪掉 foldContext 帳本（系列讀者測試：尾巴發散）。
  2. `always-on-deferred-approval-toctou` ＋ `always-on-security-insider-threat`（8 張）：多退一次款 → 上線檢查清單 → 等人核准 → 三天時間線 → 四道防線 → 「錢擋住了，程式碼呢？」→ Repo-Bot 攻防 → 帶走。刪掉自建／託管頁（尾巴發散），商業立場的提醒移到 Threads 回覆。
  3. `always-on-discernment-start-quiet`（6 張）：太愛插嘴 → 清單 → Design Doc 翻車 → 三種收尾 → 慢慢賺主動權 → 帶走。只用一張卡，不灌水。
  4. `always-on-memory-anti-rot` ＋ `persistent-agent-goal-engineering`（7 張）：越用越亂 → 清單 → 全塞資料庫的三種災難 → 記憶目錄 → 覆寫鏈與做夢 → 糾正一次就夠 → 帶走。目標工程併進記憶這則：兩張卡都在回答「人給的糾正怎麼留下來、怎麼複用」（記憶卡 c5 使用者筆記存「歷次的糾正紀錄」、c12 糾正是記憶來源）。
- 每則都不放前情提要，第 2 張是「懶人清單」（共用版型 `checklist`），讀者不看後面也能帶走招式。
- hook 樣態：讀者疑問 → 情境痛點 → 讀者疑問 → 情境痛點（相鄰不同）。
- 系列名改成「24 小時 AI 助理怎麼做」（圖上不放 Always-on 這種要先懂的詞）；hashtag 不變。
- 用語：主詞用「AI」「AI 助理」「Agent」；Event Inbox 第一次出現寫「一張事件收件匣」；TOCTOU 只在第 4 張小字出現、caption 與 Threads 寫「時間差」。

### 2026-12-13 初版（已被上面的改版取代）

6 張卡做成 3 則（判斷力＋記憶＋目標工程合一則）。系列讀者測試指出第 2→3 則跳題、每則後半發散；人審閱後要求改版。

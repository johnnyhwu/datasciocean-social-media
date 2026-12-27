"""Stage 2 的狀態：每個觀念各格式做到哪、發布紀錄、待回補清單。

觀念卡在 concept-wiki submodule 裡唯讀，所以「這個觀念的 IG／Threads 做到哪、發了沒」記在本 repo 的
`state/<concept-id>.yaml`（人看得懂、git 可追）。

用法（repo 根目錄）：
  uv run python .agents/skills/make-social-post/scripts/state.py status
      列出每個觀念的論點、各格式狀態（新格式與沒有狀態檔的觀念都算 not_tried）
  uv run python .agents/skills/make-social-post/scripts/state.py ready <concept> <format> <pack-dir> [--hook-accepted]
      發布包完成、等人確認後發布（存量就是 ready 的數量）。spec 的 hook.candidate 還寫著「暫定／待人挑」時會拒絕；
      人明講接受 hook（「目前可以」不算）後才加 --hook-accepted
  uv run python .agents/skills/make-social-post/scripts/state.py unsuitable <concept> <format> "<原因>"
      這個格式做不出合格版本（pipeline 不再自動嘗試；觀念卡不動）
  uv run python .agents/skills/make-social-post/scripts/state.py record <concept> <format> --url URL
        --published-at 2026-10-05T20:00 [--series-id ID] [--hook-type 樣態] [--mentions a,b]
      寫回發布紀錄；狀態改為 published，並重算回補清單。API 發佈（--confirm）成功後會自動呼叫，只有人手動發布時才需要手動執行
  uv run python .agents/skills/make-social-post/scripts/state.py backfill
      重新產生 state/backfill.md（程式產生，不手改；只列 Threads，回補由 threads_publish.py backfill 做）
  uv run python .agents/skills/make-social-post/scripts/state.py schedule list
      列出發文排程 state/schedule.yaml（每天 1 則），標出各則現在是 ready、published 還是缺狀態
  uv run python .agents/skills/make-social-post/scripts/state.py schedule due [--date YYYY-MM-DD]
      列出到期（日期 ≤ 今天，Asia/Taipei）還沒發布的貼文；沒有就印「今天沒有到期的貼文」
  uv run python .agents/skills/make-social-post/scripts/state.py schedule add <concept> [--date YYYY-MM-DD]
      把一則 ready 的貼文排進去；沒給日期就接在最後一天的隔天。併入別則的副卡、已發布、已排過、同一天已有貼文都會拒絕
  uv run python .agents/skills/make-social-post/scripts/state.py schedule insert <concept> --date YYYY-MM-DD [--pending-review] [--dry-run]
      插到指定日期；那天起還沒發布的貼文依序順延（只往後推到有空檔為止，不改先後順序，已發布的不動）。--dry-run 只印會怎麼改。
      --pending-review：貼文做完、還在等人 review（沒有標 ready）也能先佔位；發布包的程式 B 要全過。人接受後照常 state.py ready

狀態值：not_tried | ready | published | unsuitable。
posts[] 必須記錄的識別碼（成效分析系統事後很難補）：觀念 id、系列 id、格式、網址、發布時間、hook 樣態、提及的觀念。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

import cardlib as W

STATE = W.STATE_DIR
FORMATS = ["ig_carousel", "threads_thread"]
STATUSES = {"not_tried", "ready", "published", "unsuitable"}
# 回補只做 Threads（2026-10-10 人決定）：IG 的 API 不能改 caption、人也不手動做，所以 IG 不列回補；
# 限時動態、精選集、置頂同樣不做。Threads 由 Claude 用 API 在原串文後面接一則回覆（threads_publish.py backfill）。
BACKFILL_FORMATS = ["threads_thread"]


def path_of(concept: str) -> Path:
    return STATE / f"{concept}.yaml"


def load(concept: str) -> dict:
    p = path_of(concept)
    d = yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}
    d = d or {}
    d.setdefault("concept", concept)
    d.setdefault("formats", {})
    d.setdefault("posts", [])
    return d


def save(d: dict) -> None:
    STATE.mkdir(exist_ok=True)
    path_of(d["concept"]).write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")


def also_of(concept: str) -> list[str]:
    """這個觀念的貼文併入了哪些其他卡（系列檔成員的 also）。併入的卡不單獨發文，狀態跟著主卡走。"""
    for sf in W.SERIES_DIR.glob("*/series.md") if W.SERIES_DIR.exists() else []:
        s = yaml.safe_load(re.match(r"^---\n(.*?)\n---", sf.read_text(encoding="utf-8"), re.S).group(1))
        for m in s.get("members") or []:
            if m["concept"] == concept:
                return list(m.get("also") or [])
    return []


def concept_ids() -> list[str]:
    return [c.front["id"] for c in W.load_all_cards()]


def status() -> None:
    cards = {c.front["id"]: c for c in W.load_all_cards()}
    print("| 觀念 | 一句話論點 | " + " | ".join(FORMATS) + " |")
    print("|---|---|" + "---|" * len(FORMATS))
    for cid, c in cards.items():
        d = load(cid)
        thesis = next(x["text"] for x in c.claims if x["role"] == "thesis")[:40]
        cells = [(d["formats"].get(f) or {}).get("status", "not_tried") + (
            f"（併入 {d['formats'][f]['merged_into']}）" if (d["formats"].get(f) or {}).get("merged_into") else "") for f in FORMATS]
        print(f"| {cid} | {thesis} | " + " | ".join(cells) + " |")
    ready = sum(1 for cid in cards if any((v or {}).get("status") == "ready" and not (v or {}).get("merged_into")
                                          for v in load(cid)["formats"].values()))
    print(f"\n存量（ready）：{ready} 則")


def provisional_hook(pack: str) -> str | None:
    """發布包的 hook 還是暫用的（spec.json 的 hook.candidate 含「暫定」或「待人」）就回傳該文字，否則 None。
    暫用的 hook 要人明講接受才能標 ready（規則 12；發布不能撤回）。找不到 spec.json 不擋。"""
    sp = Path(pack) / "_build" / "spec.json"
    if not sp.exists():
        return None
    cand = str((json.loads(sp.read_text(encoding="utf-8")).get("hook") or {}).get("candidate") or "")
    return cand if re.search(r"暫定|待人", cand) else None


def _published_elsewhere(o: dict, fmt: str, concept: str) -> bool:
    """併入的卡已經隨別則貼文（或自己）發布過：不覆蓋，保留它原本併入的那一則。"""
    cur = o["formats"].get(fmt) or {}
    return cur.get("status") == "published" and cur.get("merged_into") != concept


def set_format(concept: str, fmt: str, **fields) -> None:
    assert concept in concept_ids(), f"觀念不存在：{concept}"
    assert fields["status"] in STATUSES
    assert fmt in FORMATS, f"格式名不對：{fmt}（要用 {' 或 '.join(FORMATS)}）"
    d = load(concept)
    d["formats"][fmt] = fields
    save(d)
    for other in also_of(concept):      # 併入的卡：狀態同步，標明併入哪一則（不計入存量）
        assert other in concept_ids(), f"併入的觀念不存在：{other}"
        o = load(other)
        if _published_elsewhere(o, fmt, concept):
            continue
        o["formats"][fmt] = {**fields, "merged_into": concept}
        save(o)


def record(concept: str, fmt: str, url: str, published_at: str, series_id: str | None, hook_type: str | None,
           mentions: list[str]) -> None:
    assert fmt in FORMATS, f"格式名不對：{fmt}（要用 {' 或 '.join(FORMATS)}）"
    d = load(concept)
    pid = f"{concept}:{fmt}"
    d["posts"] = [p for p in d["posts"] if p["post_id"] != pid]
    d["posts"].append({"post_id": pid, "format": fmt, "series_id": series_id, "url": url,
                       "published_at": published_at, "hook_type": hook_type, "mentions": mentions, "backfilled": []})
    d["formats"][fmt] = {"status": "published"}
    save(d)
    for other in also_of(concept):      # 併入的卡：標為已發布，但不另記一筆貼文（網址只記在主卡，回補清單才不會重複）
        o = load(other)
        if _published_elsewhere(o, fmt, concept):
            continue
        o["formats"][fmt] = {"status": "published", "merged_into": concept}
        save(o)
    backfill()


def series_info() -> tuple[dict[str, list[str]], dict[str, str]]:
    """系列成員（發文順序）與各觀念的 planned_title。"""
    members: dict[str, list[str]] = {}
    titles: dict[str, str] = {}
    for f in W.SERIES_DIR.glob("*/series.md"):
        s = yaml.safe_load(re.match(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S).group(1))
        members[s["id"]] = [m["concept"] for m in s["members"]]
        for m in s["members"]:
            titles[m["concept"]] = m.get("planned_title", m["concept"])
    return members, titles


def backfill_items() -> list[dict]:
    """已發布、但缺少「之後才發布的同系列或提及觀念」連結的貼文（只列 BACKFILL_FORMATS）。
    每項：{post_id, concept, format, url, series_id, target, target_published_at}。"""
    series_members, _ = series_info()
    states = {cid: load(cid) for cid in concept_ids()}
    first_pub: dict[str, str] = {}   # 觀念 -> 最早的發布時間
    for cid, d in states.items():
        times = [p["published_at"] for p in d["posts"]]
        if times:
            first_pub[cid] = min(times)
    items = []
    for cid, d in states.items():
        for p in d["posts"]:
            if p["format"] not in BACKFILL_FORMATS:
                continue
            targets = set(p.get("mentions") or [])
            if p.get("series_id"):
                targets |= set(series_members.get(p["series_id"], []))
            targets.discard(cid)
            for t in sorted(targets):
                if t in first_pub and first_pub[t] > p["published_at"] and t not in (p.get("backfilled") or []):
                    items.append({"post_id": p["post_id"], "concept": cid, "format": p["format"], "url": p["url"],
                                  "series_id": p.get("series_id"), "target": t, "target_published_at": first_pub[t]})
    return items


def mark_backfilled(concept: str, fmt: str, targets: list[str]) -> None:
    """回補做完：在該貼文的 backfilled 加上被補的觀念 id，並重算清單。"""
    d = load(concept)
    for p in d["posts"]:
        if p["format"] == fmt:
            p["backfilled"] = sorted(set(p.get("backfilled") or []) | set(targets))
    save(d)
    backfill()


def backfill() -> None:
    lines = ["# 待回補連結清單（程式產生，不手改）", "",
             "已發布、但還沒補上「之後才發布的相關貼文」連結的 Threads 串文。**由 Claude 做**：`threads_publish.py backfill`（dry-run）→ 乾淨就直接 `--confirm`（不用問人），"
             "會在原串文最後一則下面接一則回覆，並自動標記已回補。IG 不回補（API 不能改 caption）；限時動態、精選集、置頂都不做。", ""]
    items = backfill_items()
    for it in items:
        lines.append(f"- [ ] `{it['post_id']}`（{it['url']}）需補 → `{it['target']}`（{it['target_published_at']} 發布）")
    if not items:
        lines.append("（目前沒有待回補項目）")
    STATE.mkdir(exist_ok=True)
    (STATE / "backfill.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote state/backfill.md（{len(items)} 項）")


USAGE = {"ready": 4, "unsuitable": 4, "record": 3}   # 指令名 + 必填位置參數的個數


# ---------------------------------------------------------------- 發文排程（state/schedule.yaml）
# 格式刻意固定成幾種行，讓根目錄的 SessionStart hook 不必裝 YAML 套件也能解析（parse_schedule 只用標準函式庫）：
#   cadence: daily / timezone: Asia/Taipei / queue: / 每則三行 `  - date: "YYYY-MM-DD"`、`    concept: <id>`、`    series: <id>`
# 排程只決定「哪天發哪一則」；發不發照樣要人確認（AGENTS.md 規則 9），排程不會自動發文。
SCHEDULE_TZ = "Asia/Taipei"
_SCHED_KEY = re.compile(r'^(\s*)(-\s+)?(\w+):\s*"?([^"#]*?)"?\s*(#.*)?$')


def schedule_path() -> Path:
    return STATE / "schedule.yaml"


def parse_schedule(text: str) -> dict:
    """只用標準函式庫解析 schedule.yaml（給 hook 用的同一套格式）。"""
    out: dict = {"cadence": "daily", "timezone": SCHEDULE_TZ, "queue": []}
    in_queue = False
    for ln, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = _SCHED_KEY.match(raw)
        if not m:
            raise ValueError(f"schedule.yaml 第 {ln} 行看不懂：{raw!r}")
        indent, dash, key, val = m.group(1), m.group(2), m.group(3), m.group(4).strip()
        if not indent and not dash:
            if key == "queue":
                in_queue = True
            else:
                out[key] = val
                in_queue = False
            continue
        if not in_queue:
            raise ValueError(f"schedule.yaml 第 {ln} 行不在 queue 底下：{raw!r}")
        if dash:
            out["queue"].append({})
        if not out["queue"]:
            raise ValueError(f"schedule.yaml 第 {ln} 行前面沒有「- date:」開頭的項目")
        out["queue"][-1][key] = val
    for i, it in enumerate(out["queue"], 1):
        for k in ("date", "concept"):
            if not it.get(k):
                raise ValueError(f"schedule.yaml 第 {i} 項缺 {k}")
        _date(it["date"])
    return out


def dump_schedule(s: dict) -> str:
    lines = ["# 發文排程：每天 1 則（state.py schedule list／due／add／insert 維護；SessionStart hook 會讀這份提醒）。",
             "# 排程不會自動發文：到期那天照 publish-flow.md 跑 dry-run，人說「發」才 --confirm。",
             f"cadence: {s.get('cadence', 'daily')}", f"timezone: {s.get('timezone', SCHEDULE_TZ)}", "queue:"]
    for it in sorted(s["queue"], key=lambda x: x["date"]):
        lines += [f'  - date: "{it["date"]}"', f"    concept: {it['concept']}", f"    series: {it.get('series') or 'standalone'}"]
    return "\n".join(lines) + "\n"


def load_schedule() -> dict:
    p = schedule_path()
    return parse_schedule(p.read_text(encoding="utf-8")) if p.exists() else {"cadence": "daily", "timezone": SCHEDULE_TZ, "queue": []}


def _date(s: str):
    import datetime as dt
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        raise ValueError(f"日期格式要是 YYYY-MM-DD：{s!r}") from None


def _today(tz: str):
    import datetime as dt
    from zoneinfo import ZoneInfo
    return dt.datetime.now(ZoneInfo(tz)).date()


def _post_status(concept: str) -> str:
    """排程用：兩個格式都 published → published；有 ready → ready；否則照第一個格式的狀態（沒有就是 not_tried）。"""
    fm = load(concept)["formats"]
    sts = [(fm.get(f) or {}).get("status", "not_tried") for f in FORMATS]
    if all(x == "published" for x in sts):
        return "published"
    if any(x == "published" for x in sts):
        return "partly_published"
    return "ready" if "ready" in sts else sts[0]


def _pack_of(concept: str) -> str:
    """發布包資料夾：state 有記就用它；還沒標 ready 的照慣例推 out/<系列或 standalone>/<觀念>。"""
    rec = (load(concept)["formats"].get("ig_carousel") or {}).get("pack")
    return rec or f"out/{series_of(concept)}/{concept}"


def _pack_built(concept: str) -> bool:
    """發布包真的做完：有 spec.json、有人看的 README.md，程式 B 全過。"""
    b = W.ROOT / _pack_of(concept)
    cb = b / "_build" / "checks-b.json"
    return ((b / "_build" / "spec.json").exists() and (b / "README.md").exists() and cb.exists()
            and json.loads(cb.read_text(encoding="utf-8")).get("pass") is True)


def _sched_label(concept: str) -> str:
    st = _post_status(concept)
    return "待人 review，還不能發" if st == "not_tried" and _pack_built(concept) else st


def series_of(concept: str) -> str:
    members, _ = series_info()
    return next((sid for sid, ms in members.items() if concept in ms), "standalone")


def schedule_list() -> None:
    s = load_schedule()
    if not s["queue"]:
        print("排程是空的（state/schedule.yaml 沒有項目）")
        return
    print(f"排程：{s['cadence']}，時區 {s['timezone']}，共 {len(s['queue'])} 則")
    for it in sorted(s["queue"], key=lambda x: x["date"]):
        print(f"  {it['date']}  {it['concept']}（{it.get('series', 'standalone')}）  [{_sched_label(it['concept'])}]")


def schedule_due(on: str | None = None) -> list[dict]:
    s = load_schedule()
    today = _date(on) if on else _today(s.get("timezone") or SCHEDULE_TZ)
    due = [it for it in sorted(s["queue"], key=lambda x: x["date"])
           if _date(it["date"]) <= today and _post_status(it["concept"]) != "published"]
    if not due:
        print(f"今天（{today}）沒有到期的貼文")
    for it in due:
        late = "（逾期）" if _date(it["date"]) < today else ""
        print(f"到期{late}：{it['date']}  {it['concept']}（{it.get('series', 'standalone')}）  [{_sched_label(it['concept'])}]  "
              f"發布包 {_pack_of(it['concept'])}")
    return due


def _cannot_schedule(concept: str, queue: list[dict], pending_review: bool = False) -> str | None:
    """不能排進去的原因；可以排就回傳 None（add 與 insert 共用）。"""
    fm = load(concept)["formats"]
    if any((v or {}).get("merged_into") for v in fm.values()):
        return f"{concept} 已併入 {next(v['merged_into'] for v in fm.values() if v and v.get('merged_into'))}，排主卡那一則"
    st = _post_status(concept)
    if pending_review and st == "not_tried":
        if not _pack_built(concept):
            return f"{concept} 的發布包還沒做完（{_pack_of(concept)} 要有 spec.json、README.md，而且程式 B 全過）"
    elif st != "ready":
        return f"{concept} 的狀態是 {st}，只有 ready 的貼文能排進去"
    if any(it["concept"] == concept for it in queue):
        return f"{concept} 已經在排程裡"
    return None


def schedule_insert(concept: str, on: str, pending_review: bool = False, dry_run: bool = False) -> int:
    """插到 on 那天，把擋到的未發布貼文依序往後推一天；遇到空檔就停，已發布（含只發了一個平台）的日期不動、直接跳過。"""
    import datetime as dt
    s = load_schedule()
    day = _date(on)
    today = _today(s.get("timezone") or SCHEDULE_TZ)
    why = _cannot_schedule(concept, s["queue"], pending_review)
    if not why and day < today:
        why = f"{day} 已經過去了（今天是 {today}）"
    fixed = {_date(it["date"]) for it in s["queue"] if _post_status(it["concept"]) in ("published", "partly_published")}
    if not why and day in fixed:
        why = f"{day} 那天的貼文已經發布，不能順延"
    if why:
        print(f"拒絕：{why}")
        return 1
    moved, last = [], day       # last：目前已經被佔走的最後一天
    for it in sorted(s["queue"], key=lambda x: x["date"]):
        cur = _date(it["date"])
        if cur < day or cur in fixed:
            continue
        if cur > last:          # 前面有空檔，後面不用再推
            break
        new = last + dt.timedelta(days=1)
        while new in fixed:
            new += dt.timedelta(days=1)
        moved.append((it["concept"], cur, new))
        it["date"] = new.isoformat()
        last = new
    s["queue"].append({"date": day.isoformat(), "concept": concept, "series": series_of(concept)})
    if not dry_run:
        STATE.mkdir(exist_ok=True)
        schedule_path().write_text(dump_schedule(s), encoding="utf-8")
    print(f"{'（dry-run，沒有寫入）會插入' if dry_run else '已插入'}：{day}  {concept}  [{_sched_label(concept)}]")
    print(f"順延 {len(moved)} 則" + ("：" if moved else ""))
    for c, a, b in moved:
        print(f"  {a} → {b}  {c}")
    return 0


def schedule_add(concept: str, on: str | None = None) -> int:
    import datetime as dt
    s = load_schedule()
    day = _date(on) if on else None     # 日期格式先驗，錯了直接報錯
    why = _cannot_schedule(concept, s["queue"])
    if why:
        print(f"拒絕：{why}")
        return 1
    if day:
        pass
    elif s["queue"]:
        day = max(_date(it["date"]) for it in s["queue"]) + dt.timedelta(days=1)
    else:
        day = _today(s.get("timezone") or SCHEDULE_TZ) + dt.timedelta(days=1)
    if any(_date(it["date"]) == day for it in s["queue"]):
        print(f"拒絕：{day} 已經排了別則（每天 1 則）")
        return 1
    s["queue"].append({"date": day.isoformat(), "concept": concept, "series": series_of(concept)})
    STATE.mkdir(exist_ok=True)
    schedule_path().write_text(dump_schedule(s), encoding="utf-8")
    print(f"已排程：{day}  {concept}")
    return 0


def schedule(a: list[str]) -> int:
    sub = a[0] if a else "list"
    opt = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None
    try:
        if sub == "list":
            schedule_list()
        elif sub == "due":
            schedule_due(opt("--date"))
        elif sub == "add":
            if len(a) < 2 or a[1].startswith("--"):
                print("用法：state.py schedule add <concept> [--date YYYY-MM-DD]")
                return 1
            return schedule_add(a[1], opt("--date"))
        elif sub == "insert":
            if len(a) < 2 or a[1].startswith("--") or not opt("--date"):
                print("用法：state.py schedule insert <concept> --date YYYY-MM-DD [--pending-review] [--dry-run]")
                return 1
            return schedule_insert(a[1], opt("--date"), "--pending-review" in a, "--dry-run" in a)
        else:
            print("用法：state.py schedule list | due [--date YYYY-MM-DD] | add <concept> [--date YYYY-MM-DD]"
                  " | insert <concept> --date YYYY-MM-DD [--pending-review] [--dry-run]")
            return 1
    except ValueError as e:
        print(f"錯誤：{e}")
        return 1
    return 0


def main(a: list[str]) -> int:
    cmd = a[0] if a else "status"
    if cmd in USAGE and len(a) < USAGE[cmd]:
        hint = "（查存量與各格式狀態用 status，不是 ready）" if cmd == "ready" else ""
        print(f"參數不足：{cmd} 需要 {USAGE[cmd] - 1} 個位置參數，只給了 {len(a) - 1} 個{hint}\n")
        print(__doc__)
        return 1
    if cmd == "status":
        status()
    elif cmd == "ready":
        cand = provisional_hook(a[3])
        if cand and "--hook-accepted" not in a:
            print(f"拒絕標 ready：hook 還是暫用的（hook.candidate＝「{cand}」）。\n"
                  "先單獨問人是否接受這個 hook（要明講接受，「目前可以」不算）；人接受後加 --hook-accepted 重跑。")
            return 1
        set_format(a[1], a[2], status="ready", pack=a[3])
    elif cmd == "unsuitable":
        set_format(a[1], a[2], status="unsuitable", reason=a[3])
    elif cmd == "record":
        opt = lambda k: a[a.index(k) + 1] if k in a else None
        record(a[1], a[2], opt("--url"), opt("--published-at"), opt("--series-id"), opt("--hook-type"),
               (opt("--mentions") or "").split(",") if opt("--mentions") else [])
    elif cmd == "backfill":
        backfill()
    elif cmd == "schedule":
        return schedule(a[1:])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""程式 A：貼文的引用標記與格式檢查（引用標記、比較詞、限定條件、字數、重疊率…；規則見 references/program-a.md）。

用法：uv run python .agents/skills/make-social-post/scripts/check_a.py out/<series>/<concept>/_build/spec.json
結束碼：0 通過（可能有 HINT）、1 有 ERROR。

貼文被改寫過，不能比對字面，所以靠「標記編號」：每個區塊（投影片、串文、caption 的各部分）
都要標 refs（引用卡上的 claim id），或標「結構」。引用只證明有對應，不證明意思沒走樣；走樣由忠實者判斷。

spec.json 欄位：
  slides[].refs        引用的 claim id 或 ["結構"]
  slides[].quals       這個區塊帶出的限定條件，格式 "c3#1"（c3 的第 1 條 qualifiers）
  slides[].fig_refs    （選用）這張重製圖參考了卡上哪張圖，格式 "<article>/<src>"（例如 "sag/figure1.png"）；必須是這張 refs 的主張所附的圖
  threads.body / threads.items[] / threads.last   各有 text、refs、quals（items 另有 slide；threads.mode 是 carousel 時沒有 items）
  threads.link_post    （選用）第二波「原生文字＋連結卡」：text、refs、quals、link（不寫就用 last.link）；格式規則在 threads_api.link_post_problems
  threads.topic_tag    （選用）這則 Threads 貼文的 1 個標籤（字串，不寫 #；格式規則在 threads_api.topic_tag_problems）
  caption.first / caption.nav / caption.hashtags / caption.nav_refs
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

import cardlib as W
import diagrams as D
import threads_api as TA

P = W.load_params()
OK_STATUS = {"normal", "author_confirmed"}
BIGRAM = lambda s: {s[i:i + 2] for i in range(len(s) - 1)}
NUM = re.compile(r"\d+(?:\.\d+)?")
CONTENT_LAYOUTS = {"text", "table", "chart_bars", "chart_sounding", "diagram"}


def strip_marks(s: str) -> str:
    return re.sub(r"\[\[(.+?)\]\]", r"\1", s)


def numbers(s: str) -> list[str]:
    s = re.sub(r"(?<=[A-Za-z])\d+(?=[A-Za-z])", "", s)   # 名稱裡的數字（VLM2Vec）不是數字（2026-11-09）
    return NUM.findall(re.sub(r"(?<=\w)-(?=\w)", " ", s)) if s else []


def slide_texts(sl: dict) -> list[str]:
    """逐欄位的文字（數字抽取要逐欄位，不得串接）。"""
    out = []
    for k in ("title", "body", "note", "label"):
        if sl.get(k):
            out.append(strip_marks(sl[k]))
    for r in sl.get("rows", []):
        out += list(r)
    for b in sl.get("bars", []):
        out.append(b["name"]); out += b.get("subs", [])
        out.append(f"{b['value']:g}")
        if "value2" in b:
            out.append(f"{b['value2']:g}")
    out += list(sl.get("legend", []))
    out += list(sl.get("branches", []))      # 封面岔路的標籤（分岔軌道風格）
    out += [sl["fork"]] if sl.get("fork") else []
    if sl.get("layout") == "diagram":
        out += D.texts(sl)
    return out


def main(spec_path: str) -> int:
    sp = Path(spec_path)
    doc = W.untex(json.loads(sp.read_text(encoding="utf-8")))      # `$...$` 轉純文字再檢查
    card = W.parse_card(W.WIKI / "wiki" / "concepts" / f"{doc['concept']}.md")
    claims = W.spec_claims(doc)   # 主卡裸 id；併入的卡「卡id:cN」
    if doc.get("series"):
        series = yaml.safe_load(re.match(r"^---\n(.*?)\n---", W.series_file(doc["series"]).read_text(encoding="utf-8"), re.S).group(1))
    else:      # 獨立貼文：沒有系列、沒有系列標籤；視覺在 standalone/<觀念>/（render.py 的 load_visual）
        series = {"members": [], "standalone": True}
    err, hint = [], []
    terms = (yaml.safe_load((W.ROOT / "config" / "terms.yaml").read_text(encoding="utf-8")) or {}).get("replace", {})

    def claim_text(cid):
        c = claims[cid]
        return c["text"] + " " + " ".join(c.get("source_quotes", [])) + " " + " ".join(str(q.get("text", "")) for q in c.get("qualifiers", []))

    def scope_only(cid, n):
        """數字 n 在這條主張裡只出現在 source: figure_caption 的限定條件（範圍），不在主張本文、引文或一般限定條件。"""
        c = claims[cid]
        qs = c.get("qualifiers", [])
        main = c["text"] + " " + " ".join(c.get("source_quotes", [])) + " " + " ".join(str(q.get("text", "")) for q in qs if q.get("source") != "figure_caption")
        scope = " ".join(str(q.get("text", "")) for q in qs if q.get("source") == "figure_caption")
        return n not in numbers(main) and n in numbers(scope)

    blocks = []  # (name, text_fields, refs, quals, kind)
    for i, sl in enumerate(doc["slides"], 1):
        blocks.append((f"slide{i:02d}({sl['layout']})", slide_texts(sl), sl.get("refs"), sl.get("quals", []), sl))
    th = doc["threads"]
    blocks.append(("threads.body", [th["body"]["text"]], th["body"].get("refs"), th["body"].get("quals", []), None))
    for j, it in enumerate(th.get("items", []), 1):
        blocks.append((f"threads.item{j}(slide{it['slide']})", [it["text"]], it.get("refs"), it.get("quals", []), None))
    if th.get("last"):      # 沒有文章連結的獨立貼文不發最後一則回覆（只發輪播）
        # 「同系列：<planned_title>」與下一行網址是系列檔的標題（人決定、鎖定後不改，batch_check 另驗），不是主張的內容，不做比較詞等內容檢查
        last_lines = [l for l in th["last"]["text"].split("\n") if not l.startswith(("同系列：", "http"))]
        blocks.append(("threads.last", ["\n".join(last_lines)], th["last"].get("refs"), th["last"].get("quals", []), None))
    if isinstance(th.get("link_post"), dict):
        blocks.append(("threads.link_post", [th["link_post"].get("text") or ""], th["link_post"].get("refs"), th["link_post"].get("quals", []), None))
    cap = doc["caption"]
    blocks.append(("caption.first", [cap["first"]], cap.get("first_refs"), [], None))
    blocks.append(("hook", [strip_marks(doc["hook"]["title"]), doc["hook"]["subtitle"]], doc["hook"].get("refs"), doc["hook"].get("quals", []), None))

    used_claims, used_quals = set(), set()
    for name, fields, refs, quals, sl in blocks:
        # 1. 每個區塊至少引用一條主張或標「結構」
        if not refs:
            err.append(f"{name}: 沒有 refs（需引用主張或標「結構」）"); continue
        structural = refs == ["結構"]
        txt_all = " ".join(fields)
        if structural:
            # 2. 結構區塊不得含數字、字數有上限
            if numbers(txt_all):
                err.append(f"{name}: 標「結構」卻含數字 {numbers(txt_all)}")
            if sum(len(f) for f in fields) > P["structure_text_max_chars"]:
                err.append(f"{name}: 「結構」區塊超過 {P['structure_text_max_chars']} 字（{sum(len(f) for f in fields)}）")
            continue
        bad = [r for r in refs if r not in claims]
        if bad:
            err.append(f"{name}: 引用不存在的主張 {bad}"); continue
        alone = name == "threads.link_post"      # 另外發的一則，讀者看不到輪播：限定條件要自己帶，也不能替輪播帶
        for r in refs:
            if not alone:
                used_claims.add(r)
            # 5. 狀態
            if claims[r]["status"] not in OK_STATUS:
                err.append(f"{name}: 引用了 {r}，狀態是 {claims[r]['status']}（不得使用）")
        if alone:
            waived_ids = {w.get("id") for w in doc.get("waived_quals") or [] if isinstance(w, dict)}
            err += [f"{name}: 限定條件未帶出：{r}#{k}（連結卡是獨立的一則，要自己帶）" for r in refs
                    for k in range(1, len(claims[r].get("qualifiers", [])) + 1) if f"{r}#{k}" not in quals and f"{r}#{k}" not in waived_ids]
        else:
            used_quals.update(quals)
        # 參考圖：fig_refs 列出這張重製圖參考了卡上哪張圖；必須是這張引用的主張所附的圖，檔案要在、沒被改過
        if sl and sl.get("fig_refs"):
            try:
                avail = W.slide_figures(claims, refs)
            except FileNotFoundError as e:
                err.append(f"{name}: {e}"); avail = {}
            for fid in sl["fig_refs"]:
                if fid not in avail:
                    err.append(f"{name}: fig_refs {fid!r} 不是這張引用的主張所附的圖（可用：{sorted(avail) or '無'}）")
                elif (prob := W.figure_hash_problem(avail[fid]["fig"])):
                    err.append(f"{name}: {prob}")
        ref_text = " ".join(claim_text(r) for r in refs)
        ref_text_flat = re.sub(r"\s+", "", ref_text)
        # 6./7. 數字：逐欄位抽取；必須出現在引用主張裡（HINT）；必須有比較對象（ERROR）
        for f in fields:
            for n in numbers(f):
                inref = [r for r in refs if n in numbers(claim_text(r)) or n in numbers(" ".join(claims[r].get("source_quotes", [])))]
                if not inref:
                    hint.append(f"{name}: 數字 {n} 不在引用主張原文（交忠實者重點檢查）")
                    continue
                ok_t = any(claims[r].get("comparison_target") or claims[r].get("numeric_kind") == "non_comparative" for r in inref)
                if not ok_t and all(scope_only(r, n) for r in inref):
                    ok_t = True   # 數字只出現在圖說範圍限定（source: figure_caption）：契約規定它只交代範圍（模型、預算、資料集），不是比較數字（2026-12-02）
                if not ok_t:
                    err.append(f"{name}: 數字 {n} 的引用主張 {inref} 沒有 comparison_target")
        # 8. 圖上的名稱（拉丁字詞）要被引用的主張涵蓋
        if sl and sl["layout"] in ("chart_bars", "chart_sounding"):
            for b in sl["bars"]:
                for tok in re.findall(r"[A-Za-z][A-Za-z0-9.\-]*", b["name"] + " " + " ".join(b.get("subs", []))):
                    if tok.lower() not in ref_text.lower():
                        err.append(f"{name}: 圖上名稱 {tok!r} 沒有被引用的主張涵蓋")
        if sl and sl["layout"] == "diagram":
            for tok in re.findall(r"[A-Za-z][A-Za-z0-9.\-]*", " ".join(D.texts(sl))):
                if tok.lower() not in ref_text.lower() and tok not in P.get("latin_allow", []) and tok not in (doc.get("latin_allow") or []):   # doc.latin_allow：人決定放在圖上、但卡上沒有的拉丁字詞（例如論文網址），整則貼文有效
                    err.append(f"{name}: 圖上名稱 {tok!r} 沒有被引用的主張涵蓋")
        # 9. 比較詞與全稱詞
        for w in P["comparative_words"]:
            for f in fields:
                for ex in P.get("comparative_exempt", []):      # 「最後」「最初」裡的「最」不是比較詞（2026-11-17 CER 實測誤擋）
                    f = f.replace(ex, "")
                if w in f and w not in ref_text:
                    err.append(f"{name}: 比較詞/全稱詞 {w!r} 出現在貼文，卻不在引用主張原文")
                    break
        # 用語對照（config/terms.yaml）
        for old, new in terms.items():
            if old in txt_all:
                err.append(f"{name}: 用語 {old!r} 應寫成 {new!r}（config/terms.yaml）")
        # 12. AI 腔黑名單
        for w in P["ai_tone_blacklist"]:
            if w in txt_all:
                err.append(f"{name}: AI 腔黑名單命中 {w!r}")
        # 13. 前向指稱：「後面」會被讀成這則的後面幾頁（2026-10-15）
        for w in P.get("ambiguous_forward_refs", []):
            if w in txt_all:
                err.append(f"{name}: 前向指稱 {w!r} 會被讀成這則的後面幾頁，改寫成「此系列的後續 post」")
        if "podcast" in txt_all.lower():
            err.append(f"{name}: 出現 podcast")

    # 併入的卡必須與系列檔裡這個成員的 also 一致
    mem = next((m for m in series["members"] if m["concept"] == doc["concept"]), None)
    if sorted(doc.get("also_concepts") or []) != sorted((mem or {}).get("also") or []):
        err.append(f"also_concepts {doc.get('also_concepts') or []} 與系列檔成員的 also {(mem or {}).get('also') or []} 不一致")
    # 系列檔的 planned_title 會自動填進系列地圖與 Threads 最後一則，也要符合用語對照
    for m in series["members"]:
        for old, new in terms.items():
            if old in m["planned_title"]:
                err.append(f"系列檔 planned_title {m['planned_title']!r}: 用語 {old!r} 應寫成 {new!r}")
    # 3. 被使用的主張，它綁定的限定條件必須出現在貼文某處（以 quals 標記）
    # 人明確決定不帶出的限定條件：spec 頂層 waived_quals: [{"id": "c8#1", "reason": "…"}]，reason 必填
    waived = {}
    for w in doc.get("waived_quals") or []:
        if not (isinstance(w, dict) and w.get("id") and str(w.get("reason", "")).strip()):
            err.append(f"waived_quals 每項要有 id 與 reason：{w!r}")
        else:
            waived[w["id"]] = w["reason"]
    for cid in sorted(used_claims):
        for k, q in enumerate(claims[cid].get("qualifiers", []), 1):
            if f"{cid}#{k}" not in used_quals and f"{cid}#{k}" not in waived:
                err.append(f"限定條件未帶出：{cid}#{k} {q.get('text','')[:40]}")
    # 4. evidence_from_single_source：脈絡張必須引用方法來源（role=context）的主張
    if card.front["context_type"] in ("evidence_from_single_source", "bound_to_source"):
        ctx = [s for s in doc["slides"] if s["layout"] == "context"]
        if not ctx or not any(claims[r]["role"] == "context" for r in ctx[0].get("refs", []) if r in claims):
            err.append("脈絡張沒有引用 role=context 的主張（漏交代方法來源）")
    # 張數、字數
    if len(doc["slides"]) > P["slides_max"]:
        err.append(f"投影片 {len(doc['slides'])} 張，超過 {P['slides_max']}")
    for i, sl in enumerate(doc["slides"], 1):
        body = sl.get("body", "")
        if sl["layout"] in ("text",) and not (P["body_chars"][0] <= len(body) <= P["body_chars"][1]):
            err.append(f"slide{i:02d}: 補充 {len(body)} 字，不在 {P['body_chars']}")
        if sl["layout"] == "diagram" and len(body) > P["diagram_body_max_chars"]:
            err.append(f"slide{i:02d}: 示意圖補充 {len(body)} 字，超過 {P['diagram_body_max_chars']}（補充行數預檢）")
        if sl["layout"] in ("table", "chart_bars", "chart_sounding") and len(body) > P["chart_body_max_chars"]:
            err.append(f"slide{i:02d}: 圖表版型補充 {len(body)} 字，超過 {P['chart_body_max_chars']}（補充行數預檢）")
        if sl["layout"] == "context" and len(body) > P["context_body_max_chars"]:
            err.append(f"slide{i:02d}: 脈絡張補充 {len(body)} 字，超過 {P['context_body_max_chars']}")
        note = strip_marks(sl.get("note", "")).strip()      # 圖註、腳註要是完整的一句，不是為了塞進字數而截斷的片段（人的回饋，2026-10-27）
        units = sum(.55 if ord(ch) < 128 else 1 for ch in note)      # 圖註只排一行、不換行（2026-11-17 CER：超過就被程式 B 的左右邊界擋，要重渲兩次）
        if units > P.get("note_max_units", 38):
            err.append(f"slide{i:02d}: 圖註約 {units:.0f} 字寬，超過單行上限 {P.get('note_max_units', 38)}（圖註不換行）；縮短或搬到補充")
        if note and re.search(r"[；：、，與和在]$", note):
            err.append(f"slide{i:02d}: 圖註「{note}」以「{note[-1]}」結尾，像被截斷的片段；寫成完整的一句，或搬到別頁")
        elif note and re.search(r"[的上]$", note):
            hint.append(f"slide{i:02d}: 圖註「{note}」以「{note[-1]}」結尾，確認是完整的一句，不是被截斷的片段")
        if sl["layout"] == "diagram":      # 圖只是把同張的標題與補充重講一遍：要換成文字沒有的資訊（具體的假設例子、關係、對比）
            dtxt = re.sub(r"\s+", "", " ".join(D.texts(sl)))
            btxt = re.sub(r"\s+", "", " ".join(strip_marks(sl.get(k, "")) for k in ("title", "body")))
            bg = BIGRAM(dtxt)
            if bg and len(bg & BIGRAM(btxt)) / len(bg) > P["diagram_text_overlap_hint"]:
                hint.append(f"slide{i:02d}: 圖上文字有 {len(bg & BIGRAM(btxt)) / len(bg):.0%} 在重述同張的標題與補充；圖要多給文字沒有的資訊（具體例子、關係、對比），不是把字裝進框裡（ig-carousel.md §0「每張圖要比文字多給資訊」）")
        lim = P["cover_title_precheck_chars"] if sl["layout"] == "cover" else P["title_precheck_chars"]
        if len(strip_marks(sl.get("title", ""))) > lim + 10:
            hint.append(f"slide{i:02d}: 主標 {len(strip_marks(sl.get('title','')))} 字，預檢上限 {lim}（以渲染行數為準）")
    # Threads
    if len(th["body"]["text"]) > P["thread_body_max_chars"]:
        err.append(f"Threads 正文 {len(th['body']['text'])} 字，超過 {P['thread_body_max_chars']}")
    if re.search(r"https?://|datasciocean\.com", th["body"]["text"]) or any(re.search(r"https?://|datasciocean\.com", it["text"]) for it in th.get("items", [])):
        err.append("Threads：連結只能放在最後一則")
    err += [f"Threads：{x}" for x in TA.topic_tag_problems(th.get("topic_tag"))]
    if th.get("topic_tag") is not None and TA.inline_tags(th["body"]["text"]):
        err.append(f"Threads：正文有 #{TA.inline_tags(th['body']['text'])[0]}，平台會自動當成標籤，和 topic_tag 衝突；把正文的 # 拿掉")
    err += [f"Threads：{x}" for x in TA.link_post_problems(th, P["thread_desc_overlap_max"])]
    carousel = th.get("mode") == "carousel"
    if carousel:     # 一則輪播貼文（全部投影片）＋最後一則回覆；不逐張寫串文
        if th.get("items"):
            err.append("Threads 輪播模式（mode: carousel）不該有 items（圖片都在同一則貼文裡）")
        if not 2 <= len(doc["slides"]) <= 20:
            err.append(f"Threads 輪播要 2～20 張，目前 {len(doc['slides'])} 張")
    content_idx = [i for i, s in enumerate(doc["slides"], 1) if s["layout"] in CONTENT_LAYOUTS]
    if not carousel and sorted(it["slide"] for it in th["items"]) != content_idx:
        err.append(f"Threads 串文與內容投影片不是一對一：串文 {sorted(it['slide'] for it in th['items'])}，內容張 {content_idx}")
    for j, it in enumerate(th.get("items", []), 1):
        sl = doc["slides"][it["slide"] - 1]
        img = re.sub(r"\s+", "", " ".join(slide_texts(sl)))
        d = re.sub(r"\s+", "", it["text"])
        bd = BIGRAM(d)
        if bd:
            ov = len(bd & BIGRAM(img)) / len(bd)
            if ov > P["thread_desc_overlap_max"]:
                err.append(f"threads.item{j}: 與圖上文字重疊率 {ov:.0%} 超過 {P['thread_desc_overlap_max']:.0%}（描述只是在重述圖）")
    # caption
    if len(cap["first"]) > P["caption_first_sentence_max_chars"]:
        err.append(f"caption 第一句 {len(cap['first'])} 字，超過 {P['caption_first_sentence_max_chars']}")
    if len(cap["hashtags"]) > P["hashtags_max"]:
        err.append(f"hashtag {len(cap['hashtags'])} 個，超過 {P['hashtags_max']}")
    if not series.get("standalone") and series["hashtag"] not in cap["hashtags"]:
        err.append(f"系列貼文必須含系列標籤 #{series['hashtag']}")
    if "podcast" in json.dumps(doc, ensure_ascii=False).lower():
        err.append("貼文內容出現 podcast")
    # 可轉傳頁（實驗 E5，2026-12-29）：每則剛好一張有「傳給正在…的同事」這一行；追蹤 CTA（A3）停用。
    # 只提 HINT：規則之前做好、已審過的貼文重跑程式 A 時不該被擋。
    share = [i for i, sl in enumerate(doc["slides"], 1) if any(re.match(r"\s*傳給.{2,}", line) for t in slide_texts(sl) for line in str(t).split("\n"))]
    if len(share) != 1:
        hint.append("沒有可轉傳頁：要有一張寫明轉給誰，用「傳給」開頭（例：傳給正在調 Agent 的同事）" if not share
                    else f"可轉傳頁有 {len(share)} 張（第 {'、'.join(map(str, share))} 張）：每則只留一張")
    follow = re.compile(r"追蹤\s*@|@datasciocean[^\n]*追蹤|追蹤[^\n]{0,12}@datasciocean")
    for where, txts in [(f"slide{i:02d}({sl['layout']})", slide_texts(sl)) for i, sl in enumerate(doc["slides"], 1)] + [("caption", [cap["first"], cap.get("nav") or ""])]:
        if any(follow.search(str(t)) for t in txts):
            hint.append(f"{where}: 有追蹤 CTA（A3 已停用），新貼文改放可轉傳頁")
    # 回顧頁（recap，第 2 頁）：只用在系列第 2 則以後；標題與細節（summary）由系列檔填入，鎖定後不改
    for i, sl in enumerate(doc["slides"], 1):
        if sl["layout"] != "recap" and not (sl["layout"] == "series_map" and sl.get("current") and series.get("members") and any(m.get("summary") for m in series["members"])):
            continue
        mids = [m["concept"] for m in series.get("members", [])]
        if series.get("standalone") or sl.get("current") not in mids:
            err.append(f"slide{i:02d}({sl['layout']}): 要有 current，而且是這個系列的成員"); continue
        if sl["layout"] == "recap":
            if i not in (2, 3):     # 2026-11-09 起第 2 張是「為什麼在乎」、回顧頁排在它後面；已發布的貼文在第 2 頁
                err.append(f"slide{i:02d}(recap): 回顧頁要放第 2 或第 3 頁")
            if mids.index(sl["current"]) == 0:
                err.append(f"slide{i:02d}(recap): 系列第 1 則沒有「前面介紹過」的內容，不用回顧頁")
            if sl["current"] != doc["concept"]:
                err.append(f"slide{i:02d}(recap): current 要是這一則（{doc['concept']}）")
        for m in series["members"]:
            if not m.get("summary"):
                err.append(f"slide{i:02d}({sl['layout']}): 系列檔成員 {m['concept']} 沒有 summary（標題下的細節）")
            elif len(m["summary"]) > P["series_summary_max_chars"]:
                err.append(f"系列檔 summary {m['concept']}: {len(m['summary'])} 字，超過 {P['series_summary_max_chars']}（回顧頁要放得下 4 列）")
            else:
                for old_, new_ in terms.items():
                    if old_ in m["summary"]:
                        err.append(f"系列檔 summary {m['concept']}: 用語 {old_!r} 應寫成 {new_!r}（config/terms.yaml）")
    # 系列第 2 則以後：第 2 頁要有回顧頁（人的規定，2026-10-25）；系列檔沒有 summary 的舊系列不要求
    # 系列檔 front matter 寫 `recap: false` 時不要求（人 2026-12-13 always-on 決定：每則零前情提要、第 2 張直接給懶人清單）
    mids_ = [m["concept"] for m in series.get("members", [])]
    if (series.get("recap", True) is not False and doc["concept"] in mids_ and mids_.index(doc["concept"]) > 0
            and all(m.get("summary") for m in series["members"])):
        if not any(s["layout"] == "recap" for s in doc["slides"][1:3]):
            err.append("系列第 2 則以後，第 2 或第 3 頁要是回顧頁（layout: recap）：前面介紹過什麼、這一則要講什麼")
    # 系列標籤與標題一致（由渲染引擎從 wiki 填入；這裡確認 series_map 的 current 存在）
    cur = [s.get("current") for s in doc["slides"] if s["layout"] == "series_map"]
    if cur and not series.get("standalone") and cur[0] not in [m["concept"] for m in series["members"]]:
        err.append(f"系列地圖 current={cur[0]} 不在系列成員內")
    # 獨立貼文的延伸閱讀：每個觀念都要是某個系列的成員（標題才找得到），而且已發布（不列還沒發的貼文）
    if series.get("standalone"):
        known = {}
        for sid in W.series_ids():
            t = yaml.safe_load(re.match(r"^---\n(.*?)\n---", W.series_file(sid).read_text(encoding="utf-8"), re.S).group(1))
            for m in t.get("members", []):
                known[m["concept"]] = m["planned_title"]
        for sl in doc["slides"]:
            if sl["layout"] != "series_map":
                continue
            if not sl.get("items"):
                err.append("獨立貼文的延伸閱讀（series_map）要有 items（已發布的相關貼文的觀念 id）")
            if sl.get("current"):
                err.append("獨立貼文的延伸閱讀不用 current（沒有「你正在看這則」）")
            for cid in sl.get("items", []):
                if cid not in known:
                    err.append(f"延伸閱讀 items 的 {cid} 不是任何系列的成員")
                elif not W.published_formats(cid):
                    err.append(f"延伸閱讀 items 的 {cid} 還沒發布")

    print(f"== 程式 A {doc['concept']}: {'FAIL' if err else 'PASS'}（ERROR {len(err)}，HINT {len(hint)}）")
    for e in err:
        print("  ERROR", e)
    for h in hint:
        print("  HINT ", h)
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

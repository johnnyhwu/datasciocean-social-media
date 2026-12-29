"""publish_reel.py（IG Reels＋Threads Video 外掛發布）的回歸測試。全部用假的 transport 與假的暫存託管，**不連網、不發文、不動 gh**。

涵蓋：dry-run 完整印出 IG caption／IG 第一則留言／Threads 全文且不送任何請求；--confirm 依序發 Reel → 留言 → Threads Video → 回覆、
寫發布紀錄並清理暫存；留言文案的優先順序（ig_comment_text ＞ long_video_url ＞ threads_reply_text）與 UTM；
「故意做壞」：留言 API 缺權限時 Reel 仍算成功並記 warning、已發布過不重發、送錯 MP4 會警告、錯誤訊息不含 token、
--backfill-ig-comment 已留過不重留、帳號底下已有同樣留言不重留、dry-run 不送 POST。
用法（repo 根目錄）：uv run python tests/test_publish_reel.py
"""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/make-social-post/scripts"))

import ig_api  # noqa: E402
import publish_reel as P  # noqa: E402
import threads_api  # noqa: E402

IG_TOKEN = "IGAAsecretREELtoken123"
TH_TOKEN = "THAAsecretREELtoken456"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  {detail}"))
    if not ok:
        FAILS.append(name)


class FakeIG:
    """假的 graph.instagram.com：Reel 容器、發佈、permalink、留言（可設定留言失敗）、列留言。"""
    def __init__(self, comment_error=None, existing_comments=None, media_error=None, publish_error=None, info_ok=True):
        self.calls = []
        self.media_error, self.publish_error, self.info_ok = media_error, publish_error, info_ok
        self.comment_error = comment_error
        self.existing = list(existing_comments or [])

    def __call__(self, method, url, params):
        self.calls.append((method, url, dict(params)))
        path = url.split("/v25.0/", 1)[-1]
        if method == "POST" and path.endswith("/media"):
            if self.media_error:
                return self.media_error
            return 200, {"id": "RC1"}
        if method == "POST" and path.endswith("/media_publish"):
            if self.publish_error:
                return self.publish_error
            return 200, {"id": "REEL1"}
        if method == "POST" and path.endswith("/comments"):
            if self.comment_error:
                return self.comment_error
            return 200, {"id": "CMT1"}
        if method == "GET" and path.endswith("/comments"):
            return 200, {"data": self.existing}
        if path == "RC1":
            return 200, {"status_code": "FINISHED"}
        if path == "REEL1" and self.info_ok:
            return 200, {"permalink": "https://www.instagram.com/reel/FAKE/", "timestamp": "2026-12-12T01:00:00+0000"}
        return 404, {"error": {"message": f"unexpected {method} {path}", "code": 100}}

    def posts(self):
        return [c for c in self.calls if c[0] == "POST"]


class FakeTH:
    def __init__(self):
        self.calls, self.n = [], 0

    def __call__(self, method, url, params):
        self.calls.append((method, url, dict(params)))
        path = url.split("/v1.0/", 1)[-1]
        if method == "POST" and path.endswith("/threads"):
            self.n += 1
            return 200, {"id": f"TC{self.n}"}
        if method == "POST" and path.endswith("/threads_publish"):
            return 200, {"id": "TV1" if params["creation_id"] == "TC1" else "TR1"}
        if path.startswith("TC"):
            return 200, {"status": "FINISHED"}
        if path == "TV1":
            return 200, {"permalink": "https://www.threads.com/@x/post/FAKE", "timestamp": "2026-12-12T01:02:00+0000"}
        return 404, {"error": {"message": f"unexpected {method} {path}", "code": 100}}


class Env:
    """把 publish_reel 的外部依賴換成假的；每個情境一份乾淨的紀錄檔。"""
    def __init__(self, tmp: Path, ig: FakeIG | None = None, th: FakeTH | None = None):
        self.tmp, self.ig, self.th = tmp, ig or FakeIG(), th or FakeTH()
        self.staged, self.cleaned = [], []
        (tmp / "state").mkdir(exist_ok=True)
        P.IG_LOG = tmp / "state" / "ig-publish-log.jsonl"
        P.THREADS_LOG = tmp / "state" / "threads-publish-log.jsonl"
        for f in (P.IG_LOG, P.THREADS_LOG):
            if f.exists():
                f.unlink()
        P.pc.load_env = lambda *a, **k: {"IG_ACCESS_TOKEN": IG_TOKEN, "IG_USER_ID": "17841",
                                         "THREADS_ACCESS_TOKEN": TH_TOKEN, "THREADS_USER_ID": "222"}
        P.pc.ensure_token_fresh = lambda *a, **k: []
        P.make_ig_client = lambda env: ig_api.IGClient(env["IG_ACCESS_TOKEN"], env["IG_USER_ID"], transport=self.ig, sleep=lambda s: None)
        P.make_threads_client = lambda env: threads_api.ThreadsClient(env["THREADS_ACCESS_TOKEN"], env.get("THREADS_USER_ID"),
                                                                      transport=self.th, sleep=lambda s: None)
        P.stage_mp4 = lambda mp4, repo, tag: (self.staged.append(tag), f"https://github.com/{repo}/releases/download/{tag}/{mp4.name}")[1]
        P.cleanup_stage = lambda repo, tag: (self.cleaned.append(tag), None)[1]

    def run(self, *args) -> tuple[int, dict, str]:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = P.main(list(args))
        out = buf.getvalue()
        try:
            return code, json.loads(out), out
        except json.JSONDecodeError:
            return code, {}, out


def handoff(tmp: Path, mp4_name="short-social.mp4", **over) -> Path:
    vdir = tmp / "video-repo" / "videos" / "v009-demo" / "short"
    vdir.mkdir(parents=True, exist_ok=True)
    out = tmp / "video-repo" / "out" / "v009-demo" / "short"
    out.mkdir(parents=True, exist_ok=True)
    (out / mp4_name).write_bytes(b"\x00" * 2048)
    data = {
        "schema_version": 1,
        "video_id": "v009-demo",
        "mp4_path": f"out/v009-demo/short/{mp4_name}",
        "duration_sec": 52.0,
        "ig_caption": "IG Reels 說明，延伸閱讀 https://datasciocean.com/paper-intro/demo/#tldr 。",
        "threads_text": "Threads 主文 https://datasciocean.com/paper-intro/demo/",
        "threads_reply_text": "完整動畫解說：\nhttps://youtu.be/FAKEID",
    }
    data.update(over)
    for k in [k for k, v in data.items() if v is None]:
        del data[k]
    p = vdir / "handoff.json"
    p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return p


def main():
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)

        # ---- 留言文案的優先順序 ----
        check("留言：ig_comment_text 優先", P.build_ig_comment({"ig_comment_text": "A", "long_video_url": "u", "threads_reply_text": "B"}) == "A")
        check("留言：沒有 ig_comment_text 用 long_video_url 組",
              P.build_ig_comment({"long_video_url": "https://youtu.be/X", "threads_reply_text": "B"}) == f"{P.DEFAULT_COMMENT_PREFIX}\nhttps://youtu.be/X")
        check("留言：最後退回 threads_reply_text", P.build_ig_comment({"threads_reply_text": "B"}) == "B")
        check("留言：都沒有就是空字串", P.build_ig_comment({}) == "")

        # ---- dry-run：完整輸出、不送請求、不碰暫存 ----
        e = Env(tmp)
        h = handoff(tmp, ig_comment_text="完整動畫看這裡 https://datasciocean.com/paper-intro/demo/")
        code, out, raw = e.run("--handoff", str(h))
        check("dry-run 結束碼 0", code == 0, raw)
        check("dry-run 不送任何 API 請求", e.ig.calls == [] and e.th.calls == [])
        check("dry-run 不上傳暫存", e.staged == [])
        check("dry-run 印出完整 IG caption（附 UTM、保留 #fragment 在最後）",
              out.get("ig_caption", "").startswith("IG Reels 說明")
              and "utm_source=instagram&utm_medium=reel_caption&utm_campaign=v009-demo#tldr" in out.get("ig_caption", ""), out.get("ig_caption"))
        check("dry-run 印出完整 IG 留言（附 UTM）",
              out.get("ig_comment_text", "").startswith("完整動畫看這裡") and "utm_medium=reply" in out.get("ig_comment_text", ""), out.get("ig_comment_text"))
        check("dry-run 印出完整 Threads 主文與回覆",
              "utm_source=threads&utm_medium=post" in (out.get("threads_text") or "") and out.get("threads_reply_text", "").endswith("https://youtu.be/FAKEID"))
        check("dry-run 沒有截斷用的 preview 欄位", not any(k.endswith("_preview") for k in out))
        check("dry-run 輸出不含 token", IG_TOKEN not in raw and TH_TOKEN not in raw)

        # ---- 故意做壞：送錯 MP4、缺 caption ----
        e = Env(tmp)
        code, out, _ = e.run("--handoff", str(handoff(tmp, mp4_name="short-yt.mp4")))
        check("送 short-yt.mp4 會警告（契約 2）", any("short-social.mp4" in w for w in out.get("warnings", [])))
        e = Env(tmp)
        code, out, _ = e.run("--handoff", str(handoff(tmp, ig_caption=None)))
        check("缺 ig_caption 擋下、結束碼 1", code == 1 and any("ig_caption" in p for p in out.get("problems", [])))
        e = Env(tmp)
        code, out, _ = e.run("--handoff", str(handoff(tmp, threads_reply_text=None)), "--platform", "ig")
        check("沒有任何留言來源只警告、不擋", code == 0 and any("不會留第一則留言" in w for w in out.get("warnings", [])))

        # ---- --confirm：Reel → 留言 → Threads Video → 回覆 ----
        e = Env(tmp)
        h = handoff(tmp, long_video_url="https://youtu.be/LONG")
        code, out, raw = e.run("--handoff", str(h), "--confirm")
        check("confirm 結束碼 0", code == 0, raw)
        ig_posts = e.ig.posts()
        check("IG：建 REELS 容器、發佈、留言，依序", [c[1].rsplit("/", 1)[-1] for c in ig_posts] == ["media", "media_publish", "comments"],
              [c[1] for c in ig_posts])
        check("IG 容器是 REELS 且帶暫存網址", ig_posts[0][2].get("media_type") == "REELS" and ig_posts[0][2]["video_url"].endswith("short-social.mp4"))
        check("IG 留言打在剛發的 Reel 上、文案由 long_video_url 組",
              ig_posts[2][1].endswith("/REEL1/comments") and ig_posts[2][2]["message"] == f"{P.DEFAULT_COMMENT_PREFIX}\nhttps://youtu.be/LONG")
        th_posts = [c for c in e.th.calls if c[0] == "POST"]
        check("Threads：VIDEO 貼文＋TEXT 回覆", th_posts[0][2].get("media_type") == "VIDEO" and th_posts[2][2].get("media_type") == "TEXT"
              and th_posts[2][2].get("reply_to_id") == "TV1")
        ig_rec = json.loads(P.IG_LOG.read_text(encoding="utf-8").splitlines()[-1])
        th_rec = json.loads(P.THREADS_LOG.read_text(encoding="utf-8").splitlines()[-1])
        check("IG 紀錄：kind reel、permalink、comment_id", ig_rec.get("kind") == "reel" and ig_rec.get("permalink", "").endswith("/FAKE/")
              and ig_rec.get("comment_id") == "CMT1")
        check("Threads 紀錄：kind short_video、reply_id", th_rec.get("kind") == "short_video" and th_rec.get("reply_id") == "TR1")
        check("暫存上傳一次、清理一次", len(e.staged) == 1 and e.cleaned == e.staged)
        check("confirm 輸出不含 token", IG_TOKEN not in raw and TH_TOKEN not in raw)

        # ---- 已發布過：同一份紀錄檔再跑一次，不重發 ----
        e.ig.calls.clear()
        e.th.calls.clear()
        code, out, _ = e.run("--handoff", str(h), "--confirm")
        check("已發布過的 Reel 與 Threads Video 擋下", code == 1 and len(out.get("problems", [])) == 2 and e.ig.calls == [] and e.th.calls == [])

        # ---- 故意做壞：留言 API 缺權限 → Reel 仍成功、warning、紀錄 comment_error ----
        perm_err = (403, {"error": {"message": f"Application does not have permission (token {IG_TOKEN})", "code": 10}})
        e = Env(tmp, ig=FakeIG(comment_error=perm_err))
        code, out, raw = e.run("--handoff", str(handoff(tmp)), "--confirm")
        check("留言失敗時 Reel 與 Threads 仍完成", code == 0 and "ig" in out.get("published", {}) and "threads" in out.get("published", {}), raw)
        check("留言失敗記 warning 並提示權限與補留言", any("instagram_business_manage_comments" in w and "--backfill-ig-comment" in w for w in out.get("warnings", [])))
        rec = json.loads(P.IG_LOG.read_text(encoding="utf-8").splitlines()[-1])
        check("紀錄有 comment_error、沒有 comment_id", rec.get("comment_error") and not rec.get("comment_id"))
        check("錯誤訊息不含 token", IG_TOKEN not in raw and IG_TOKEN not in P.IG_LOG.read_text(encoding="utf-8"))

        # ---- --no-ig-comment ----
        e = Env(tmp)
        code, out, _ = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", "--no-ig-comment", "--confirm")
        check("--no-ig-comment 不送留言", code == 0 and not any(c[1].endswith("/comments") for c in e.ig.calls))

        # ---- --trial：試用 Reel（2026-12-29） ----
        last = lambda: json.loads(P.IG_LOG.read_text(encoding="utf-8").splitlines()[-1])
        e = Env(tmp)
        code, out, raw = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", "--confirm")
        p = e.ig.posts()[0][2]
        check("沒加 --trial：請求和以前一樣（share_to_feed、沒有 trial_params），紀錄與輸出沒有 trial",
              code == 0 and p.get("share_to_feed") == "true" and "trial_params" not in p and "trial" not in last() and "ig_trial" not in raw, p)
        e = Env(tmp)
        code, out, raw = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", "--trial")
        check("--trial dry-run：預設 SS_PERFORMANCE、說明會自動轉正、不送請求",
              code == 0 and out.get("ig_trial") == "SS_PERFORMANCE" and "自動轉成一般 Reel" in out.get("ig_trial_note", "") and e.ig.calls == [] and e.staged == [], raw)
        for args, want in ((["--trial"], "SS_PERFORMANCE"), (["--trial", "MANUAL"], "MANUAL")):
            e = Env(tmp)
            code, out, raw = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", *args, "--confirm")
            p = e.ig.posts()[0][2]
            check(f"--trial {want} --confirm：trial_params 是 JSON 字串、media_type 是 REELS、不送 share_to_feed、紀錄寫 trial",
                  code == 0 and json.loads(p["trial_params"]) == {"graduation_strategy": want} and p["media_type"] == "REELS" and "share_to_feed" not in p
                  and last().get("trial") == want and last().get("kind") == "reel" and e.th.calls == [], (p, raw))
        for args, why in ((["--trial"], "沒寫 --platform ig（會同時公開發到 Threads）"), (["--platform", "threads", "--trial"], "--platform threads"),
                          (["--platform", "ig", "--trial", "AUTO"], "不存在的轉正方式"), (["--platform", "ig", "--trial", "--backfill-ig-comment"], "和補留言一起用")):
            e = Env(tmp)
            try:
                with contextlib.redirect_stderr(io.StringIO()):
                    e.run("--handoff", str(handoff(tmp)), *args, "--confirm")
                blocked = False
            except SystemExit as x:
                blocked = x.code == 2
            check(f"抓得到：--trial {why} → 擋下、沒有任何請求", blocked and e.ig.calls == [] and e.th.calls == [] and e.staged == [])
        e = Env(tmp, ig=FakeIG(media_error=(400, {"error": {"message": f"Invalid parameter {IG_TOKEN}", "code": 100}})))
        code, out, raw = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", "--trial", "--confirm")
        check("抓得到：平台拒絕試用 Reel → 結束碼 1、說明沒有發出、不改發一般 Reel、清掉暫存、不寫紀錄、不含 token",
              code == 1 and "沒有發出" in out.get("error", "") and len(e.ig.posts()) == 1 and e.cleaned == e.staged and len(e.staged) == 1 and not P.IG_LOG.exists() and IG_TOKEN not in raw, raw)
        e = Env(tmp, ig=FakeIG(publish_error=(500, {"error": {"message": "x", "code": 2}})))
        code, out, raw = e.run("--handoff", str(handoff(tmp)), "--platform", "ig", "--trial", "--confirm")
        check("抓得到：發佈那一步失敗 → 說明不確定有沒有發出、不重試", code == 1 and "不能確定" in out.get("error", "")
              and len([c for c in e.ig.posts() if c[1].endswith("/media_publish")]) == 1, raw)
        try:
            ig_api.IGClient(IG_TOKEN, "1", transport=e.ig).create_reel_container("https://x/y.mp4", trial_strategy="AUTO"); caught = False
        except ig_api.IGError:
            caught = True
        check("抓得到：create_reel_container 的 trial_strategy 打錯 → 送出前就擋", caught)
        e = Env(tmp, ig=FakeIG(info_ok=False))
        h = handoff(tmp)
        e.run("--handoff", str(h), "--platform", "ig", "--trial", "--confirm")
        n = len(e.ig.posts())
        code, out, _ = e.run("--handoff", str(h), "--platform", "ig", "--confirm")
        check("抓得到：發出後讀不到網址的 Reel，再跑一次也不重發", last().get("permalink") == "" and code == 1 and len(e.ig.posts()) == n and any("已發布過" in p for p in out.get("problems", [])), out)

        # ---- --backfill-ig-comment ----
        e = Env(tmp)
        h = handoff(tmp)
        code, out, _ = e.run("--handoff", str(h), "--backfill-ig-comment")
        check("補留言：沒有 Reel 紀錄就擋", code == 1 and any("找不到" in p for p in out.get("problems", [])))
        P.IG_LOG.write_text(json.dumps({"kind": "reel", "video_id": "v009-demo", "media_id": "REEL1",
                                        "permalink": "https://www.instagram.com/reel/FAKE/"}) + "\n", encoding="utf-8")
        code, out, raw = e.run("--handoff", str(h), "--backfill-ig-comment")
        check("補留言 dry-run：印出完整留言、不送 POST", code == 0 and out.get("ig_comment_text") == "完整動畫解說：\nhttps://youtu.be/FAKEID"
              and e.ig.posts() == [], raw)
        code, out, raw = e.run("--handoff", str(h), "--backfill-ig-comment", "--confirm")
        check("補留言 confirm：留在既有 Reel、寫 reel_comment 紀錄", code == 0 and e.ig.posts()[-1][1].endswith("/REEL1/comments")
              and json.loads(P.IG_LOG.read_text(encoding="utf-8").splitlines()[-1]).get("kind") == "reel_comment", raw)
        n = len(e.ig.posts())
        code, out, _ = e.run("--handoff", str(h), "--backfill-ig-comment", "--confirm")
        check("補留言：已留過不重留", code == 1 and len(e.ig.posts()) == n and any("已留過" in p for p in out.get("problems", [])))

        e = Env(tmp, ig=FakeIG(existing_comments=[{"id": "OLD1", "text": "完整動畫解說：\nhttps://youtu.be/FAKEID"}]))
        P.IG_LOG.write_text(json.dumps({"kind": "reel", "video_id": "v009-demo", "media_id": "REEL1",
                                        "permalink": "https://www.instagram.com/reel/FAKE/"}) + "\n", encoding="utf-8")
        code, out, _ = e.run("--handoff", str(h), "--backfill-ig-comment", "--confirm")
        check("補留言：帳號底下已有相同留言不重留", code == 1 and e.ig.posts() == [] and any("OLD1" in p for p in out.get("problems", [])))

    print(f"\n{'全部通過' if not FAILS else f'{len(FAILS)} 項失敗'}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

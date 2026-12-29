"""Threads 官方 API 的最小客戶端（Meta 官方，host: graph.threads.net 或 graph.threads.com）。

沿用 ig_api.IGClient 的底層（重試只限暫時性錯誤、token 清除、transport 可注入）；只換主機、端點與 token 續期方式。
文件依據：references/threads-publish.md（官方文件的整理與還沒驗證的事項）。
"""
from __future__ import annotations

import os
import re
import time
from urllib.parse import urlsplit

import ig_api
from ig_api import IGError, scrub

API_HOST = os.environ.get("THREADS_API_HOST", "https://graph.threads.net")
API_VERSION = os.environ.get("THREADS_API_VERSION", "v1.0")

INITIAL_WAIT_S = 30        # 官方：建好 container 後平均約等 30 秒再發佈
POLL_INTERVAL_S = 10
POLL_MAX_ATTEMPTS = 12
TEXT_MAX = 500
CAROUSEL_MIN, CAROUSEL_MAX = 2, 20     # 官方：Threads 輪播 2～20 個子項
TOPIC_TAG_MAX = 50                     # 官方：topic_tag 1～50 字元，不可含「.」「&」；每則貼文只有 1 個
_URL = re.compile(r"https?://\S+")
LINK_HOSTS = ("datasciocean.com", "www.datasciocean.com")      # 連結卡只導回自己的 blog（契約 6 的 UTM 只加在這個網域）
CROSSRESHARE_SCOPE = "threads_share_to_instagram"          # 官方：把 Threads 貼文跨發成 IG 限時動態要另外授予的權限
_BARE_SITE = re.compile(r"datasciocean\.com", re.IGNORECASE)
_INLINE_TAG = re.compile(r"(?<![\w#])#([^\s.&@!?,;:#]+)")


def topic_tag_problems(tag) -> list[str]:
    """topic_tag 的格式問題（空 = 通過）。None 代表沒有要放標籤。「.」「&」與長度是官方限制；其餘是我們的規則（只放 1 個、不寫 #）。"""
    if tag is None:
        return []
    if not isinstance(tag, str):
        return [f"topic_tag 要是一個字串（每則最多 1 個標籤），目前是 {type(tag).__name__}"]
    if not tag.strip():
        return ["topic_tag 是空的：不放標籤就不要寫這個欄位"]
    out = []
    if tag != tag.strip() or re.search(r"[\t\r\n]", tag):
        out.append(f"topic_tag {tag!r} 前後有空白或含換行")
    if len(tag) > TOPIC_TAG_MAX:
        out.append(f"topic_tag {len(tag)} 字，超過 {TOPIC_TAG_MAX}")
    bad = [c for c in ".&" if c in tag]
    if bad:
        out.append(f"topic_tag {tag!r} 含官方不允許的字元 {' '.join(bad)}")
    if "#" in tag:
        out.append(f"topic_tag {tag!r} 不要寫 #（欄位值就是標籤本身）")
    if re.search(r"[,，、;；]", tag):
        out.append(f"topic_tag {tag!r} 看起來是多個標籤：每則只能選 1 個")
    return out


def inline_tags(text: str) -> list[str]:
    """正文裡會被平台自動當成標籤的 #字詞（官方：第一個有效的會變成該則的標籤；純數字不算；網址裡的 # 不算）。"""
    return [t for t in _INLINE_TAG.findall(_URL.sub(" ", text or "")) if not t.isdigit()]


def text_len(text: str) -> int:
    """官方：500 字元上限，emoji 以 UTF-8 位元組數計。其餘字元算 1。"""
    return sum(len(ch.encode("utf-8")) if ord(ch) >= 0x1F000 else 1 for ch in text)


def link_attachment_problems(link) -> list[str]:
    """link_attachment 的格式問題（空 = 通過）。None 代表沒有要放連結。"""
    if link is None:
        return []
    if not isinstance(link, str) or re.search(r"\s", link):
        return [f"link_attachment 要是一個沒有空白的網址：{link!r}"]
    u = urlsplit(link)
    if u.scheme not in ("http", "https") or not u.netloc:
        return [f"link_attachment 要是完整的 http(s) 網址：{link!r}"]
    return []


def link_post_of(threads: dict) -> dict | None:
    """spec 的 threads.link_post → {text, link, …}；沒寫 link 就用最後一則回覆的文章連結。沒有 link_post 回傳 None。"""
    lp = threads.get("link_post")
    if lp is None:
        return None
    if not isinstance(lp, dict):
        return {"text": "", "link": None}
    return {**lp, "text": lp.get("text") or "", "link": lp.get("link") or (threads.get("last") or {}).get("link")}


def link_post_problems(threads: dict, overlap_max: float) -> list[str]:
    """第二波「原生文字＋連結卡」（spec 的 threads.link_post）的格式問題；程式 A 與發布 dry-run 共用。"""
    lp = link_post_of(threads)
    if lp is None:
        return []
    text, link, out = lp["text"], lp["link"], []
    if not isinstance(text, str) or not text.strip():
        return ["link_post 沒有文字"]
    if text_len(text) > TEXT_MAX:
        out.append(f"link_post {text_len(text)} 字，超過 {TEXT_MAX}")
    if _URL.search(text) or _BARE_SITE.search(text):
        out.append("link_post 的文字不能放網址：連結只放連結卡，否則點擊會分散到沒有 UTM 的網址")
    if inline_tags(text):
        out.append(f"link_post 的文字有 #{inline_tags(text)[0]}，平台會自動當成標籤；把 # 拿掉")
    if lp.get("topic_tag") is not None:
        out.append("link_post 不放 topic_tag（E3 只改「連結放哪裡」一個分發變數）")
    if not link:
        out.append("link_post 沒有連結：寫 link，或讓 threads.last 有 link")
    else:
        bad = link_attachment_problems(link)
        u = urlsplit(link) if not bad else None
        if u and (u.scheme != "https" or u.netloc.lower() not in LINK_HOSTS or not u.path.strip("/")):
            bad = [f"link_post 的連結要是 https://datasciocean.com/ 的文章頁：{link!r}"]
        elif u and "utm_" in u.query.lower():
            bad = ["link_post 的連結不要自己寫 UTM，發布程式會加"]
        out += bad
    grams = lambda s: {s[i:i + 2] for i in range(len(s) - 1)}
    flat = lambda s: re.sub(r"\s+", "", s)
    mine = grams(flat(text))
    body = grams(flat((threads.get("body") or {}).get("text") or ""))
    if mine and len(mine & body) / len(mine) > overlap_max:
        out.append(f"link_post 和輪播正文的重疊率 {len(mine & body) / len(mine):.0%}，超過 {overlap_max:.0%}：要換一個角度寫，不是重貼正文")
    return out


class ThreadsClient(ig_api.IGClient):
    def __init__(self, token: str, user_id: str | None = None, version: str = API_VERSION, host: str = API_HOST,
                 transport=ig_api.default_transport, sleep=time.sleep):
        super().__init__(token, user_id, version=version, host=host, transport=transport, sleep=sleep)

    def _uid(self) -> str:
        return self.user_id or "me"

    def me(self) -> dict:
        return self._call("GET", "me", {"fields": "id,username"})

    def publishing_limit(self) -> dict:
        """端點與欄位官方頁沒有寫清楚（還沒驗證）；失敗時呼叫端要容錯。"""
        return self._call("GET", f"{self._uid()}/threads_publishing_limit",
                          {"fields": "quota_usage,config,reply_quota_usage,reply_config"})

    def create_post(self, media_type: str, text: str | None = None, image_url: str | None = None,
                    video_url: str | None = None,
                    link_attachment: str | None = None, reply_to_id: str | None = None,
                    children: list[str] | None = None, carousel_item: bool = False,
                    topic_tag: str | None = None, crossreshare_to_ig: bool = False) -> str:
        """crossreshare_to_ig（預設 False）：發佈時同時把這則分享成已連結 IG 帳號的限時動態；成敗在 publish_full() 的回應裡。"""
        bad = topic_tag_problems(topic_tag)
        if crossreshare_to_ig and (carousel_item or reply_to_id):      # 官方沒寫回覆能不能跨發；我們只跨發貼文本體
            bad.append("crossreshare_to_ig 只能放在貼文本體，不能放在輪播子項或回覆")
        if topic_tag is not None and carousel_item:
            bad.append("topic_tag 只能放在貼文本體，不能放在輪播子項")
        if link_attachment is not None:
            bad += link_attachment_problems(link_attachment)
            if media_type != "TEXT" or carousel_item:      # 官方：只限純文字貼文；不默默丟掉，免得發出去才發現沒有連結
                bad.append(f"link_attachment 只能放在純文字（TEXT）貼文，目前是 {media_type}")
        if bad:                                            # 送出前就擋，不靠平台報錯（它可能默默丟棄）
            raise IGError("；".join(bad))
        p: dict = {"media_type": media_type}
        if text:
            p["text"] = text
        if image_url:
            p["image_url"] = image_url
        if video_url:
            p["video_url"] = video_url
        if carousel_item:                                  # 輪播的子項：只放圖，不發佈，也不放文字
            p["is_carousel_item"] = "true"
        if children:                                       # 輪播本體：media_type=CAROUSEL，children 是子項 container id
            p["children"] = ",".join(children)
        if link_attachment:
            p["link_attachment"] = link_attachment
        if reply_to_id:
            p["reply_to_id"] = reply_to_id
        if topic_tag:
            p["topic_tag"] = topic_tag
        if crossreshare_to_ig:                             # 沒開就完全不送這個欄位，請求和以前相同
            p["crossreshare_to_ig"] = "true"
        return self._call("POST", f"{self._uid()}/threads", p)["id"]

    def container_status(self, container_id: str) -> str:
        return self._call("GET", container_id, {"fields": "status,error_message"}).get("status", "")

    def wait_ready(self, container_id: str, initial_wait: int = INITIAL_WAIT_S, interval: int = POLL_INTERVAL_S,
                   max_attempts: int = POLL_MAX_ATTEMPTS) -> str:
        """先等官方建議的約 30 秒，再輪詢 status。狀態值官方沒列全：FINISHED／PUBLISHED 視為好了，ERROR／EXPIRED 失敗，其餘繼續等。"""
        self.sleep(initial_wait)
        for i in range(1, max_attempts + 1):
            st = self.container_status(container_id)
            if st in ("FINISHED", "PUBLISHED"):
                return st
            if st in ("ERROR", "EXPIRED"):
                raise IGError(f"container {container_id} 狀態 {st}")
            if i < max_attempts:
                self.sleep(interval)
        raise IGError(f"container {container_id} 在 {max_attempts} 次查詢內沒有完成（最後狀態 {st!r}）")

    def publish_full(self, container_id: str) -> dict:
        """發佈並回傳整個回應：id，跨發時另有 crossreshare_to_ig_status（SUCCESS／FAILED；官方：FAILED 時 Threads 貼文仍在）。"""
        return self._call("POST", f"{self._uid()}/threads_publish", {"creation_id": container_id}, retry=False)

    def publish(self, container_id: str) -> str:
        return self.publish_full(container_id)["id"]

    def media_info(self, media_id: str) -> dict:
        return self._call("GET", media_id, {"fields": "permalink,timestamp"})

    def media_topic_tag(self, media_id: str) -> str | None:
        """貼文實際帶的標籤；官方：沒有標籤時回應裡不會有這個欄位。"""
        return self._call("GET", media_id, {"fields": "id,topic_tag"}).get("topic_tag") or None

    def media_link(self, media_id: str) -> str | None:
        """貼文實際帶的連結卡網址（2026-12-27 唯讀實測可用）；沒有連結卡時回應裡沒有這個欄位。"""
        return self._call("GET", media_id, {"fields": "id,link_attachment_url"}).get("link_attachment_url") or None

    def delete(self, media_id: str) -> dict:
        """DELETE /{threads-media-id}；需要 threads_delete 權限，每天 100 次。"""
        return self._call("DELETE", media_id, {}, retry=False)

    # ---- token ----
    def debug_token(self) -> dict:
        """GET /debug_token：查 token 實際被授予的權限（scopes）、是否有效、到期時間（unixtime）。
        官方：access_token 要是「同一個 App 的 Threads tester 的 user token」，用同一顆 token 檢查自己即可。"""
        body = self._call("GET", "debug_token", {"input_token": self.token})
        return body.get("data", body)

    def refresh_token(self) -> dict:
        """GET /refresh_access_token?grant_type=th_refresh_token；token 存在滿 24 小時、未過期才能 refresh。"""
        status, body = self.transport("GET", f"{self.host}/refresh_access_token",
                                      {"grant_type": "th_refresh_token", "access_token": self.token})
        if status >= 400 or "error" in body:
            e = body.get("error", {})
            raise IGError(scrub(f"refresh 失敗：HTTP {status}｜{e.get('message', '')}", self.token), code=e.get("code"), http=status)
        return body

    def exchange_token(self, app_secret: str) -> dict:
        """短效（1 小時）token 換成長效（60 天）token；需要 app secret，只在本機執行。"""
        status, body = self.transport("GET", f"{self.host}/access_token",
                                      {"grant_type": "th_exchange_token", "client_secret": app_secret, "access_token": self.token})
        if status >= 400 or "error" in body:
            e = body.get("error", {})
            raise IGError(scrub(f"換長效 token 失敗：HTTP {status}｜{e.get('message', '')}", self.token, app_secret), code=e.get("code"), http=status)
        return body

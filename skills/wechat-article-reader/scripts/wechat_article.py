#!/usr/bin/env python3
"""Read public WeChat Official Account articles (mp.weixin.qq.com) as clean Markdown.

No login, no token, no extra packages: Python 3.9+ standard library only.

    python3 scripts/wechat_article.py "https://mp.weixin.qq.com/s/XXXX"
    python3 scripts/wechat_article.py URL1 URL2 --max-chars 8000
    python3 scripts/wechat_article.py URL --save ~/Notes/wechat --download-images
    python3 scripts/wechat_article.py URL --json
    python3 scripts/wechat_article.py URL --meta-only --json

It only ever contacts WeChat's own article and image hosts, sends no cookie
or account, and refuses redirects to any other host.

Based on cathyzhang0905/wechat-article-reader (MIT, commit ac063ec), with
captcha/meta detection ideas adapted from Diyforfun2026/wechat-article-skill
(MIT). Local modifications by WeSkills: evidence grading, machine-readable
error codes and exit codes, cover metadata, stricter URL whitelist, gentler
retries, image-post fallback, and a --json envelope. See ../LICENSE.
"""
import argparse
import codecs
import hashlib
import os
import tempfile
import zlib
import html as htmllib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, quote, urlsplit

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

USER_AGENT = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
# A desktop UA is what makes WeChat server-render #js_content; a WeChat
# in-app or mobile UA often gets a CSR-empty body (Diyforfun2026 fast path).
# So the one captcha retry swaps to a second *desktop* UA, never mobile.
FALLBACK_AGENT = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 "
                  "(KHTML, like Gecko) Version/17.0 Safari/605.1.15")
# Captcha markers are only consulted when the page has no article body
# (see load_page), so an article *about* captchas is not misread as one.
CAPTCHA_MARKS = ("wappoc_appmsgcaptcha", "环境异常", "完成验证后即可继续访问",
                 "captcha.gtimg.com/TCaptcha.js", "请输入验证码", "verify-captcha")
CAPTCHA_RE = re.compile(r"cap_appid\s*[:=]\s*[\"']?\d{6,}")
RATE_MARKS = ("访问过于频繁", "访问频繁，请稍后再试")
ARTICLE_HOST = "mp.weixin.qq.com"
IMAGE_HOST_ENDINGS = (".qpic.cn", ".qlogo.cn")
# Default per-request timeout. A timeout is NOT retried (a blocked/slow
# network rarely recovers in 2s), so the common failure returns in ~12s
# instead of the old 20s + sleep + 20s = ~42s. --timeout overrides (3-30).
TIMEOUT = 12
BEIJING = timezone(timedelta(hours=8))
MAX_PAGE_BYTES = 30 * 1024 * 1024
MAX_IMAGE_BYTES = 20 * 1024 * 1024
MAX_IMAGES_SAVED = 50
# Local cache (opt-in via --cache DIR, off by default): one JSON file per
# article, named by the hash of its canonical identity. Only successful
# body results are stored; see the cache section below read_article.
CACHE_SCHEMA = 1
CACHE_TTL_DAYS = 30
MAX_CACHE_BYTES = 16 * 1024 * 1024
# Capacity defaults for the opt-in cache; 0 means unlimited on either axis.
# After every successful store, expired entries go first, then the
# least-recently-used (file mtime, touched on CLI hits) until within limits.
CACHE_MAX_ENTRIES = 500
CACHE_MAX_MB = 200.0
CACHE_ENTRY_RE = re.compile(r"^[0-9a-f]{64}\.json$")
CACHE_ALIAS_SCHEMA = 1
MAX_ALIAS_BYTES = 64 * 1024
CACHE_ORIGINS = ("desktop-ua", "browser")
MAX_BROWSER_TEXT_CHARS = 2_000_000
BODY_ID = re.compile(r"""\bid\s*=\s*["']?js_content(?=["'\s>])""")   # the article container, however it is quoted


def is_article_host(host):
    return host == ARTICLE_HOST


def is_image_host(host):
    return host.endswith(IMAGE_HOST_ENDINGS)

# What WeChat shows instead of the article: (markers, error code, message).
BLOCK_PAGES = [
    (CAPTCHA_MARKS, "captcha_blocked",
     "WeChat is asking for a human check (\"环境异常\") on this network. The verification "
     "page is not the article; do not quote its title as the article title. Wait, use a "
     "real browser to pass the check, or ask the user to paste the article text."),
    (RATE_MARKS, "rate_limited",
     "WeChat says this network is asking too often (\"访问过于频繁\"). Stop and retry later; "
     "do not loop."),
    (("该内容已被发布者删除", "此内容已被发布者删除"), "deleted",
     "The author has deleted this article."),
    (("此内容因违规无法查看", "此内容被投诉且经审核涉嫌侵权", "该内容因违规无法查看"), "taken_down",
     "WeChat has taken this article down, so it can no longer be read."),
    (("此账号已被屏蔽", "此帐号已被屏蔽", "该公众号已被封禁", "此帐号已自主注销", "此账号已自主注销"),
     "account_blocked",
     "This account is blocked or closed, so its articles can no longer be read."),
    (("链接已过期", "临时链接已失效"), "link_expired",
     "This is a temporary preview link and it has expired. Ask for the article's permanent share link."),
    (("参数错误",), "malformed_link",
     "WeChat says the link is malformed (\"参数错误\"). Copy the full link again from the article's share menu."),
]


# What the calling agent should do next, per error code. This is the
# browser-fallback contract: the script itself never drives a browser,
# it tells the agent (machine-readably, in --json and in plain output)
# when handing the same URL to a real browser is the right next step.
NEXT_ACTIONS = {
    "captcha_blocked": "browser_fallback",   # pass the slider in a real browser
    "transport_error": "browser_fallback",   # direct fetch unreachable; browser may reach it
    "empty_body": "browser_fallback",        # CSR-empty shell; browser renders it
    "rate_limited": "wait_and_retry_later",  # do not hammer via browser either
    "deleted": "none",
    "taken_down": "none",
    "account_blocked": "none",
    "link_expired": "ask_user_for_permanent_link",
    "malformed_link": "ask_user_for_full_link",
    "invalid_url": "fix_input",
    "invalid_input": "fix_input",
}


def next_action_for(code):
    return NEXT_ACTIONS.get(code, "none")


def error_result(raw_url, code, message, evidence="FAIL"):
    return {"url": raw_url, "source": "desktop-ua", "evidence": evidence,
            "error": {"code": code, "message": message,
                      "next_action": next_action_for(code)}}


class ReadError(Exception):
    """A read failure with a machine-readable code and an evidence grade."""

    def __init__(self, message, code="read_failed", evidence="FAIL"):
        super().__init__(message)
        self.code = code
        self.evidence = evidence


# ───────────────────────── fetching ─────────────────────────

def clean_url(raw):
    """Accept what people actually paste: missing scheme, &amp;, trailing punctuation."""
    url = htmllib.unescape(raw.strip().strip("<>\"'“”‘’「」『』《》"))
    url = url.rstrip("，。；、）)】》」.,;")
    if url.startswith("//"):
        url = "https:" + url
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    if url.lower().startswith("http://"):
        url = "https://" + url[7:]
    parts = urlsplit(url)
    host = (parts.hostname or "").lower()
    if not is_article_host(host) or parts.username or parts.password or parts.port:
        raise ReadError(f"Not a WeChat article link (host is \"{host or '?'}\"). "
                        "This tool only reads links on mp.weixin.qq.com.",
                        code="invalid_url")
    if parts.path != "/s" and not parts.path.startswith("/s/"):
        raise ReadError(f"Not a WeChat article link (path is \"{parts.path or '/'}\"). "
                        "Only /s/... article links are read.",
                        code="invalid_url")
    return url


class GuardedRedirects(urllib.request.HTTPRedirectHandler):
    """Every redirect hop must stay on https and on an allowed host."""

    def __init__(self, allowed):
        self.allowed = allowed

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parts = urlsplit(newurl)
        if parts.scheme != "https" or not self.allowed((parts.hostname or "").lower()):
            raise ReadError("WeChat tried to send this request to another site; stopped for safety.",
                            code="redirect_blocked")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def http_get(url, allowed=is_article_host, referer=None, limit=MAX_PAGE_BYTES, agent=USER_AGENT,
             timeout=TIMEOUT):
    parts = urlsplit(url)
    if parts.scheme != "https" or not allowed((parts.hostname or "").lower()):
        raise ReadError("Refusing to contact a host this tool doesn't know.", code="redirect_blocked")
    headers = {"User-Agent": agent, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"}
    if referer:
        headers["Referer"] = referer
    opener = urllib.request.build_opener(GuardedRedirects(allowed))
    last = None
    for attempt in range(2):  # one retry only; WeChat rate-limits eager networks
        try:
            req = urllib.request.Request(url, headers=headers)
            with opener.open(req, timeout=timeout) as resp:
                data = resp.read(limit + 1)
                if len(data) > limit:
                    raise ReadError("The page is unexpectedly large; gave up.", code="too_large")
                if data[:2] == b"\x1f\x8b":
                    # Incremental decompression with the same cap: a small
                    # gzip body must not expand past limit in memory.
                    decomp = zlib.decompressobj(31)
                    data = decomp.decompress(data, limit + 1)
                    if len(data) > limit or decomp.unconsumed_tail:
                        raise ReadError("The page expands past the size limit; gave up.",
                                        code="too_large")
                return data, resp.geturl(), resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                raise ReadError(f"WeChat says this page doesn't exist (HTTP {e.code}). Check the link.",
                                code="http_404")
            if e.code == 429:  # explicit rate limit: never retry, never browser-hammer
                retry = e.headers.get("Retry-After") if e.headers else None
                raise ReadError("WeChat rate-limited this network (HTTP 429). Stop and "
                                "retry later; do not loop."
                                + (f" Retry-After: {retry}." if retry else ""),
                                code="rate_limited")
            if e.code == 403:  # CDN/IP-level refusal; a real browser may pass the check
                raise ReadError("WeChat refused this network (HTTP 403), usually an IP-level "
                                "human check. Use a real browser to pass it, or wait.",
                                code="captcha_blocked")
            last = f"HTTP {e.code}"
        except ReadError:
            raise
        except Exception as e:   # timeouts, DNS, resets
            last = e.__class__.__name__
            reason = getattr(e, "reason", None)
            if isinstance(e, TimeoutError) or isinstance(reason, TimeoutError) \
                    or "timed out" in str(e).lower():
                break  # timeouts are not retried: fail fast to browser fallback
        if attempt < 1:
            time.sleep(2.0)
    raise ReadError(f"Couldn't reach WeChat ({last}). Check the network connection and try again.",
                    code="transport_error")


# ───────────────────────── HTML → Markdown ─────────────────────────

VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "source", "area", "col", "embed"}
SKIPPED = {"script", "style", "noscript", "template", "iframe", "button", "select", "textarea"}
BLOCKS = {"p", "div", "section", "figure", "figcaption", "article", "header", "footer",
          "table", "dl", "dt", "dd", "center", "fieldset"}
BOLD_STYLE = re.compile(r"font-weight\s*:\s*(bold|bolder|[6-9]00)", re.I)
HIDDEN_STYLE = re.compile(r"display\s*:\s*none", re.I)
KEPT = re.compile("\x00(\\d+)\x00")


class Done(Exception):
    pass


class BodyParser(HTMLParser):
    """Turns the article container (id="js_content") into Markdown."""

    def __init__(self, container_id, with_images):
        super().__init__(convert_charrefs=True)
        self.container_id = container_id
        self.with_images = with_images
        self.stack = []        # open elements inside the container
        self.images = []
        self.links = []
        self._image_seen = set()
        self._img_n = 0
        self.result = None
        self.kept = []         # code, stored verbatim so later clean-up can't change it

    # every open element collects its own text, then hands it to its parent when it closes
    def _open(self, tag, kind, extra=None):
        self.stack.append({"tag": tag, "kind": kind, "buf": [], "extra": extra})

    def _write(self, text):
        if self.stack:
            self.stack[-1]["buf"].append(text)

    def _in(self, kind):
        return any(e["kind"] == kind for e in self.stack)

    def _keep(self, text):
        self.kept.append(text)
        return f"\x00{len(self.kept) - 1}\x00"

    def _lists(self):
        return [e for e in self.stack if e["kind"] == "list"]

    def _close_open(self, kinds, stop_kinds):
        """HTML lets <li>, <td> and <tr> end without a closing tag: close the open one first."""
        for el in reversed(self.stack):
            if el["kind"] in stop_kinds:
                return
            if el["kind"] in kinds:
                while self.stack and self._close() is not el:
                    pass
                return

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if not self.stack:
            if a.get("id") == self.container_id:
                self._open(tag, "root")
            return
        if self._in("skip"):
            if tag not in VOID:
                self._open(tag, "skip")
            return
        style = a.get("style") or ""
        if tag == "br":
            self._write("\n")
        elif tag == "hr":
            self._write("\n\n---\n\n")
        elif tag == "img":
            src = a.get("data-src") or a.get("src") or ""
            if src.startswith("//"):
                src = "https:" + src
            if src.startswith("http") and not re.search(r"[\s<>]", src):
                # Only WeChat image hosts enter the download list (deduped);
                # external images stay visible in the text but are never fetched.
                if is_image_host((urlsplit(src).hostname or "").lower()) \
                        and src not in self._image_seen:
                    self._image_seen.add(src)
                    self.images.append(src)
                if self.with_images:
                    self._img_n += 1
                    dest = src.replace("(", "%28").replace(")", "%29")
                    self._write(f"\n\n![image {self._img_n}]({dest})\n\n")
        elif tag in VOID:
            pass
        elif tag in SKIPPED or HIDDEN_STYLE.search(style):
            self._open(tag, "skip")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._open(tag, "heading", max(2, int(tag[1])))
        elif tag in ("strong", "b") or (tag in ("span", "font") and BOLD_STYLE.search(style)):
            self._open(tag, "bold")
        elif tag == "a":
            self._open(tag, "link", a.get("href") or "")
        elif tag == "blockquote":
            self._open(tag, "quote")
        elif tag == "pre":
            self._open(tag, "pre")
        elif tag == "code":
            self._open(tag, "code")
        elif tag in ("ul", "ol"):
            self._open(tag, "list", 0)
        elif tag == "li":
            self._close_open(("item",), ("list", "root"))
            self._open(tag, "item")
        elif tag == "tr":
            if self._in("nested-table"):
                self._open(tag, "nested-row")
            else:
                self._close_open(("row",), ("table", "root"))
                self._open(tag, "row", [])
        elif tag in ("td", "th"):
            if self._in("nested-table"):
                self._open(tag, "nested-cell")
            else:
                self._close_open(("cell",), ("row", "table", "root"))
                self._open(tag, "cell", tag)
        elif tag == "table":
            # Markdown has no nested tables: flatten an inner table to text
            # lines instead of emitting escaped-pipe soup into the outer cell.
            if self._in("table"):
                self._open(tag, "nested-table")
            else:
                self._open(tag, "table", {"header_done": False})
        elif tag in BLOCKS:
            self._open(tag, "block")
        else:
            self._open(tag, "inline")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1]["tag"] == tag:
            self._close()

    def handle_endtag(self, tag):
        if tag in VOID or not any(e["tag"] == tag for e in self.stack):
            return
        while self.stack:
            if self._close()["tag"] == tag:
                break

    def handle_data(self, data):
        if not self.stack or self._in("skip"):
            return
        data = data.replace("\x00", "")
        if self._in("pre"):
            self._write(data)
        else:
            self._write(re.sub(r"[ \t\r\n\f\v]+", " ", data))

    def _close(self):
        el = self.stack.pop()
        text, kind, tag = "".join(el["buf"]), el["kind"], el["tag"]
        if kind == "skip":
            out = ""
        elif kind == "heading":
            title = " ".join(text.replace("**", "").split())
            out = f"\n\n{'#' * el['extra']} {title}\n\n" if title else ""
        elif kind == "bold":
            core = text.strip()
            if core and "\n" not in core and "**" not in core and not self._in("bold") \
                    and not self._in("heading") and not self._in("pre") and not self._in("code"):
                lead = text[:len(text) - len(text.lstrip())]
                tail = text[len(text.rstrip()):]
                out = f"{lead}**{core}**{tail}"
            else:
                out = text
        elif kind == "link":
            label, href = " ".join(text.split()), el["extra"].strip()
            if href.startswith("//"):
                href = "https:" + href
            if href.startswith("http") and not re.search(r"[\s<>]", href):
                try:
                    sub = clean_url(href)
                except ReadError:
                    sub = None
                if sub and sub not in self.links:
                    self.links.append(sub)
            if href.startswith("http") and label and "![" not in text and label != href \
                    and not re.search(r"[\s<>]", href) and not self._in("pre") and not self._in("code"):
                dest = href.replace("(", "%28").replace(")", "%29")
                out = f"[{label}]({dest})"
            else:
                out = text
        elif kind == "quote":
            lines = tidy(text).split("\n")
            out = "\n\n" + "\n".join(("> " + l) if l else ">" for l in lines) + "\n\n" if text.strip() else ""
        elif kind == "pre":
            code = KEPT.sub(lambda m: self.kept[int(m.group(1))].strip("`"), text).replace("\xa0", " ").strip("\n")
            fence = "`" * max(3, max((len(run) for run in re.findall(r"`+", code)), default=0) + 1)
            out = "\n\n" + self._keep(f"{fence}\n{code}\n{fence}") + "\n\n" if code.strip() else ""
        elif kind == "code":
            core = text.strip()
            if self._in("pre") or not core or "\n" in core or "`" in core or "\x00" in core:
                out = text
            else:
                out = text.replace(core, self._keep(f"`{core}`"), 1)
        elif kind == "list":
            out = f"\n\n{text}\n\n" if not self._lists() else f"{text}\n"
        elif kind == "item":
            body = tidy(text).replace("\n", "\n  ")
            owner = next((e for e in reversed(self.stack) if e["kind"] == "list"), None)
            mark = "-"
            if owner is not None and owner["tag"] == "ol":
                owner["extra"] += 1
                mark = f"{owner['extra']}."
            out = f"\n{mark} {body}" if body else ""
        elif kind == "nested-cell":
            out = " ".join(tidy(text).split()) + "\x01"
        elif kind == "nested-row":
            cells = [c.strip() for c in text.split("\x01") if c.strip()]
            out = ("; ".join(cells) + "\n") if cells else ""
            # join marker: nested cells append with \x01 separator below
        elif kind == "nested-table":
            out = "\n" + tidy(text) + "\n" if text.strip() else ""
        elif kind == "cell":
            out = " " + " ".join(tidy(text).split()).replace("|", "\\|") + " |"
            parent = self.stack[-1] if self.stack else None
            if parent is not None and parent["kind"] == "row":
                parent["extra"].append(el["extra"])
        elif kind == "row":
            out = f"\n|{text}" if text.strip() else ""
            table = next((e for e in reversed(self.stack) if e["kind"] == "table"), None)
            if out and table is not None and not table["extra"]["header_done"]:
                table["extra"]["header_done"] = True
                cols = max(1, text.count(" |"))
                sep = "\n|" + "---|" * cols
                if "th" in (el["extra"] or []):
                    out += sep
                else:
                    # No header cells: keep every data row as data under an
                    # empty header instead of promoting row 1 to header.
                    out = "\n|" + "  |" * cols + sep + out
        elif kind == "table":
            out = f"\n\n{text.strip()}\n\n"
        elif kind == "block":
            out = f"\n\n{text}\n\n"
        else:
            out = text
        if self.stack:
            self._write(out)
        else:
            self.result = out
            raise Done()
        return el

    def finish(self):
        """For pages whose container never closes."""
        try:
            while self.stack:
                self._close()
        except Done:
            pass
        return self.result or ""

    def restore(self, text):
        """Put the code back, repeating a quote or list prefix on every line of a code block."""
        def block(m):
            prefix = m.group(1)
            return "\n".join((prefix + line) if line else prefix.rstrip() for line in self.kept[int(m.group(2))].split("\n"))
        text = re.sub("(?m)^([ >]*)\x00(\\d+)\x00$", block, text)
        return KEPT.sub(lambda m: self.kept[int(m.group(1))], text)


def tidy(text):
    text = text.replace("\xa0", " ").replace("​", "").replace("﻿", "")
    keep = []
    for line in text.split("\n"):
        bare = re.sub(r"\*\*( ?)\*\*", r"\1", line.strip())   # editors split one bold run into many spans
        bare = re.sub(r" {2,}", " ", bare)
        indent = len(line) - len(line.lstrip(" "))
        # only list items and their continuation lines are ever indented by two or more
        keep.append(" " * (indent - indent % 2) + bare if indent >= 2 and bare else bare)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()


def body_markdown(page, with_images, container_id="js_content"):
    marker = re.search(rf"""\bid\s*=\s*["']?{container_id}(?=["'\s>])""", page)
    if not marker:
        return "", [], []
    start = page.rfind("<", 0, marker.start())
    parser = BodyParser(container_id, with_images)
    try:
        parser.feed(page[start:])
        parser.close()
        text = parser.finish()
    except Done:
        text = parser.result or ""
    return parser.restore(tidy(text)), parser.images, parser.links


# ───────────────────────── metadata ─────────────────────────

def first(page, *patterns):
    for pattern in patterns:
        m = re.search(pattern, page, re.S)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return ""


def js_unescape(value):
    value = re.sub(r"\\x([0-9a-fA-F]{2})", lambda m: chr(int(m.group(1), 16)), value)
    value = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), value)
    return htmllib.unescape(value.replace("\\n", "\n").replace('\\"', '"').replace("\\'", "'"))


def _meta_tags(page):
    """All <meta> tags as dicts, any attribute order, single or double quotes."""
    tags = []
    for tag in re.findall(r"<meta\b[^>]*>", page, re.I):
        attrs = {}
        for name, dq, sq in re.findall(r"""([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""", tag):
            attrs[name.lower()] = dq or sq
        tags.append(attrs)
    return tags


def metadata(page):
    metas = _meta_tags(page)

    def meta(prop):
        for attrs in metas:
            if attrs.get("property") == prop or attrs.get("name") == prop:
                return htmllib.unescape(attrs.get("content", ""))
        return ""

    title = meta("og:title") or htmllib.unescape(re.sub(r"<[^>]+>", "", first(
        page, r"""id=["']activity-name["'][^>]*>(.*?)</h[12]>""",
        r"<title[^>]*>(.*?)</title>")))
    account = js_unescape(first(
        page, r'var nickname = htmlDecode\("([^"]*)"\)',
        r"""var nickname\s*=\s*["']([^"']+)["']""",
        r"""id=["']js_name["'][^>]*>\s*([^<]+)""",
        r"""class=["'][^"']*profile_meta_nickname[^"']*["'][^>]*>([^<]+)"""))
    stamp = first(page, r"""var ct\s*=\s*["']?(\d{9,11})""",
                  r'"create_time"\s*:\s*"?([0-9]{9,11})',
                  r'"ori_create_time"\s*:\s*"?([0-9]{9,11})',
                  r"""var publish_time\s*=\s*["']?(\d{9,11})""")
    published = ""
    if stamp:
        published = datetime.fromtimestamp(int(stamp), BEIJING).strftime("%Y-%m-%d %H:%M")
    else:
        published = first(page, r"createTime = '([^']+)'",
                          r'"create_time"\s*:\s*"([0-9]{4}-[0-9: -]+)"',
                          r"""var publish_time\s*=\s*["']([0-9]{4}-[0-9: -]+)["']""") \
            or meta("og:article:published_time")
    author = (meta("author") or meta("og:article:author") or js_unescape(first(
        page, r"""var author\s*=\s*["']([^"']+)["']""",
        r"""id=["']js_author_name["'][^>]*>\s*([^<]+)"""))).strip()
    return {
        "title": " ".join(title.split()),
        "account": account.strip(),
        "author": author,
        "cover": meta("og:image").strip(),
        "published": published.strip(),
        "description": js_unescape(meta("og:description")).strip(),
        "kind": first(page, r'var item_show_type = "?(\d+)'),
    }

KINDS = {"5": "video post", "7": "audio post", "8": "image post", "10": "short text post", "11": "repost"}


def decode_page(data, content_type=""):
    """Decode by declared charset (header, then <meta charset>), else UTF-8."""
    charset = ""
    m = re.search(r"charset=([\w.-]+)", content_type or "", re.I)
    if m:
        charset = m.group(1)
    if not charset:
        m = re.search(rb"<meta[^>]+charset=[\"']?([\w.-]+)", data[:4096], re.I)
        if m:
            charset = m.group(1).decode("ascii", "replace")
    if charset:
        try:
            codecs.lookup(charset)
            return data.decode(charset, errors="replace")
        except (LookupError, UnicodeDecodeError):
            pass
    return data.decode("utf-8-sig", errors="replace")


def load_page(url, agent, timeout=TIMEOUT):
    data, final_url, ctype = http_get(url, agent=agent, timeout=timeout)
    page = decode_page(data, ctype)
    # only look for "blocked" wording when there is no article on the page
    probe = final_url if BODY_ID.search(page) else final_url + page[:200000]
    return page, probe, final_url


def _is_captcha(probe):
    return any(mark in probe for mark in CAPTCHA_MARKS) or bool(CAPTCHA_RE.search(probe))


def parse_page(page, url, with_images=False, meta_only=False, final_url=None):
    """Parse one fetched page. Split from fetching so it is offline-testable.

    Evidence: PASS = full article body; PARTIAL = paid preview, caption-only
    post, image post, or meta-only. Raises ReadError (FAIL/UNKNOWN) instead
    of ever returning a verification/block page as if it were the article.
    """
    probe = url if BODY_ID.search(page) else url + page[:200000]
    if _is_captcha(probe):
        raise ReadError(BLOCK_PAGES[0][2], code="captcha_blocked")
    for needles, code, message in BLOCK_PAGES[1:]:
        if any(n in probe for n in needles):
            raise ReadError(message, code=code)
    info = metadata(page)
    identities = extract_page_identities(page, url, final_url)
    if meta_only:
        if not info["title"]:
            raise ReadError("No article metadata on this page; it may not be an article.",
                            code="empty_body", evidence="UNKNOWN")
        info.update(url=url, text="", images=[], links=[], chars=0, source="desktop-ua",
                    evidence="PARTIAL",
                    note="Meta only (--meta-only): body was not extracted.")
        if final_url and final_url != url:
            info["final_url"] = final_url
        return attach_identity(info, identities)
    text, images, links = body_markdown(page, with_images)
    note, evidence = "", "PASS"
    if not text:
        # Pure-image posts keep their pictures in #js_image_content.
        img_text, img_images, _ = body_markdown(page, with_images, "js_image_content")
        if img_images or img_text:
            text, images = img_text, img_images
            note = ("This is an image post: the pictures themselves were not read, "
                    "only their links/captions are included.")
            evidence = "PARTIAL"
    if not text:
        kind = KINDS.get(info["kind"])
        if info["description"] and (kind or info["title"]):
            text = info["description"]
            note = (f"This is a{'n' if (kind or 'x')[0] in 'aei' else ''} {kind or 'non-article post'}: "
                    "only its caption text is available, not the media.")
            evidence = "PARTIAL"
        else:
            raise ReadError("WeChat returned a page without article text (empty or "
                            "client-rendered body). The link may be for followers only, "
                            "expired, or not an article. Ask the user to paste the text instead.",
                            code="empty_body", evidence="UNKNOWN")
    elif "js_pay_preview" in page or "pay_preview_wrp" in page:
        note = "This is a paid article: only the free preview part is included."
        evidence = "PARTIAL"
    elif len(text.strip()) < 50 and not images:
        # A stub this short is more likely a truncated/preview shell than a
        # complete article; do not report it as a full PASS read.
        note = (f"Very short body ({len(text.strip())} chars): may be a truncated "
                "or preview page, not the complete article.")
        evidence = "PARTIAL"
    # Sub-article links (collection posts): listed, never auto-followed.
    # Self-links in either short or long form are excluded via every
    # identity learned from this page.
    links = [l for l in links
             if not any(identities_match(article_identity(l), known)
                        for known in identities)]
    info.update(url=url, text=text, images=images, links=links, note=note, chars=len(text),
                source="desktop-ua", evidence=evidence)
    if final_url and final_url != url:
        info["final_url"] = final_url
    if not info["title"]:
        info["title"] = text.split("\n", 1)[0][:60]
    return attach_identity(info, identities)


def article_identity(url):
    """Canonical identity for batch dedupe, ignoring tracking parameters.

    Short links (/s/<id>) and long links (?__biz&mid&idx&sn) of the same
    article cannot be matched from the URLs alone; they are matched only
    after one form has been read and the page's other identity learned
    (extract_page_identities + cache aliases / batch memory). Variants
    of the same form (scene/poc_token/chksm/... added) collapse here.
    """
    try:
        clean = clean_url(url)
    except ReadError:
        return ("raw", url.strip())
    parts = urlsplit(clean)
    if parts.path.startswith("/s/") and len(parts.path) > 3:
        return ("short", parts.path[3:].strip("/"))
    q = dict(parse_qsl(parts.query))
    biz = q.get("__biz") or q.get("biz")
    mid = q.get("mid") or q.get("appmsgid")
    if biz and mid:
        return ("long", biz, mid, q.get("idx") or q.get("itemidx") or "1",
                q.get("sn") or q.get("sign") or "")
    return ("url", clean)


# ───────────────────── article identity learning ─────────────────────
# A short link (/s/<id>) and a long link (?__biz&mid&idx&sn) cannot be
# matched from the URLs alone. But the fetched page itself carries the
# other form: msg_link (the full long URL), og:url / canonical, the
# final redirected URL, and var biz/mid/idx/sn-style fields. Learning
# those identities once lets the cache store one canonical entry plus
# alias files, and lets a batch reuse the first read for the other
# form. Nothing here guesses: only trusted page fields are read, never
# arbitrary links in the article body.

_BIZ_RE = re.compile(r"^[A-Za-z0-9_+/=-]{4,128}$")
_MID_RE = re.compile(r"^\d{1,32}$")
_IDX_RE = re.compile(r"^\d{1,4}$")
_SN_RE = re.compile(r"^[A-Za-z0-9_-]{0,128}$")
_SHORT_ID_RE = re.compile(r"^[A-Za-z0-9_-]{4,128}$")


def _valid_identity(value):
    """Normalize an identity (list/tuple) to a tuple, or None if the
    shape is not one this tool mints (short/long/url/raw)."""
    if not isinstance(value, (list, tuple)) or not value \
            or not all(isinstance(x, str) for x in value):
        return None
    kind = value[0]
    if kind == "short" and len(value) == 2 and _SHORT_ID_RE.match(value[1]):
        return ("short", value[1])
    if kind == "long" and len(value) == 5:
        # Loose on purpose: identities minted from a real URL by
        # article_identity must round-trip even if a field is shorter
        # than the strict page-extraction patterns require.
        biz, mid, idx, sn = value[1], value[2], value[3] or "1", value[4]
        if re.match(r"^[A-Za-z0-9_+/=-]{1,128}$", biz) \
                and re.match(r"^[A-Za-z0-9_-]{1,64}$", mid) \
                and re.match(r"^[A-Za-z0-9_-]{1,16}$", idx) \
                and _SN_RE.match(sn):
            return ("long", biz, mid, idx, sn)
        return None
    if kind in ("url", "raw") and len(value) == 2 and value[1]:
        return (kind, value[1])
    return None


def _long_identity(biz, mid, idx="1", sn=""):
    biz, mid = str(biz or "").strip(), str(mid or "").strip()
    idx, sn = str(idx or "1").strip() or "1", str(sn or "").strip()
    if _BIZ_RE.match(biz) and _MID_RE.match(mid) and _IDX_RE.match(idx) \
            and _SN_RE.match(sn):
        return ("long", biz, mid, idx, sn)
    return None


def _identity_rank(identity):
    if identity[0] == "long":
        return 40 if identity[4] else 30  # sn-complete long form wins
    return {"short": 20, "url": 10, "raw": 0}.get(identity[0], 0)


def identities_match(a, b):
    """Same article? Exact, or long forms agreeing on biz/mid/idx with
    sn equal or unknown on one side (early articles have no sn)."""
    a, b = _valid_identity(a), _valid_identity(b)
    if a is None or b is None:
        return False
    if a == b:
        return True
    return a[0] == b[0] == "long" and a[1:4] == b[1:4] \
        and (not a[4] or not b[4] or a[4] == b[4])


def _merge_identities(identities):
    """Dedupe exact identities and drop an sn-less long identity when
    the sn-complete form of the same article is also known."""
    out = []
    for ident in identities:
        ident = _valid_identity(ident)
        if ident is not None and ident not in out:
            out.append(ident)
    return [i for i in out
            if not (i[0] == "long" and not i[4]
                    and any(j[0] == "long" and j[4] and j[1:4] == i[1:4]
                            for j in out))]


def canonical_identity(identities):
    merged = _merge_identities(identities)
    if not merged:
        return None
    return max(merged, key=lambda i: (_identity_rank(i), i))


def identity_fields(identity):
    identity = _valid_identity(identity)
    if identity is None:
        return {}
    if identity[0] == "long":
        return {"biz": identity[1], "mid": identity[2],
                "idx": identity[3], "sn": identity[4]}
    if identity[0] == "short":
        return {"short_id": identity[1]}
    return {}


def attach_identity(info, identities):
    """Stamp info with identity (canonical, as a list), aliases (the
    other known identities) and identity_fields. Returns info."""
    merged = _merge_identities(identities)
    canonical = canonical_identity(merged)
    if canonical is not None:
        info["identity"] = list(canonical)
        info["aliases"] = [list(i) for i in merged if i != canonical]
        info["identity_fields"] = identity_fields(canonical)
    return info


def _identity_from_candidate(raw):
    """Identity from a URL found in a trusted page field, or None.
    Only short/long article identities count; anything else is noise."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    candidate = js_unescape(raw.strip().strip("\"'")).replace("\\/", "/")
    try:
        identity = article_identity(clean_url(candidate))
    except ReadError:
        return None
    return identity if identity[0] in ("short", "long") else None


def _page_field(page, *names):
    """First value of a JS var / JSON field among names (quoted or bare
    number), e.g. var biz = "Mz.." or "appmsgid": 123. '' if absent."""
    for name in names:
        value = first(
            page,
            rf"""var\s+{name}\s*=\s*["']([^"']+)["']""",
            rf"""var\s+{name}\s*=\s*(\d+)""",
            rf'"{name}"\s*:\s*"([^"]+)"',
            rf'"{name}"\s*:\s*(\d+)')
        if value:
            return js_unescape(value).strip()
    return ""


def extract_page_identities(page, url=None, final_url=None):
    """Every identity this article is known by, from trusted sources:
    the requested/final URL, og:url, canonical link, msg_link and
    short-link vars, and var biz/mid/idx/sn-style fields (including
    the old appmsgid/itemidx/sign names). Body links are never used —
    they point at other articles. Returns merged identity tuples."""
    identities = []
    for candidate in (url, final_url):
        ident = _identity_from_candidate(candidate)
        if ident:
            identities.append(ident)
    metas = _meta_tags(page)
    for attrs in metas:
        if attrs.get("property") in ("og:url", "twitter:url") \
                or attrs.get("name") in ("og:url", "twitter:url"):
            ident = _identity_from_candidate(attrs.get("content", ""))
            if ident:
                identities.append(ident)
    for tag in re.findall(r"<link\b[^>]*>", page, re.I):
        attrs = {}
        for name, dq, sq in re.findall(
                r"""([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""", tag):
            attrs[name.lower()] = dq or sq
        if attrs.get("rel") == "canonical":
            ident = _identity_from_candidate(attrs.get("href", ""))
            if ident:
                identities.append(ident)
    for name in ("msg_link", "msgLink", "short_link", "shortLink",
                 "msg_short_link", "ori_msg_link"):
        ident = _identity_from_candidate(_page_field(page, name))
        if ident:
            identities.append(ident)
    biz = _page_field(page, "biz", "__biz")
    mid = _page_field(page, "mid", "appmsgid")
    if biz and mid:
        ident = _long_identity(
            biz, mid,
            _page_field(page, "idx", "itemidx", "msgidx") or "1",
            _page_field(page, "sn", "sign"))
        if ident:
            identities.append(ident)
    return _merge_identities(identities)


def identities_from_info(info, raw_url=None):
    """Identities a result/entry already knows: its url/final_url,
    identity, aliases, and biz/mid/idx/sn/short_id fields."""
    identities = []
    if raw_url:
        ident = _identity_from_candidate(raw_url)
        if ident:
            identities.append(ident)
    if isinstance(info, dict):
        for key in ("url", "final_url"):
            ident = _identity_from_candidate(info.get(key))
            if ident:
                identities.append(ident)
        ident = _valid_identity(info.get("identity"))
        if ident:
            identities.append(ident)
        aliases = info.get("aliases")
        if isinstance(aliases, list):
            for alias in aliases:
                ident = _valid_identity(alias)
                if ident:
                    identities.append(ident)
        biz = info.get("biz") or info.get("__biz")
        mid = info.get("mid") or info.get("appmsgid")
        if biz and mid:
            ident = _long_identity(
                biz, mid,
                info.get("idx") or info.get("itemidx") or "1",
                info.get("sn") or info.get("sign") or "")
            if ident:
                identities.append(ident)
        fields = info.get("identity_fields")
        if isinstance(fields, dict):
            if fields.get("biz") and fields.get("mid"):
                ident = _long_identity(fields["biz"], fields["mid"],
                                       fields.get("idx") or "1",
                                       fields.get("sn") or "")
                if ident:
                    identities.append(ident)
            short = fields.get("short_id")
            if isinstance(short, str) and _SHORT_ID_RE.match(short):
                identities.append(("short", short))
        short = info.get("short_id")
        if isinstance(short, str) and _SHORT_ID_RE.match(short):
            identities.append(("short", short))
    return _merge_identities(identities)


def deduped_copy(template, raw_url):
    """Reuse a batch result for the other link form of the same
    article: same body/evidence/source, requested URL, explicit
    deduped/alias_hit markers. No second request was made."""
    info = dict(template)
    try:
        requested = clean_url(raw_url)
    except ReadError:
        requested = raw_url
    info["url"] = requested
    info["deduped"] = True
    info["alias_hit"] = True
    info["requested_identity"] = list(article_identity(requested))
    note = ("Same article as an earlier link in this batch (short/long "
            "forms matched via learned identity); reused without a "
            "second request.")
    info["note"] = f"{info.get('note', '')} {note}".strip()
    return info


def find_batch_duplicate(memory, raw_url):
    """memory: list of (identities, template) from earlier batch reads.
    Returns a deduped_copy for raw_url, or None."""
    try:
        wanted = article_identity(clean_url(raw_url))
    except ReadError:
        return None
    if wanted[0] not in ("short", "long"):
        return None
    for identities, template in memory:
        if any(identities_match(wanted, known) for known in identities):
            return deduped_copy(template, raw_url)
    return None


def remember_batch_result(memory, info):
    """Record a successful batch read under every identity it knows,
    so the other link form later in the batch reuses it."""
    if not isinstance(info, dict) or info.get("evidence") not in ("PASS", "PARTIAL"):
        return
    identities = identities_from_info(info)
    if identities:
        memory.append((identities, dict(info)))


def dedupe_urls(urls):
    seen, out = set(), []
    for raw in urls:
        ident = article_identity(raw)
        if ident not in seen:
            seen.add(ident)
            out.append(raw)
    return out


def read_url_file(path):
    urls = []
    for line in Path(path).expanduser().read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            urls.append(line)
    return urls


def read_article(raw_url, with_images=False, meta_only=False, timeout=TIMEOUT):
    url = clean_url(raw_url)
    page, probe, final_url = load_page(url, USER_AGENT, timeout=timeout)
    if _is_captcha(probe):
        time.sleep(3)  # one slower retry with the other desktop UA, then stop
        page, probe, final_url = load_page(url, FALLBACK_AGENT, timeout=timeout)
    return parse_page(page, url, with_images=with_images, meta_only=meta_only,
                      final_url=final_url)


# ───────────────────────── local cache (opt-in, off by default) ─────────────────────────
# Only an explicit --cache DIR touches the cache at all. The canonical
# entry is keyed by the best identity learned for the article (long-link
# __biz+mid+idx+sn preferred, else short-link id); every other known
# identity gets a small alias file under aliases/ pointing at it, so
# short and long forms hit the same entry once either form has been
# read and the page's other identity learned. Before that first read
# the two forms cannot be matched — that is an information limit, not
# something to guess around.
# Only successful body results (PASS/PARTIAL) are stored — failures and
# --meta-only results never enter the cache, so a temporary human check
# cannot be frozen in place. Browser-fallback reads enter only through
# the explicit CLI --store-browser channel (origin="browser"; a browser
# result never downgrade-overwrites a fresh script entry). Capacity is
# capped (entries/MB, 0 = unlimited): after each store, expired/corrupt
# entries go first, then least-recently-used. The stored copy is complete
# result (image links included, never max-chars-cut); whether image
# markdown is shown is an output-layer choice made after lookup.

def _cache_path(cache_dir, identity):
    digest = hashlib.sha256(
        json.dumps(list(identity), ensure_ascii=False).encode("utf-8")).hexdigest()
    return Path(cache_dir).expanduser() / f"{digest}.json"


def _cache_dir_ok(cache_dir):
    """A symlinked cache directory is refused (treated as no cache),
    matching save_article's refusal to follow symlinks."""
    return not Path(cache_dir).expanduser().is_symlink()



def _alias_dir(cache_dir):
    return Path(cache_dir).expanduser() / "aliases"


def _alias_path(cache_dir, identity):
    digest = hashlib.sha256(
        json.dumps(list(identity), ensure_ascii=False).encode("utf-8")).hexdigest()
    return _alias_dir(cache_dir) / f"{digest}.json"


def _atomic_write_json(path, payload):
    """Atomic 0600 JSON write inside an existing-or-created 0700 dir.
    Refuses symlinked dir/file. Returns True on success."""
    folder = path.parent
    try:
        if folder.is_symlink() or path.is_symlink():
            return False
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        if folder.is_symlink() or path.is_symlink():
            return False
        fd, tmp = tempfile.mkstemp(dir=str(folder), prefix=".tmp-",
                                   suffix=".json")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(payload)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, 0o600)
            if path.is_symlink():
                os.unlink(tmp)
                return False
            os.replace(tmp, path)
        except BaseException:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    except OSError:
        return False
    return True


def _read_alias(path, expected_identity=None):
    """Parse one alias file: {schema, kind:"alias", identity, target}.
    None when absent/symlinked/oversized/corrupt/mismatched — a broken
    alias is a silent miss, never another article."""
    try:
        if path.is_symlink() or not path.is_file() \
                or path.stat().st_size > MAX_ALIAS_BYTES:
            return None
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or data.get("schema") != CACHE_ALIAS_SCHEMA \
            or data.get("kind") != "alias":
        return None
    identity = _valid_identity(data.get("identity"))
    target = _valid_identity(data.get("target"))
    if identity is None or target is None or identity == target:
        return None
    if expected_identity is not None and identity != tuple(expected_identity):
        return None
    return {"identity": identity, "target": target,
            "created_at": data.get("created_at")}


def _write_alias(cache_dir, alias_identity, target_identity, now=None):
    """Point alias_identity at the canonical entry. False on any
    problem (a cache problem must never fail the read itself)."""
    alias_identity = _valid_identity(alias_identity)
    target_identity = _valid_identity(target_identity)
    if alias_identity is None or target_identity is None \
            or alias_identity == target_identity \
            or not _cache_dir_ok(cache_dir) \
            or _alias_dir(cache_dir).is_symlink():
        return False
    payload = json.dumps(
        {"schema": CACHE_ALIAS_SCHEMA, "kind": "alias",
         "identity": list(alias_identity), "target": list(target_identity),
         "created_at": time.time() if now is None else now},
        ensure_ascii=False).encode("utf-8")
    return _atomic_write_json(_alias_path(cache_dir, alias_identity), payload)


def _entry_origin(entry, info):
    """Origin of a stored entry; pre-1.5 entries have none and were all
    script reads, so they default to desktop-ua. None = untrustworthy."""
    origin = entry.get("origin") or info.get("origin") \
        or info.get("original_source") or info.get("source") or "desktop-ua"
    return origin if origin in CACHE_ORIGINS else None


def _read_cache_entry(path):
    """Parse one entry file. Returns a dict describing it, or None when
    absent/symlinked/oversized/corrupt/schema-mismatched. Freshness is
    the caller's call; identity is checked against the filename by the
    caller that knows the expected identity."""
    try:
        if path.is_symlink() or not path.is_file() \
                or path.stat().st_size > MAX_CACHE_BYTES:
            return None
        entry = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(entry, dict) or entry.get("schema") != CACHE_SCHEMA:
        return None
    cached_at = entry.get("cached_at")
    info = entry.get("info")
    if not isinstance(cached_at, (int, float)) or isinstance(cached_at, bool) \
            or not isinstance(info, dict) \
            or not isinstance(entry.get("identity"), list):
        return None
    origin = _entry_origin(entry, info)
    if origin is None:
        return None
    return {"entry": entry, "info": info, "cached_at": cached_at,
            "origin": origin, "identity": entry["identity"]}


def _hit_from_parsed(cache_dir, parsed, path, requested_identity, url,
                     ttl_days, now, touch, via_alias=False):
    """Build a cache-hit result from a parsed entry, or None when the
    entry is expired/future-dated or its info is unusable. On CLI hits
    (touch=True) this also migrates: alias files are backfilled from
    every identity the entry knows, and a pre-alias entry keyed by a
    non-canonical identity is rewritten under the canonical identity
    (same cached_at/origin) with the old identity left as an alias.
    Read-only callers (MCP, touch=False) write nothing."""
    cached_at, info, origin = parsed["cached_at"], parsed["info"], parsed["origin"]
    age = now - cached_at
    if age < -300 or age > ttl_days * 86400:  # future-dated or expired
        return None
    if info.get("evidence") not in ("PASS", "PARTIAL") \
            or not isinstance(info.get("text"), str) or not info["text"] \
            or not isinstance(info.get("title"), str) \
            or not isinstance(info.get("url"), str):
        return None
    entry_identity = _valid_identity(parsed["identity"])
    identities = _merge_identities(
        [entry_identity] + identities_from_info(info))
    canonical = canonical_identity(identities) or entry_identity
    if touch:
        path = _migrate_entry(cache_dir, parsed, path, identities,
                              canonical, now) or path
    info = dict(info)
    for key in ("account", "author", "published", "cover", "description",
                "kind", "note"):
        if not isinstance(info.get(key), str):
            info[key] = ""
    for key in ("images", "links"):
        if not isinstance(info.get(key), list) \
                or not all(isinstance(x, str) for x in info[key]):
            info[key] = []
    info["chars"] = len(info["text"])
    fetched = datetime.fromtimestamp(cached_at, BEIJING).isoformat(timespec="seconds")
    note = (f"Local cache copy fetched {fetched} (Beijing time); the original "
            "may have been edited or deleted since. Use --refresh to re-read.")
    if origin == "browser":
        note = ("Originally read via the browser fallback and stored with "
                "--store-browser; " + note[0].lower() + note[1:])
    alias_hit = bool(via_alias or requested_identity != entry_identity)
    if alias_hit:
        note += (" Matched via a learned short/long-link alias for the "
                 "same article.")
    info["note"] = f"{info['note']} {note}".strip()
    if info.get("url") != url:
        info["cached_url"] = info["url"]
    info["url"] = url
    info.update(source="cache", original_source=origin, origin=origin,
                cached=True, cached_at=fetched, fetched_at=fetched,
                cache_age_seconds=int(max(0, age)),
                alias_hit=alias_hit,
                requested_identity=list(requested_identity))
    attach_identity(info, identities)
    if touch:
        try:
            if not path.is_symlink():
                os.utime(path, None)  # LRU clock only; cached_at unchanged
        except OSError:
            pass
    return info


def _migrate_entry(cache_dir, parsed, path, identities, canonical, now):
    """Backfill alias files for an entry, canonicalizing a pre-alias
    entry keyed by a non-canonical identity. Returns the canonical
    entry path, or None when nothing could be written. Never raises:
    migration failure still serves the hit."""
    try:
        entry_identity = _valid_identity(parsed["identity"])
        if canonical != entry_identity:
            entry = dict(parsed["entry"])
            info = dict(parsed["info"])
            attach_identity(info, identities)
            entry.update(identity=list(canonical), info=info)
            payload = json.dumps(entry, ensure_ascii=False).encode("utf-8")
            if len(payload) > MAX_CACHE_BYTES:
                return None
            new_path = _cache_path(cache_dir, canonical)
            if not _atomic_write_json(new_path, payload):
                return None
            for ident in identities:
                if ident != canonical:
                    _write_alias(cache_dir, ident, canonical, now=now)
            if path != new_path and not path.is_symlink():
                try:
                    path.unlink()  # superseded non-canonical duplicate
                except OSError:
                    pass
            return new_path
        for ident in identities:
            if ident != canonical:
                _write_alias(cache_dir, ident, canonical, now=now)
        return path
    except Exception:
        return None


def cache_lookup(cache_dir, raw_url, ttl_days=CACHE_TTL_DAYS, now=None,
                 touch=False):
    """Return a fresh cached result (source="cache") or None on any miss:
    absent, expired, corrupt, schema/identity mismatch, oversized, or a
    symlinked directory/file. Lookup order: direct canonical entry,
    then the alias file for this link form, then a scan for a pre-alias
    entry whose stored identities match (migration source). A miss is
    silent — never an error, never another article. The hit keeps its
    original evidence grade and origin in original_source/origin, and
    reports identity/aliases plus alias_hit when the other link form
    matched. touch=True (CLI hits) updates the LRU mtime and backfills
    alias files; read-only callers (MCP) pass touch=False and write
    nothing at all."""
    if not cache_dir or not _cache_dir_ok(cache_dir):
        return None
    url = clean_url(raw_url)  # invalid links raise before any cache access
    identity = article_identity(url)
    now = time.time() if now is None else now
    # 1. Direct entry for this exact identity.
    path = _cache_path(cache_dir, identity)
    parsed = _read_cache_entry(path)
    if parsed is not None and parsed["identity"] == list(identity):
        hit = _hit_from_parsed(cache_dir, parsed, path, identity, url,
                               ttl_days, now, touch)
        if hit is not None:
            return hit
    # 2. Alias file: this form was learned to be another identity.
    alias = _read_alias(_alias_path(cache_dir, identity),
                        expected_identity=identity)
    if alias is not None:
        target_path = _cache_path(cache_dir, alias["target"])
        parsed = _read_cache_entry(target_path)
        if parsed is not None and parsed["identity"] == list(alias["target"]):
            hit = _hit_from_parsed(cache_dir, parsed, target_path, identity,
                                   url, ttl_days, now, touch, via_alias=True)
            if hit is not None:
                return hit
    # 3. Pre-alias entries: scan for one whose stored identities match.
    entries, _ignored = _scan_cache(cache_dir)
    candidates = []
    for entry in entries:
        if entry["parsed"] is None:
            continue
        known = _merge_identities(
            [_valid_identity(entry["parsed"]["identity"])]
            + identities_from_info(entry["parsed"]["info"]))
        if any(identities_match(identity, k) for k in known):
            candidates.append(entry)
    candidates.sort(key=lambda e: e["cached_at"] or 0, reverse=True)
    for entry in candidates:
        hit = _hit_from_parsed(cache_dir, entry["parsed"], entry["path"],
                               identity, url, ttl_days, now, touch,
                               via_alias=True)
        if hit is not None:
            return hit
    return None


def _scan_aliases(cache_dir):
    """List alias files under aliases/. Returns (aliases, ignored).
    Symlinks/unrelated files are ignored, never followed or touched."""
    folder = _alias_dir(cache_dir)
    aliases, ignored = [], 0
    if not _cache_dir_ok(cache_dir) or folder.is_symlink() \
            or not folder.is_dir():
        return aliases, ignored
    try:
        children = list(folder.iterdir())
    except OSError:
        return aliases, ignored
    for path in children:
        if path.is_symlink() or not CACHE_ENTRY_RE.match(path.name) \
                or not path.is_file():
            ignored += 1
            continue
        try:
            stat = path.stat()
        except OSError:
            ignored += 1
            continue
        parsed = _read_alias(path)
        # An alias whose identity does not hash to its filename is corrupt.
        if parsed is not None and _alias_path(cache_dir, parsed["identity"]) != path:
            parsed = None
        aliases.append({
            "path": path, "size": stat.st_size, "mtime": stat.st_mtime,
            "parsed": parsed,
            "identity": parsed["identity"] if parsed else None,
            "target": parsed["target"] if parsed else None,
        })
    return aliases, ignored


def _scan_cache(cache_dir):
    """List entry-like files (hashed names only) in the cache directory.

    Returns (entries, ignored_count). Symlinks and unrelated files are
    never followed, counted as entries, or touched; they only show up in
    ignored_count (the aliases/ directory itself is not ignored — it is
    scanned separately by _scan_aliases). A missing directory scans as
    empty and is not created. Each entry: path, size, mtime (LRU clock),
    parsed entry or None (corrupt/unusable), cached_at, origin, evidence."""
    folder = Path(cache_dir).expanduser()
    entries, ignored = [], 0
    if not _cache_dir_ok(cache_dir) or not folder.is_dir():
        return entries, ignored
    try:
        children = list(folder.iterdir())
    except OSError:
        return entries, ignored
    for path in children:
        if path.name == "aliases" and path.is_dir() and not path.is_symlink():
            continue
        if path.is_symlink() or not CACHE_ENTRY_RE.match(path.name) \
                or not path.is_file():
            ignored += 1
            continue
        try:
            stat = path.stat()
        except OSError:
            ignored += 1
            continue
        parsed = _read_cache_entry(path)
        # An entry whose identity does not hash to its filename is not a
        # usable entry for that article; treat it as corrupt for pruning.
        if parsed is not None and _cache_path(cache_dir, tuple(parsed["identity"])) != path:
            parsed = None
        entries.append({
            "path": path, "size": stat.st_size, "mtime": stat.st_mtime,
            "parsed": parsed,
            "cached_at": parsed["cached_at"] if parsed else None,
            "origin": parsed["origin"] if parsed else None,
            "evidence": parsed["info"].get("evidence") if parsed else None,
            "identity": _valid_identity(parsed["identity"]) if parsed else None,
        })
    return entries, ignored


def _is_expired(entry, ttl_days, now):
    return entry["parsed"] is not None and (
        now - entry["cached_at"] > ttl_days * 86400
        or now - entry["cached_at"] < -300)


def _orphan_aliases(aliases, live_identities):
    """Aliases whose target is not a live (valid, unexpired) entry."""
    return [a for a in aliases
            if a["parsed"] is None or a["target"] not in live_identities]


def cache_stats(cache_dir, ttl_days=CACHE_TTL_DAYS,
                max_entries=CACHE_MAX_ENTRIES, max_mb=CACHE_MAX_MB, now=None):
    """Read-only cache report. Creates nothing, deletes nothing.
    Capacity counts canonical entries only; alias files are reported
    separately but their bytes count toward total size."""
    now = time.time() if now is None else now
    entries, ignored = _scan_cache(cache_dir)
    aliases, ignored_aliases = _scan_aliases(cache_dir)
    valid = [e for e in entries if e["parsed"] is not None]
    valid_aliases = [a for a in aliases if a["parsed"] is not None]
    live = {e["identity"] for e in valid if not _is_expired(e, ttl_days, now)}
    entry_bytes = sum(e["size"] for e in entries)
    alias_bytes = sum(a["size"] for a in aliases)
    total = entry_bytes + alias_bytes
    origins = {}
    for e in valid:
        origins[e["origin"]] = origins.get(e["origin"], 0) + 1
    fmt = lambda ts: (datetime.fromtimestamp(ts, BEIJING)
                      .isoformat(timespec="seconds") if ts else None)
    return {
        "cache_dir": str(Path(cache_dir).expanduser()),
        "entries": len(valid),
        "entry_files": len(entries),
        "corrupt_entries": len(entries) - len(valid),
        "aliases": len(valid_aliases),
        "alias_files": len(aliases),
        "corrupt_aliases": len(aliases) - len(valid_aliases),
        "orphan_aliases": len(_orphan_aliases(aliases, live)),
        "ignored_files": ignored + ignored_aliases,
        "entry_bytes": entry_bytes,
        "alias_bytes": alias_bytes,
        "total_bytes": total,
        "total_mb": round(total / (1024 * 1024), 3),
        "fresh_entries": sum(1 for e in valid
                             if not _is_expired(e, ttl_days, now)),
        "expired_entries": sum(1 for e in valid
                               if _is_expired(e, ttl_days, now)),
        "origins": origins,
        "oldest_cached_at": fmt(min((e["cached_at"] for e in valid),
                                    default=None)),
        "newest_cached_at": fmt(max((e["cached_at"] for e in valid),
                                    default=None)),
        "oldest_accessed_at": fmt(min((e["mtime"] for e in entries),
                                      default=None)),
        "newest_accessed_at": fmt(max((e["mtime"] for e in entries),
                                      default=None)),
        "limits": {"max_entries": max_entries, "max_mb": max_mb,
                   "ttl_days": ttl_days},
        "over_limit": bool(
            (max_entries and len(entries) > max_entries)
            or (max_mb and total > max_mb * 1024 * 1024)),
    }


def cache_prune(cache_dir, ttl_days=CACHE_TTL_DAYS,
                max_entries=CACHE_MAX_ENTRIES, max_mb=CACHE_MAX_MB,
                dry_run=False, protect=(), now=None, clear=False):
    """Trim the cache: expired/corrupt entries and orphan/corrupt
    aliases first, then least-recently-used canonical entries until
    within max_entries (canonical entries only — aliases do not count)
    and max_mb (entry + alias bytes; 0 = unlimited on either axis).
    Aliases pointing at a deleted entry are deleted with it. clear=True
    removes every entry and alias. Only hashed-name regular files are
    ever deleted; symlinks and unrelated files are untouched. Protected
    paths (just written/hit) are never deleted by this call, even if
    that leaves the cache over a limit. dry_run reports only."""
    now = time.time() if now is None else now
    entries, ignored = _scan_cache(cache_dir)
    aliases, ignored_aliases = _scan_aliases(cache_dir)
    protected = {str(Path(p).expanduser()) for p in protect}
    bytes_before = sum(e["size"] for e in entries) \
        + sum(a["size"] for a in aliases)
    max_bytes = max_mb * 1024 * 1024 if max_mb else None

    doomed, reasons = [], {"expired": 0, "corrupt": 0, "lru": 0,
                           "clear": 0, "orphan_alias": 0, "corrupt_alias": 0}
    remaining = []
    for e in entries:
        if str(e["path"]) in protected:
            remaining.append(e)
        elif clear:
            doomed.append(e)
            reasons["clear"] += 1
        elif e["parsed"] is None:
            doomed.append(e)
            reasons["corrupt"] += 1
        elif _is_expired(e, ttl_days, now):
            doomed.append(e)
            reasons["expired"] += 1
        else:
            remaining.append(e)

    def live_identities():
        return {e["identity"] for e in remaining if e["parsed"] is not None}

    def alias_bytes_kept(doomed_alias_paths):
        return sum(a["size"] for a in aliases
                   if str(a["path"]) not in doomed_alias_paths)

    def over(remaining_entries, doomed_alias_paths):
        total = sum(e["size"] for e in remaining_entries) \
            + alias_bytes_kept(doomed_alias_paths)
        return bool((max_entries and len(remaining_entries) > max_entries)
                    or (max_bytes is not None and total > max_bytes))

    # Alias doom is decided after entry doom: corrupt aliases, aliases
    # to deleted/missing/expired/corrupt targets, and (clear) all.
    doomed_aliases = []
    if clear:
        for a in aliases:
            if str(a["path"]) not in protected:
                doomed_aliases.append(a)
                reasons["clear"] += 1
    else:
        live = live_identities()
        for a in aliases:
            if str(a["path"]) in protected:
                continue
            if a["parsed"] is None:
                doomed_aliases.append(a)
                reasons["corrupt_alias"] += 1
            elif a["target"] not in live:
                doomed_aliases.append(a)
                reasons["orphan_alias"] += 1
        # LRU over canonical entries; deleting one orphans its aliases,
        # whose bytes then stop counting toward the size cap.
        remaining.sort(key=lambda e: (e["mtime"], e["cached_at"] or 0,
                                      e["path"].name))
        doomed_alias_paths = {str(a["path"]) for a in doomed_aliases}
        while over(remaining, doomed_alias_paths):
            victim = next((e for e in remaining
                           if str(e["path"]) not in protected), None)
            if victim is None:
                break  # everything left is protected; stay over limit
            remaining.remove(victim)
            doomed.append(victim)
            reasons["lru"] += 1
            live = live_identities()
            for a in aliases:
                if str(a["path"]) in doomed_alias_paths \
                        or str(a["path"]) in protected:
                    continue
                if a["parsed"] is not None and a["target"] not in live:
                    doomed_aliases.append(a)
                    doomed_alias_paths.add(str(a["path"]))
                    reasons["orphan_alias"] += 1

    deleted = freed = deleted_entries = deleted_aliases = 0
    for group, is_alias in ((doomed, False), (doomed_aliases, True)):
        for e in group:
            if dry_run:
                deleted += 1
                freed += e["size"]
                if is_alias:
                    deleted_aliases += 1
                else:
                    deleted_entries += 1
                continue
            try:
                if e["path"].is_symlink():
                    continue
                e["path"].unlink()
                deleted += 1
                freed += e["size"]
                if is_alias:
                    deleted_aliases += 1
                else:
                    deleted_entries += 1
            except OSError:
                pass
    doomed_alias_paths = {str(a["path"]) for a in doomed_aliases}
    return {
        "dry_run": bool(dry_run),
        "clear": bool(clear),
        "entries_before": len(entries),
        "entries_after": len(entries) - deleted_entries,
        "aliases_before": len(aliases),
        "aliases_after": len(aliases) - deleted_aliases,
        "bytes_before": bytes_before,
        "bytes_after": bytes_before - freed,
        "deleted": deleted,
        "deleted_entries": deleted_entries,
        "deleted_aliases": deleted_aliases,
        "freed_bytes": freed,
        "deleted_by_reason": reasons,
        "ignored_files": ignored + ignored_aliases,
        "limits": {"max_entries": max_entries, "max_mb": max_mb,
                   "ttl_days": ttl_days},
        "over_limit_after": False if clear else over(remaining,
                                                     doomed_alias_paths),
    }


def _evidence_rank(evidence):
    return {"PASS": 2, "PARTIAL": 1}.get(evidence, 0)


def _existing_candidates(cache_dir, identities):
    """Existing entries for any of these identities: direct files,
    alias targets, and pre-alias entries found by scanning stored
    identities. Deduped by path. Used for the downgrade rule and for
    merging known aliases so a refresh never loses a learned mapping."""
    found = {}

    def add(path):
        if str(path) in found:
            return
        parsed = _read_cache_entry(path)
        if parsed is not None and _cache_path(
                cache_dir, tuple(parsed["identity"])) == path:
            found[str(path)] = {"path": path, "parsed": parsed}

    for ident in identities:
        add(_cache_path(cache_dir, ident))
        alias = _read_alias(_alias_path(cache_dir, ident),
                            expected_identity=ident)
        if alias is not None:
            add(_cache_path(cache_dir, alias["target"]))
    entries, _ignored = _scan_cache(cache_dir)
    for entry in entries:
        if entry["parsed"] is None:
            continue
        known = _merge_identities(
            [_valid_identity(entry["parsed"]["identity"])]
            + identities_from_info(entry["parsed"]["info"]))
        if any(identities_match(wanted, k)
               for wanted in identities for k in known):
            found.setdefault(str(entry["path"]),
                             {"path": entry["path"],
                              "parsed": entry["parsed"]})
    return list(found.values())


def cache_store_detailed(cache_dir, raw_url, info, now=None,
                         ttl_days=CACHE_TTL_DAYS,
                         max_entries=CACHE_MAX_ENTRIES,
                         max_mb=CACHE_MAX_MB, force=False):
    """Store a successful body result atomically, then prune to limits.

    The entry is written under the canonical identity (long form
    preferred) learned from the result; every other known identity
    gets an alias file pointing at it, and superseded duplicate
    entries under alias identities are removed. Origin is preserved:
    script reads store origin="desktop-ua", browser-fallback reads
    (via --store-browser) origin="browser". Downgrade rule: a browser
    result never overwrites a FRESH script entry of equal-or-higher
    evidence — whichever link form that entry was stored under
    (reason="kept_existing"; aliases to it are still learned) — unless
    force=True (CLI --refresh with --store-browser). A browser result
    with higher evidence, any result over an expired/corrupt/browser
    entry, and any script result overwrite. Returns a report dict;
    never raises for cache problems."""
    report = {"stored": False, "reason": "not_stored", "origin": None,
              "identity": None, "aliases": [], "aliases_written": 0,
              "superseded_removed": 0, "prune": None}
    if not cache_dir or not _cache_dir_ok(cache_dir):
        report["reason"] = "no_cache_dir"
        return report
    origin = info.get("origin") or info.get("source")
    if origin not in CACHE_ORIGINS:
        report["reason"] = "bad_origin"
        return report
    report["origin"] = origin
    if info.get("evidence") not in ("PASS", "PARTIAL") or not info.get("text"):
        report["reason"] = "not_successful"
        return report
    try:
        url = clean_url(raw_url)
    except ReadError:
        report["reason"] = "invalid_url"
        return report
    identities = identities_from_info(info, url)
    if not identities:
        identities = [article_identity(url)]
    now = time.time() if now is None else now
    candidates = _existing_candidates(cache_dir, identities)
    # Merge identities earlier reads learned, so refresh/store never
    # forgets a short<->long mapping even if this page hid it.
    for cand in candidates:
        identities = _merge_identities(
            identities + [_valid_identity(cand["parsed"]["identity"])]
            + identities_from_info(cand["parsed"]["info"]))
    aliases_scan, _ignored = _scan_aliases(cache_dir)
    candidate_ids = {_valid_identity(c["parsed"]["identity"])
                     for c in candidates}
    for alias in aliases_scan:
        if alias["parsed"] is not None and alias["target"] in candidate_ids:
            identities = _merge_identities(identities + [alias["identity"]])
    canonical = canonical_identity(identities)
    alias_identities = [i for i in identities if i != canonical]
    report["identity"] = list(canonical)
    report["aliases"] = [list(i) for i in alias_identities]
    if origin == "browser" and not force:
        for cand in candidates:
            parsed = cand["parsed"]
            if parsed["origin"] == "desktop-ua" \
                    and -300 <= now - parsed["cached_at"] <= ttl_days * 86400 \
                    and _evidence_rank(parsed["info"].get("evidence")) \
                    >= _evidence_rank(info.get("evidence")):
                # Keep the script entry; still learn the mapping so the
                # other link form hits it from now on.
                existing_identity = _valid_identity(parsed["identity"])
                written = 0
                for ident in identities:
                    if ident != existing_identity and _write_alias(
                            cache_dir, ident, existing_identity, now=now):
                        written += 1
                report.update(reason="kept_existing",
                              existing_origin="desktop-ua",
                              existing_evidence=parsed["info"].get("evidence"),
                              existing_identity=list(existing_identity),
                              aliases_written=written)
                return report
    stored = {k: v for k, v in info.items()
              if k not in ("saved_to", "images_saved", "images_failed", "cut",
                           "cached", "cached_at", "fetched_at",
                           "cache_age_seconds", "cache_stored", "original_source",
                           "filtered", "deduped", "alias_hit",
                           "requested_identity", "cached_url")}
    stored["source"] = origin
    stored["origin"] = origin
    attach_identity(stored, identities)
    cached_at = now
    entry = {"schema": CACHE_SCHEMA, "identity": list(canonical),
             "aliases": [list(i) for i in alias_identities],
             "origin": origin, "cached_at": cached_at,
             "fetched_at": datetime.fromtimestamp(cached_at, BEIJING)
                           .isoformat(timespec="seconds"),
             "info": stored}
    try:
        payload = json.dumps(entry, ensure_ascii=False).encode("utf-8")
    except (TypeError, ValueError):
        report["reason"] = "unserializable"
        return report
    if len(payload) > MAX_CACHE_BYTES:
        report["reason"] = "too_large"
        return report
    path = _cache_path(cache_dir, canonical)
    if path.is_symlink() or _alias_dir(cache_dir).is_symlink():
        report["reason"] = "symlink_refused"
        return report
    if not _atomic_write_json(path, payload):
        report["reason"] = "write_failed"
        return report
    written = 0
    alias_paths = []
    for ident in alias_identities:
        if _write_alias(cache_dir, ident, canonical, now=now):
            written += 1
            alias_paths.append(_alias_path(cache_dir, ident))
    # Remove superseded duplicate entries under alias identities so a
    # direct lookup can never serve the stale other-form copy.
    removed = 0
    for cand in candidates:
        cand_identity = _valid_identity(cand["parsed"]["identity"])
        if cand_identity != canonical and cand["path"] != path \
                and not cand["path"].is_symlink():
            try:
                cand["path"].unlink()
                removed += 1
            except OSError:
                pass
    report.update(stored=True, reason="stored", aliases_written=written,
                  superseded_removed=removed)
    # Capacity: expired/corrupt/orphan-alias first, then LRU; the entry
    # and aliases just written are protected from this prune.
    report["prune"] = cache_prune(cache_dir, ttl_days=ttl_days,
                                  max_entries=max_entries, max_mb=max_mb,
                                  protect=[path] + alias_paths, now=now)
    return report


def cache_store(cache_dir, raw_url, info, now=None, **kw):
    """Boolean wrapper over cache_store_detailed (quiet False on any
    problem — a cache problem must never fail the read itself)."""
    return cache_store_detailed(cache_dir, raw_url, info, now=now, **kw)["stored"]


def _filter_image_url(raw):
    """Normalize a browser-supplied image/cover URL, or None to drop it.
    Only WeChat image hosts survive; http and protocol-relative forms
    are upgraded to https."""
    if not isinstance(raw, str):
        return None
    url = raw.strip()
    if url.startswith("//"):
        url = "https:" + url
    if url.lower().startswith("http://"):
        url = "https://" + url[7:]
    parts = urlsplit(url)
    if parts.scheme != "https" or not is_image_host((parts.hostname or "").lower()) \
            or parts.username or parts.password or parts.port:
        return None
    return url


def validate_browser_result(data):
    """Validate a browser-fallback result for --store-browser.

    Accepts the result object itself, or a one-result envelope
    ({results: [result]}). Unknown fields are ignored; missing optional
    fields default; wrong types, a non-WeChat URL, evidence other than
    PASS/PARTIAL, empty/oversized text, or obvious verification-page
    features raise ReadError (invalid_input/invalid_url) — nothing is
    stored. External images/links are filtered out and counted in
    info["filtered"], never stored. Evidence is kept as given (missing
    evidence defaults to PARTIAL, never upgraded); a PASS with a very
    short body is downgraded to PARTIAL like the parser does."""
    if isinstance(data, dict) and isinstance(data.get("results"), list) \
            and "url" not in data:
        if len(data["results"]) != 1:
            raise ReadError("browser result envelope must hold exactly one "
                            "result", code="invalid_input")
        data = data["results"][0]
    if not isinstance(data, dict):
        raise ReadError("browser result must be a JSON object",
                        code="invalid_input")
    for key in ("source", "origin"):
        if data.get(key) not in (None, "browser"):
            raise ReadError(f"browser result {key} must be \"browser\"",
                            code="invalid_input")
    raw_url = data.get("url")
    if not isinstance(raw_url, str) or not raw_url.strip():
        raise ReadError("browser result needs a non-empty url string",
                        code="invalid_input")
    url = clean_url(raw_url)  # invalid_url for non-WeChat links
    # Optional identity hints from the browser read: the final URL after
    # redirects (often the long form) and/or biz/mid/idx/sn fields.
    # Validated here, used only to learn the short<->long alias mapping.
    identities = identities_from_info({"url": url})
    final_url = data.get("final_url")
    if final_url is not None:
        if not isinstance(final_url, str) or not final_url.strip():
            raise ReadError("browser result final_url must be a non-empty "
                            "string", code="invalid_input")
        final_url = clean_url(final_url)
        ident = _identity_from_candidate(final_url)
        if ident:
            identities.append(ident)
    field_values = {}
    for key in ("biz", "__biz", "mid", "appmsgid", "idx", "itemidx",
                "sn", "sign", "short_id"):
        value = data.get(key)
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, (str, int)):
            raise ReadError(f"browser result {key} must be a string",
                            code="invalid_input")
        field_values[key] = str(value).strip()
    biz = field_values.get("biz") or field_values.get("__biz")
    mid = field_values.get("mid") or field_values.get("appmsgid")
    if bool(biz) != bool(mid):
        raise ReadError("browser result biz and mid must be given together",
                        code="invalid_input")
    if biz and mid:
        ident = _long_identity(
            biz, mid,
            field_values.get("idx") or field_values.get("itemidx") or "1",
            field_values.get("sn") or field_values.get("sign") or "")
        if ident is None:
            raise ReadError("browser result biz/mid/idx/sn fields are "
                            "malformed", code="invalid_input")
        identities.append(ident)
    if field_values.get("short_id"):
        if not _SHORT_ID_RE.match(field_values["short_id"]):
            raise ReadError("browser result short_id is malformed",
                            code="invalid_input")
        identities.append(("short", field_values["short_id"]))
    if data.get("identity") is not None:
        ident = _valid_identity(data["identity"])
        if ident is None:
            raise ReadError("browser result identity is malformed",
                            code="invalid_input")
        identities.append(ident)
    if data.get("aliases") is not None:
        if not isinstance(data["aliases"], list):
            raise ReadError("browser result aliases must be a list",
                            code="invalid_input")
        for alias in data["aliases"]:
            ident = _valid_identity(alias)
            if ident is None:
                raise ReadError("browser result aliases are malformed",
                                code="invalid_input")
            identities.append(ident)
    identities = _merge_identities(identities)
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        raise ReadError("browser result needs non-empty text",
                        code="invalid_input")
    if len(text) > MAX_BROWSER_TEXT_CHARS:
        raise ReadError(f"browser result text exceeds "
                        f"{MAX_BROWSER_TEXT_CHARS} characters",
                        code="invalid_input")
    evidence = data.get("evidence", "PARTIAL")
    if evidence not in ("PASS", "PARTIAL"):
        raise ReadError("browser result evidence must be PASS or PARTIAL",
                        code="invalid_input")
    info = {"url": url, "text": text, "evidence": evidence,
            "source": "browser", "origin": "browser"}
    for key in ("title", "account", "author", "published", "cover",
                "description", "kind", "note"):
        value = data.get(key, "")
        if value is None:
            value = ""
        if not isinstance(value, str):
            raise ReadError(f"browser result {key} must be a string",
                            code="invalid_input")
        info[key] = value.strip() if key != "note" else value
    filtered = {"images": 0, "links": 0, "cover": 0}
    if info["cover"]:
        cover = _filter_image_url(info["cover"])
        if cover is None:
            info["cover"] = ""
            filtered["cover"] = 1
        else:
            info["cover"] = cover
    for key in ("images", "links"):
        value = data.get(key, [])
        if value is None:
            value = []
        if not isinstance(value, list) \
                or not all(isinstance(x, str) for x in value):
            raise ReadError(f"browser result {key} must be a list of strings",
                            code="invalid_input")
        kept = []
        for item in value:
            if key == "images":
                normalized = _filter_image_url(item)
            else:
                try:
                    normalized = clean_url(item)
                except ReadError:
                    normalized = None
                if normalized is not None and any(
                        identities_match(article_identity(normalized), known)
                        for known in identities):
                    normalized = None
            if normalized is None:
                filtered[key] += 1
            elif normalized not in kept:
                kept.append(normalized)
        info[key] = kept
    if not info["title"]:
        info["title"] = text.strip().split("\n", 1)[0].lstrip("# ").strip()[:60]
    # Verification/block pages must never enter the cache dressed as an
    # article: captcha or block wording plus a short body is the tell
    # (a long article *about* captchas is fine, as in parse_page).
    probe = info["title"] + "\n" + text[:2000]
    short = len(text.strip()) < 500
    if short and _is_captcha(probe):
        raise ReadError("browser result looks like the 环境异常 verification "
                        "page, not the article; refusing to store it",
                        code="invalid_input")
    if short:
        for needles, code, _msg in BLOCK_PAGES[1:]:
            if any(n in probe for n in needles):
                raise ReadError(f"browser result looks like a {code} block "
                                "page, not the article; refusing to store it",
                                code="invalid_input")
    if evidence == "PASS" and len(text.strip()) < 50 and not info["images"]:
        info["evidence"] = "PARTIAL"
        info["note"] = (info["note"] + " Very short body: may be a truncated "
                        "or preview page, not the complete article.").strip()
    info["chars"] = len(text)
    info["filtered"] = filtered
    if final_url and final_url != url:
        info["final_url"] = final_url
    return attach_identity(info, identities)


def store_browser_result(cache_dir, data, ttl_days=CACHE_TTL_DAYS,
                         max_entries=CACHE_MAX_ENTRIES,
                         max_mb=CACHE_MAX_MB, force=False, now=None):
    """Validate + store one browser-fallback result. Returns the store
    report (stored/reason/identity/filtered/prune). Validation problems
    raise ReadError; kept_existing/write failures are reported, not
    raised."""
    info = validate_browser_result(data)
    report = cache_store_detailed(cache_dir, info["url"], info, now=now,
                                  ttl_days=ttl_days,
                                  max_entries=max_entries, max_mb=max_mb,
                                  force=force)
    report.update(url=info["url"], evidence=info["evidence"],
                  title=info["title"], filtered=info["filtered"],
                  final_url=info.get("final_url"))
    return report


def _strip_image_markdown(info):
    info = dict(info)
    info["text"] = re.sub(r"\n*!\[image \d+\]\([^)]*\)\n*", "\n\n",
                          info["text"]).strip()
    info["chars"] = len(info["text"])
    return info


def read_article_cached(raw_url, with_images=False, meta_only=False,
                        timeout=TIMEOUT, cache_dir=None,
                        cache_ttl_days=CACHE_TTL_DAYS, refresh=False,
                        read_only_cache=False,
                        cache_max_entries=CACHE_MAX_ENTRIES,
                        cache_max_mb=CACHE_MAX_MB):
    """read_article plus the opt-in local cache.

    No cache_dir: exactly read_article, no cache file read or written.
    With cache_dir: a fresh hit is returned as source="cache" with no
    network request; a miss fetches (always with image links, so the
    stored copy is complete) and stores successes unless read_only_cache
    (the MCP layer: explicit cache_dir may be read, never written).
    --meta-only may be answered from a full cached copy but is never
    stored. refresh bypasses lookup and overwrites on success; a failed
    refresh reports the failure and leaves the old entry untouched.
    Expired entries are never served stale.
    """
    if not cache_dir:
        return read_article(raw_url, with_images=with_images,
                            meta_only=meta_only, timeout=timeout)
    if not refresh:
        # CLI hits touch the LRU clock; read-only (MCP) hits write nothing.
        hit = cache_lookup(cache_dir, raw_url, ttl_days=cache_ttl_days,
                           touch=not read_only_cache)
        if hit is not None:
            if meta_only:
                hit = dict(hit, text="", images=[], links=[], chars=0,
                           evidence="PARTIAL",
                           note=("Meta only (--meta-only): body was not "
                                 "extracted. " + hit["note"]))
                return hit
            return hit if with_images else _strip_image_markdown(hit)
    info = read_article(raw_url, with_images=True, meta_only=meta_only,
                        timeout=timeout)
    info = dict(info)
    info["cached"] = False
    info.setdefault("origin", "desktop-ua")
    if not meta_only and not read_only_cache:
        info["cache_stored"] = cache_store(
            cache_dir, raw_url, info, ttl_days=cache_ttl_days,
            max_entries=cache_max_entries, max_mb=cache_max_mb)
    if not with_images and not meta_only:
        info = _strip_image_markdown(info)
    return info


def _valid_link(raw):
    try:
        clean_url(raw)
        return True
    except ReadError:
        return False


def envelope_source(results):
    """Top-level envelope source: cache / mixed / desktop-ua."""
    sources = {r.get("source", "desktop-ua") for r in results}
    if sources == {"cache"}:
        return "cache"
    return "mixed" if "cache" in sources else "desktop-ua"


# ───────────────────────── output ─────────────────────────

def cut(text, limit):
    if not limit or len(text) <= limit:
        return text, False
    end = text.rfind("\n", int(limit * 0.8), limit)
    return text[: end if end > 0 else limit].rstrip(), True


def as_markdown(info, limit, for_file=False):
    text, was_cut = cut(info["text"], limit)
    head = [f"# {info['title']}", ""]
    for label, key in (("Account", "account"), ("Author", "author"), ("Published", "published")):
        if info[key]:
            head.append(f"- {label}: {info[key]}" + (" (Beijing time)" if key == "published" else ""))
    head.append(f"- Link: {info['url']}")
    if info.get("cover"):
        head.append(f"- Cover: {info['cover']}")
    if not for_file and info.get("evidence"):
        head.append(f"- Source: {info.get('source', 'desktop-ua')} · Evidence: {info['evidence']}")
    if not for_file and info.get("cached"):
        head.append(f"- Cached: {info.get('cached_at', '')} (Beijing time, local "
                    "cache copy; original may have been edited or deleted since)")
        if info.get("origin"):
            head.append(f"- Origin: {info['origin']}"
                        + (" (browser fallback read)" if info["origin"] == "browser" else ""))
    if not for_file:
        size = f"- Length: {info['chars']:,} characters"
        if info["images"]:
            size += f", {len(info['images'])} images"
        head.append(size)
    if info.get("links") and not for_file:
        head.append(f"- Sub-links: {len(info['links'])} article link(s) in body "
                    "(listed in --json as links; not auto-read)")
    if info["note"]:
        head.append(f"- Note: {info['note']}")
    out = "\n".join(head) + "\n\n" + text
    if was_cut:
        out += (f"\n\n[Cut here: showing the first {len(text):,} of {info['chars']:,} characters. "
                "Run again with --max-chars 0 for the whole article.]")
    return out


WINDOWS_RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"{p}{n}" for p in ("COM", "LPT") for n in range(1, 10)}


def safe_name(title):
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]+', " ", title)
    name = " ".join(name.split())[:80].strip(" .") or "wechat-article"
    return "_" + name if name.split(".")[0].upper() in WINDOWS_RESERVED else name


def image_extension(url, content_type):
    fmt = (re.search(r"wx_fmt=(\w+)", url) or re.search(r"/mmbiz_(\w+)/", url))
    ext = (fmt.group(1) if fmt else content_type.split("/")[-1].split(";")[0]).lower()
    return {"jpeg": "jpg", "svg+xml": "svg"}.get(ext, ext if ext in ("jpg", "png", "gif", "webp", "svg") else "jpg")


def free_path(folder, stem, link):
    """The file for this article: reuse it when it already holds the same link, never overwrite another article."""
    for n in range(1, 100):
        name = stem if n == 1 else f"{stem} ({n})"
        path = folder / f"{name}.md"
        if path.is_symlink() or (folder / f"{name}.assets").is_symlink():
            raise ReadError(f"Won't save over a symbolic link: {path}", code="save_refused")
        if not path.exists():
            return name, path
        try:
            if f"- Link: {link}\n" in path.read_text(encoding="utf-8", errors="replace")[:4000]:
                return name, path
        except OSError:
            pass
    raise ReadError("Too many saved articles share this title; choose another folder.")


def save_article(info, folder, download, timeout=TIMEOUT):
    folder = Path(folder).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    stem, path = free_path(folder, safe_name(f"{info['published'][:10]} {info['title']}".strip()), info["url"])
    text, saved, failed = info["text"], 0, 0
    if download and info["images"]:
        image_dir = folder / f"{stem}.assets"
        image_dir.mkdir(exist_ok=True)
        failed = max(0, len(info["images"]) - MAX_IMAGES_SAVED)
        for n, src in enumerate(info["images"][:MAX_IMAGES_SAVED], 1):
            try:
                data, _, ctype = http_get(src, allowed=is_image_host, referer="https://mp.weixin.qq.com/",
                                          limit=MAX_IMAGE_BYTES, timeout=timeout)
                target = image_dir / f"{n:03d}.{image_extension(src, ctype)}"
                if target.is_symlink():
                    raise ReadError("symbolic link")
                target.write_bytes(data)
                text = text.replace(f"({src})", f"({quote(image_dir.name + '/' + target.name)})")
                saved += 1
            except (ReadError, OSError):
                failed += 1
    path.write_text(as_markdown(dict(info, text=text), 0, for_file=True) + "\n", encoding="utf-8")
    return path, saved, failed



def _run_store_browser(args, cache_ttl, max_entries, max_mb):
    """--store-browser FILE|- : store one browser-fallback result (JSON)
    into the cache. Always prints a structured JSON envelope. Exit 0
    stored or kept_existing, 2 validation, 3 write failure."""
    def fail(code, message, url="", exit_code=2):
        result = error_result(url, code, message)
        result["stored"] = False
        print(json.dumps({"source": "browser", "evidence": "FAIL",
                          "results": [result]}, ensure_ascii=False, indent=2))
        return exit_code
    try:
        if args.store_browser == "-":
            raw = sys.stdin.buffer.read(MAX_CACHE_BYTES + 1)
        else:
            raw = Path(args.store_browser).expanduser().read_bytes()
    except OSError as e:
        return fail("invalid_input", f"cannot read --store-browser file: {e}")
    if len(raw) > MAX_CACHE_BYTES:
        return fail("invalid_input", "browser result file is too large")
    try:
        data = json.loads(raw.decode("utf-8-sig"))
    except (ValueError, UnicodeDecodeError) as e:
        return fail("invalid_input", f"browser result is not valid JSON: {e}")
    url_hint = data.get("url") if isinstance(data, dict) else ""
    try:
        report = store_browser_result(
            args.cache, data, ttl_days=cache_ttl, max_entries=max_entries,
            max_mb=max_mb, force=args.refresh)
    except ReadError as e:
        return fail(e.code, str(e),
                    url_hint if isinstance(url_hint, str) else "")
    print(json.dumps({"source": "browser", "evidence": report["evidence"],
                      "results": [report]}, ensure_ascii=False, indent=2))
    if report["stored"] or report["reason"] == "kept_existing":
        return 0
    return 3


def _run_cache_admin(args, cache_ttl, max_entries, max_mb):
    """--cache-stats / --cache-prune / --cache-clear: management modes,
    mutually exclusive with reading links. Always JSON, no network."""
    if args.cache_stats:
        print(json.dumps({"source": "cache", "cache_stats": cache_stats(
            args.cache, ttl_days=cache_ttl, max_entries=max_entries,
            max_mb=max_mb)}, ensure_ascii=False, indent=2))
        return 0
    report = cache_prune(args.cache, ttl_days=cache_ttl,
                         max_entries=max_entries, max_mb=max_mb,
                         dry_run=args.dry_run, clear=args.cache_clear)
    key = "cache_clear" if args.cache_clear else "cache_prune"
    print(json.dumps({"source": "cache", key: report},
                     ensure_ascii=False, indent=2))
    return 0


def main():
    p = argparse.ArgumentParser(
        description="Read public WeChat Official Account articles (mp.weixin.qq.com) as Markdown.")
    p.add_argument("urls", nargs="*", metavar="URL", help="one or more WeChat article links")
    p.add_argument("--file", metavar="FILE",
                   help="read more links from FILE, one per line (# comments and blank lines skipped)")
    p.add_argument("--max-chars", type=int, default=30000, metavar="N",
                   help="cut each article in the output after N characters (default 30000; 0 = no limit). "
                        "Saved files always keep the whole article")
    p.add_argument("--images", action="store_true", help="keep image links in the text")
    p.add_argument("--save", metavar="FOLDER", help="also save each article as a Markdown file in FOLDER")
    p.add_argument("--download-images", action="store_true",
                   help="with --save: download the images next to the file so they still show offline")
    p.add_argument("--json", action="store_true",
                   help="print a {source, evidence, results} JSON envelope instead of Markdown")
    p.add_argument("--meta-only", action="store_true",
                   help="only title/account/author/published/cover/description (evidence PARTIAL)")
    p.add_argument("--delay", type=float, default=2.0, metavar="SECONDS",
                   help="pause between articles (default 2.0)")
    p.add_argument("--timeout", type=float, default=TIMEOUT, metavar="SECONDS",
                   help="per-request timeout, 3-30 (default 12; timeouts are not retried, "
                        "so a blocked network fails fast to the browser fallback)")
    p.add_argument("--cache", metavar="DIR",
                   help="opt-in local cache directory (off by default): successful "
                        "articles are stored there and fresh hits are served as "
                        "source=cache with no network request; failures are never cached")
    p.add_argument("--cache-ttl", type=float, default=None, metavar="DAYS",
                   help=f"cache freshness in days, >0 and <=3650 (default {CACHE_TTL_DAYS}; "
                        "needs --cache)")
    p.add_argument("--refresh", action="store_true",
                   help="with --cache: bypass the cache, re-read, and update the entry "
                        "on success; with --store-browser: force-overwrite even a "
                        "fresh script entry")
    p.add_argument("--store-browser", metavar="FILE",
                   help="with --cache: store one browser-fallback result (JSON file, "
                        "or - for stdin) into the cache as origin=browser; "
                        "mutually exclusive with reading links")
    p.add_argument("--cache-max-entries", type=int, default=None, metavar="N",
                   help=f"cache capacity in entries, 0 = unlimited "
                        f"(default {CACHE_MAX_ENTRIES}; needs --cache)")
    p.add_argument("--cache-max-mb", type=float, default=None, metavar="N",
                   help=f"cache capacity in MB, 0 = unlimited "
                        f"(default {CACHE_MAX_MB:g}; needs --cache)")
    p.add_argument("--cache-stats", action="store_true",
                   help="with --cache: report cache entries/size/age/origins "
                        "(read-only, JSON); mutually exclusive with reading links")
    p.add_argument("--cache-prune", action="store_true",
                   help="with --cache: delete expired/corrupt entries, then "
                        "least-recently-used until within capacity (JSON report)")
    p.add_argument("--cache-clear", action="store_true",
                   help="with --cache: delete ALL cache entries in DIR "
                        "(only hashed entry files; unrelated files untouched)")
    p.add_argument("--dry-run", action="store_true",
                   help="with --cache-prune/--cache-clear: report what would "
                        "be deleted, delete nothing")
    args = p.parse_args()
    if args.max_chars < 0:
        p.error("--max-chars can't be negative")
    if args.download_images and not args.save:
        p.error("--download-images needs --save FOLDER")
    if args.meta_only and args.save:
        p.error("--meta-only cannot be combined with --save (there is no body to save)")
    if not 0 <= args.delay <= 60:
        p.error("--delay must be between 0 and 60 seconds")
    if not 3 <= args.timeout <= 30:
        p.error("--timeout must be between 3 and 30 seconds")
    modes = [bool(args.store_browser), args.cache_stats,
             args.cache_prune, args.cache_clear]
    if sum(modes) > 1:
        p.error("--store-browser/--cache-stats/--cache-prune/--cache-clear "
                "are mutually exclusive")
    mode = any(modes)
    if mode and not args.cache:
        p.error("--store-browser/--cache-stats/--cache-prune/--cache-clear "
                "need --cache DIR")
    if args.dry_run and not (args.cache_prune or args.cache_clear):
        p.error("--dry-run needs --cache-prune or --cache-clear")
    if args.cache_ttl is not None and not args.cache:
        p.error("--cache-ttl needs --cache DIR")
    if args.refresh and not args.cache:
        p.error("--refresh needs --cache DIR")
    if args.refresh and (args.cache_stats or args.cache_prune or args.cache_clear):
        p.error("--refresh cannot be combined with cache management modes")
    if (args.cache_max_entries is not None or args.cache_max_mb is not None) \
            and not args.cache:
        p.error("--cache-max-entries/--cache-max-mb need --cache DIR")
    if args.cache_clear and (args.cache_ttl is not None
                             or args.cache_max_entries is not None
                             or args.cache_max_mb is not None):
        p.error("--cache-clear takes no --cache-ttl/--cache-max-* options")
    cache_ttl = CACHE_TTL_DAYS if args.cache_ttl is None else args.cache_ttl
    if args.cache and not 0 < cache_ttl <= 3650:
        p.error("--cache-ttl must be >0 and <=3650 days")
    max_entries = CACHE_MAX_ENTRIES if args.cache_max_entries is None \
        else args.cache_max_entries
    max_mb = CACHE_MAX_MB if args.cache_max_mb is None else args.cache_max_mb
    if not 0 <= max_entries <= 100000:
        p.error("--cache-max-entries must be between 0 (unlimited) and 100000")
    if not 0 <= max_mb <= 102400:
        p.error("--cache-max-mb must be between 0 (unlimited) and 102400")
    if args.cache and Path(args.cache).expanduser().is_symlink():
        p.error("--cache DIR must not be a symbolic link")
    if mode:
        if args.urls or args.file or args.save or args.meta_only \
                or args.images or args.download_images:
            p.error("cache store/management modes cannot be combined with "
                    "URLs/--file/--save/--meta-only/--images")
        if args.timeout != TIMEOUT or args.delay != 2.0 or args.max_chars != 30000:
            p.error("cache store/management modes take no "
                    "--timeout/--delay/--max-chars")
        if args.store_browser:
            sys.exit(_run_store_browser(args, cache_ttl, max_entries, max_mb))
        sys.exit(_run_cache_admin(args, cache_ttl, max_entries, max_mb))

    raw_urls = list(args.urls)
    if args.file:
        try:
            raw_urls += read_url_file(args.file)
        except OSError as e:
            p.error(f"cannot read --file: {e}")
    if not raw_urls:
        p.error("give at least one URL or --file FILE")
    urls = dedupe_urls(raw_urls)  # same article via tracking-param variants reads once
    results, failures, fetched = [], 0, 0
    batch_memory = []  # identities learned this run: short<->long reuse
    for raw in urls:
        # The other link form of an article already read in this batch
        # reuses that result: no second request, no delay.
        deduped = find_batch_duplicate(batch_memory, raw)
        if deduped is not None:
            results.append(deduped)
            continue
        # Cache hits make no request, so the anti-rate-limit pause only
        # applies before actual network fetches.
        hit = bool(args.cache and not args.refresh
                   and cache_lookup(args.cache, raw, ttl_days=cache_ttl) is not None) \
            if _valid_link(raw) else False
        if not hit:
            if fetched:
                time.sleep(args.delay)
            fetched += 1
        try:
            info = read_article_cached(
                raw, with_images=args.images or bool(args.save),
                meta_only=args.meta_only, timeout=args.timeout,
                cache_dir=args.cache, cache_ttl_days=cache_ttl,
                refresh=args.refresh, cache_max_entries=max_entries,
                cache_max_mb=max_mb)
            if args.save:
                path, saved, failed = save_article(info, args.save, args.download_images, timeout=args.timeout)
                info["saved_to"] = str(path)
                info["images_saved"], info["images_failed"] = saved, failed
                if not args.images:    # the file keeps images; the chat output stays text-only
                    info["text"] = re.sub(r"\n*!\[image \d+\]\([^)]*\)\n*", "\n\n", info["text"]).strip()
                    info["chars"] = len(info["text"])
            remember_batch_result(batch_memory, info)
            results.append(info)
        except ReadError as e:
            failures += 1
            results.append(error_result(raw, e.code, str(e), e.evidence))
        except Exception as e:   # never show a traceback to the user
            failures += 1
            results.append(error_result(
                raw, "unexpected",
                f"Unexpected problem while reading this page ({e.__class__.__name__}: {e})."))

    for r in results:  # a cut output is a partial read, say so
        if "text" in r:
            r["text"], r["cut"] = cut(r["text"], args.max_chars)
            if r["cut"] and r.get("evidence") == "PASS":
                r["evidence"] = "PARTIAL"
    if args.json:
        grades = [r.get("evidence", "FAIL") for r in results]
        overall = ("FAIL" if all(g in ("FAIL", "UNKNOWN") for g in grades)
                   else "PARTIAL" if any(g != "PASS" for g in grades) else "PASS")
        print(json.dumps({"source": envelope_source(results), "evidence": overall,
                          "results": results}, ensure_ascii=False, indent=2))
    else:
        blocks = []
        for r in results:
            if "error" in r:
                hint = ("\n   Next: open this exact URL in a real browser and pass the "
                        "human check there (source=browser); do not loop-retry this script."
                        if r["error"].get("next_action") == "browser_fallback" else "")
                blocks.append(f"❌ Couldn't read {r['url']} "
                              f"[{r['error']['code']} · evidence {r['evidence']}]\n"
                              f"   {r['error']['message']}{hint}")
                continue
            block = as_markdown(r, 0)  # text already cut above; note is in the text
            if r.get("cut"):
                block += (f"\n\n[Cut here: showing the first {len(r['text']):,} of "
                          f"{r['chars']:,} characters. Run again with --max-chars 0 "
                          "for the whole article.]")
            if r.get("saved_to"):
                extra = ""
                if args.download_images:
                    extra = f" ({r['images_saved']} images saved" + \
                            (f", {r['images_failed']} not saved and still point to WeChat" if r["images_failed"] else "") + ")"
                block += f"\n\n[Saved to {r['saved_to']}{extra}]"
            blocks.append(block)
        print("\n\n════════════════════════════════════════\n\n".join(blocks))
    if not failures:
        sys.exit(0)
    codes = [r["error"]["code"] for r in results if "error" in r]
    sys.exit(2 if all(c == "invalid_url" for c in codes) else 3)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.", file=sys.stderr)
        sys.exit(130)

#!/usr/bin/env python3
"""xpost — read and browse X/Twitter without login or an API key.

Powered by the free public mirror API (FxEmbed / fxtwitter) and Twitter's
official syndication endpoint. Standard library only — no pip install.

Usage:
  xpost.py tweet <url-or-id>                 one post, full detail (incl. X Article)
  xpost.py tweet <url-or-id> --media         one post, also download its photos
  xpost.py thread <url-or-id>                unroll a thread (FxEmbed, falls back to syndication)
  xpost.py xthread <url-or-id> [--json] [--media]   rebuild a thread via syndication + status page
  xpost.py replies <url-or-id> [--count N] [--pages N]   thread + comments (paged)
  xpost.py timeline <handle> [--count N] [--replies]
  xpost.py media <handle>                    posts with media
  xpost.py followers <handle>                list of followers
  xpost.py following <handle>                list of accounts they follow
  xpost.py user <handle>                     profile
  xpost.py trending [--count N]              trending topics
  xpost.py search <query> [--count N] [--feed latest|top|media]
                                             search posts (Nitter, falls back to FxEmbed)
  xpost.py search-users <query>              search people
  xpost.py status                            channel health check
  xpost.py batch <file>                      read many posts (one URL/id per line)

Environment:
  HTTP_PROXY / HTTPS_PROXY   honoured automatically (also Windows system proxy).

Integrated 2026-12-10 from the muse-xkit idea (not installed as a separate
skill): search now falls back to public Nitter instances when the FxEmbed
search index returns 503/empty, replies/timeline page with the FxEmbed
cursor, and `status` probes every channel. Still standard library only,
no subprocess, no login, no API key.

Integrated 2026-12-10 from the muse-tan / x-tweet-fetcher ideas (read only,
not copied): `xthread` rebuilds a thread via syndication plus the public
status page, completes note tweets and X Article bodies, follows quotes
recursively, and reports diagnostics. Still standard library only.
"""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

UA = "curl/8.0"
V1 = "https://api.fxtwitter.com"
V2 = "https://api.fxtwitter.com/2"
SYND = "https://cdn.syndication.twimg.com/tweet-result"

# Public Nitter instances for no-login X search. FxEmbed search is
# disabled upstream (503 "unavailable due to current API limitations",
# verified 2026-12-19), so this list is the effective search channel.
# Instances flip month to month — upstream zedeus/nitter was archived
# 2026-10-09 — so treat any single instance as temporary and rotate
# through the list, one try each. xcopy.uk verified working 2026-12-19;
# the rest were failing (403/429/520/no parse) that day but may recover.
NITTER_INSTANCES = [
    "xcopy.uk",
    "nitter.mie.foundation",
    "nitter.netbub.com",
    "nitter.pp.ua",
    "nitter.tiekoetter.is",
    "nitter.privacyredirect.com",
    "nitter.catsarch.com",
    "nitter.r4fo.com",
    "nitter.jaydenha.uk",
    "nitter.kareem.one",
]
NITTER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
             "Chrome/120 Safari/537.36")

TWEET_URL_RE = re.compile(
    r"(?:https?://)?(?:www\.|mobile\.)?"
    r"(?:x|twitter|fixupx|vxtwitter|fxtwitter)\.com/"
    r"([A-Za-z0-9_]{1,20})/status/(\d{1,25})", re.I)
BARE_ID_RE = re.compile(r"^\d{1,25}$")


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def get_json(url, timeout=30):
    return json.loads(get(url, timeout).decode("utf-8"))


def parse_ref(value):
    m = TWEET_URL_RE.search(value.strip())
    if m:
        handle = m.group(1)
        return (None if handle.lower() == "i" else handle), m.group(2)
    if BARE_ID_RE.match(value.strip()):
        return None, value.strip()
    return None, None


# ---------------- Nitter fallback layer ------------------------------------
# Search, timeline, media, profile and people-search fallback via public
# Nitter instances. FxEmbed search is disabled upstream and its
# profile/statuses endpoints intermittently 404, so this layer is the
# effective channel for those reads. Instances rotate; the first listed
# instance is tried alone (fast path), the rest are probed in parallel.

def _strip_html(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
          .replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " "))
    return re.sub(r"\s+", " ", s).strip()


def _parse_nitter_search(html_text):
    posts = []
    for chunk in re.split(r'class="timeline-item', html_text)[1:]:
        m_user = re.search(r'data-username="([^"]+)"', chunk)
        m_link = re.search(r'tweet-link" href="/[^"]+/status/(\d+)#m"', chunk)
        m_date = re.search(r'tweet-date"><a[^>]*title="([^"]+)"', chunk)
        m_text = re.search(r'class="tweet-content[^"]*"[^>]*>(.*?)</div>', chunk, re.S)
        if not (m_user and m_link):
            continue
        stats = {}
        for key, icon in (("replies", "icon-comment"), ("reposts", "icon-retweet"),
                          ("likes", "icon-heart"), ("views", "icon-views")):
            m = re.search(icon + r'" title=""></span>([^<]*)</div>', chunk)
            stats[key] = (m.group(1).strip() if m and m.group(1).strip() else "0")
        post = {
            "author": {"screen_name": m_user.group(1)},
            "id": m_link.group(1),
            "created_at": m_date.group(1) if m_date else "",
            "text": _strip_html(m_text.group(1) if m_text else ""),
            "url": f"https://x.com/{m_user.group(1)}/status/{m_link.group(1)}",
            "likes": stats.get("likes"),
            "reposts": stats.get("reposts"),
            "replies": stats.get("replies"),
            "views": stats.get("views"),
        }
        if 'class="pinned"' in chunk:
            post["pinned"] = True
        posts.append(post)
    return posts


def _parse_nitter_users(html_text):
    users = []
    for chunk in re.split(r'class="timeline-item', html_text)[1:]:
        if "profile-result" not in chunk:
            continue
        m_user = re.search(r'data-username="([^"]+)"', chunk)
        m_name = re.search(r'class="fullname"[^>]*>([^<]+)</a>', chunk)
        m_bio = re.search(r'class="tweet-content[^"]*"[^>]*>(.*?)</div>', chunk, re.S)
        if not m_user:
            continue
        users.append({
            "screen_name": m_user.group(1),
            "name": _strip_html(m_name.group(1)) if m_name else m_user.group(1),
            "description": _strip_html(m_bio.group(1)) if m_bio else "",
            "url": f"https://x.com/{m_user.group(1)}",
        })
    return users


def _nitter_fetch(host, path, timeout=8):
    req = urllib.request.Request(f"https://{host}{path}",
                                 headers={"User-Agent": NITTER_UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def _nitter_page(path):
    """Fetch a Nitter path from the first instance that answers with
    parseable timeline items or a profile card. Returns (html, host) or
    (None, None). The head instance goes first alone; the rest race in
    parallel so a dead list costs ~one timeout, not one per instance."""
    def usable(html):
        return bool(html) and ('class="timeline-item' in html
                                or 'class="profile-card' in html)
    errors = []
    try:
        html = _nitter_fetch(NITTER_INSTANCES[0], path)
        if usable(html):
            return html, NITTER_INSTANCES[0]
        errors.append(f"{NITTER_INSTANCES[0]}: 200 but nothing parsed")
    except Exception as e:
        errors.append(f"{NITTER_INSTANCES[0]}: {e}")
    rest = NITTER_INSTANCES[1:]
    if rest:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(5, len(rest))) as ex:
            futs = {ex.submit(_nitter_fetch, h, path): h for h in rest}
            for fut in concurrent.futures.as_completed(futs):
                host = futs[fut]
                try:
                    html = fut.result()
                except Exception as e:
                    errors.append(f"{host}: {e}")
                    continue
                if usable(html):
                    return html, host
                errors.append(f"{host}: 200 but nothing parsed")
    for err in errors:
        print(f"[nitter] {err}", file=sys.stderr)
    return None, None


def _nitter_cursor(html_text):
    curs = re.findall(r'cursor=([A-Za-z0-9%+/=_-]{10,})', html_text or "")
    return urllib.parse.unquote(curs[-1]) if curs else None


_NITTER_FEEDS = {"latest": "tweets", "top": "top", "media": "media"}


def search_nitter(query, count=20, feed="latest"):
    """Free no-login X search via public Nitter instances, paged with the
    page cursor until `count` posts are collected. Returns (posts, host)
    or ([], None)."""
    f = _NITTER_FEEDS.get(feed, "tweets")
    path = "/search?" + urllib.parse.urlencode({"f": f, "q": query})
    html, host = _nitter_page(path)
    if not html:
        return [], None
    posts, seen = [], set()
    while True:
        for post in _parse_nitter_search(html):
            if post["id"] not in seen:
                seen.add(post["id"])
                posts.append(post)
        if len(posts) >= count:
            break
        cursor = _nitter_cursor(html)
        if not cursor:
            break
        nxt = "/search?" + urllib.parse.urlencode(
            {"f": f, "q": query, "cursor": cursor})
        try:
            html = _nitter_fetch(host, nxt)
        except Exception as e:
            print(f"[nitter] {host} page 2+: {e}", file=sys.stderr)
            break
        if not _parse_nitter_search(html):
            break
    return posts[:count], host


def search_users_nitter(query, count=20):
    """People search via Nitter's users tab. Returns (users, host)."""
    path = "/search?" + urllib.parse.urlencode({"f": "users", "q": query})
    html, host = _nitter_page(path)
    if not html:
        return [], None
    return _parse_nitter_users(html)[:count], host


def nitter_timeline(handle, count=20, with_replies=False):
    """A user's recent posts from their Nitter profile page (the page
    preloads well over one screen of posts). Returns (posts, host)."""
    h = handle.lstrip("@")
    path = f"/{h}/with_replies" if with_replies else f"/{h}"
    html, host = _nitter_page(path)
    if not html:
        return [], None
    posts, seen = [], set()
    while True:
        for post in _parse_nitter_search(html):
            if post["id"] not in seen:
                seen.add(post["id"])
                posts.append(post)
        if len(posts) >= count:
            break
        cursor = _nitter_cursor(html)
        if not cursor:
            break
        try:
            html = _nitter_fetch(host, f"{path}?cursor={urllib.parse.quote(cursor)}")
        except Exception as e:
            print(f"[nitter] {host} timeline page 2+: {e}", file=sys.stderr)
            break
        if not _parse_nitter_search(html):
            break
    return posts[:count], host


def nitter_media(handle, count=20):
    """A user's media posts from their Nitter media tab."""
    h = handle.lstrip("@")
    html, host = _nitter_page(f"/{h}/media")
    if not html:
        return [], None
    posts, seen = [], set()
    for post in _parse_nitter_search(html):
        if post["id"] not in seen:
            seen.add(post["id"])
            posts.append(post)
    return posts[:count], host


def nitter_user(handle):
    """Profile snapshot from the Nitter profile card. Returns (user, host)
    or (None, None). Counts are display strings as shown on the page."""
    h = handle.lstrip("@")
    html, host = _nitter_page(f"/{h}")
    if not html:
        return None, None
    def grab(pat):
        m = re.search(pat, html, re.S)
        return _strip_html(m.group(1)) if m else None
    stats = {}
    for label, num in zip(re.findall(r'profile-stat-header[^>]*>([^<]+)', html),
                          re.findall(r'profile-stat-num[^>]*>([^<]+)', html)):
        stats[label.strip().lower()] = num.strip()
    user = {
        "screen_name": h,
        "name": grab(r'profile-card-fullname[^>]*>([^<]+)'),
        "description": grab(r'profile-bio[^>]*>(.*?)</div>'),
        "joined": grab(r'profile-joindate[^>]*>.*?<span[^>]*>([^<]+)</span>'),
        "tweets": stats.get("tweets"),
        "following": stats.get("following"),
        "followers": stats.get("followers"),
        "likes": stats.get("likes"),
        "url": f"https://x.com/{h}",
    }
    if not user["name"] and not stats:
        return None, None
    return user, host


# ---------------- v1: single post with full detail --------------------------

def _normalise_vx(d):
    """vxTwitter returns a flat object (no nested 'tweet'); map it onto
    the shape fmt_v1 expects. Verified against the live API 2026-12-16:
    before this, the vx fallback silently never matched."""
    photos, videos = [], []
    for m in d.get("media_extended") or []:
        item = {"url": m.get("url")}
        (videos if m.get("type") in ("video", "gif") else photos).append(item)
    if not photos and not videos:
        photos = [{"url": u} for u in d.get("mediaURLs") or []]
    qrt = d.get("qrt")
    return {
        "url": d.get("tweetURL"),
        "id": d.get("tweetID"),
        "text": d.get("text") or "",
        "created_at": d.get("date"),
        "likes": d.get("likes"),
        "retweets": d.get("retweets"),
        "replies": d.get("replies"),
        "author": {"name": d.get("user_name"),
                   "screen_name": d.get("user_screen_name")},
        "media": {"photos": photos, "videos": videos},
        "quote": ({"author": {"screen_name": qrt.get("user_screen_name")},
                   "text": qrt.get("text")} if isinstance(qrt, dict) else None),
    }


def _normalise_oembed(d, handle, tid):
    """Official oEmbed is a last resort: author + text + date only, no
    metrics or media. The result is PARTIAL evidence, never a full read."""
    html = d.get("html") or ""
    m = re.search(r"<p[^>]*>(.*?)</p>", html, re.S)
    text = _strip_html(re.sub(r"<br\s*/?>", "\n", m.group(1))) if m else ""
    author_url = d.get("author_url") or ""
    screen = author_url.rstrip("/").rsplit("/", 1)[-1] if author_url else handle
    return {
        "url": d.get("url") or f"https://x.com/{screen}/status/{tid}",
        "id": tid,
        "text": text,
        "created_at": None,
        "likes": None, "retweets": None, "replies": None,
        "author": {"name": d.get("author_name"), "screen_name": screen},
        "media": {},
        "_partial": "oEmbed fallback: text/author only, no metrics or media",
    }


def v1_tweet(ref):
    handle, tid = parse_ref(ref)
    if not tid:
        raise SystemExit(f"error: could not parse a tweet id from: {ref!r}")
    errors = []
    oembed_url = ("https://publish.twitter.com/oembed?omit_script=1&url="
                  + urllib.parse.quote(
                      f"https://x.com/{handle or 'i'}/status/{tid}", safe=""))
    for name, url in (
        ("fxtwitter", f"{V1}/i/status/{tid}" if not handle else f"{V1}/{handle}/status/{tid}"),
        ("vxtwitter", f"https://api.vxtwitter.com/{handle}/status/{tid}" if handle else f"https://api.vxtwitter.com/i/status/{tid}"),
        ("syndication", f"{SYND}?id={tid}&lang=en&token=a"),
        ("oembed", oembed_url),
    ):
        try:
            d = get_json(url)
            if name == "syndication":
                if d.get("__typename") == "Tweet":
                    return name, _normalise_syndication(d)
                errors.append(f"{name}: no Tweet payload")
            elif name == "vxtwitter":
                if d.get("tweetID") or d.get("text"):
                    return name, _normalise_vx(d)
                errors.append(f"{name}: empty payload")
            elif name == "oembed":
                t = _normalise_oembed(d, handle, tid)
                if t["text"]:
                    return name, t
                errors.append(f"{name}: no text in payload")
            else:
                if d.get("tweet"):
                    return name, d["tweet"]
                errors.append(f"{name}: no tweet payload")
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError) as e:
            errors.append(f"{name}: {e}")
    raise SystemExit("error: all tweet sources failed.\n  " + "\n  ".join(errors))


def _normalise_syndication(d):
    u = d.get("user") or {}
    return {
        "url": f"https://x.com/{u.get('screen_name')}/status/{d.get('id_str')}",
        "id": d.get("id_str"),
        "text": d.get("full_text") or d.get("text") or "",
        "created_at": d.get("created_at"),
        "likes": d.get("favorite_count"),
        "retweets": d.get("retweet_count"),
        "replies": d.get("conversation_count"),
        "author": {"name": u.get("name"), "screen_name": u.get("screen_name"),
                   "followers": u.get("followers_count")},
        "media": d.get("media"),
    }


def _article_text(article):
    if not article:
        return ""
    blocks = (article.get("content") or {}).get("blocks") or []
    parts = [f"### {article.get('title', '')}"]
    for b in blocks:
        parts.append(b.get("text") or "")
    return "\n\n".join(parts)


def fmt_v1(source, t):
    a = t.get("author") or {}
    lines = [
        f"### {a.get('name')} (@{a.get('screen_name')})",
        f"URL: {t.get('url')}  (source: {source})",
    ]
    if t.get("created_at"):
        lines.append(f"created: {t.get('created_at')}")
    lines.append(
        f"likes={t.get('likes')} reposts={t.get('retweets')} replies={t.get('replies')} "
        f"quotes={t.get('quotes')} bookmarks={t.get('bookmarks')} views={t.get('views')}")
    lines += ["", (t.get('text') or '').strip()]
    art = _article_text(t.get("article"))
    if art:
        lines += ["", "--- long-form post (X Article) ---", art]
    if t.get("quote"):
        q = t["quote"]
        qa = q.get("author") or {}
        lines += ["", f"> quoted @{qa.get('screen_name')}: {q.get('text')}"]
    media = t.get("media") or {}
    for key in ("videos", "photos"):
        for item in (media.get(key) or []):
            lines.append(f"media[{key}]: {item.get('url')}")
    if t.get("_partial"):
        lines.append(f"[partial] {t['_partial']}")
    return "\n".join(lines)


def _is_twimg_media_url(url):
    """Only download media from X's own image CDN over HTTPS. Media URLs
    come from mirror payloads (untrusted data); never follow them to
    local/private or arbitrary hosts."""
    try:
        p = urllib.parse.urlparse(url or "")
    except ValueError:
        return False
    host = (p.hostname or "").lower()
    return p.scheme == "https" and (host == "twimg.com" or host.endswith(".twimg.com"))


# ---------------- syndication thread builder (xthread) ---------------------
# Own implementation, stdlib only. Same public endpoints xpost already
# uses (syndication + x.com status page), no copied code.
# Integrated 2026-12-10 from the muse-tan / x-tweet-fetcher ideas (read
# only, not copied): xthread rebuilds a thread, completes note tweets
# and X Article bodies, follows quotes recursively, separates author
# thread / quoted / ancestors / replies, and reports diagnostics.
# --media downloads photos (small variant, max 20). Errors carry
# machine-readable codes. Direct-network mode and browser drivers
# were deliberately NOT taken.

SYND_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
           "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
REST_ID_RE = re.compile(r'\\?"rest_id\\?":\\?"(\d{19})\\?"')
CONV_RE = re.compile(r"conversationthread-(\d{19})")
FALLBACK_ID_RE = re.compile(r"\b2\d{18}\b")
TEXT_JSON_RE = re.compile(r'"text":"((?:[^"\\]|\\.)*)"')
EXPANDED_RE = re.compile(r'"expanded_url":"((?:[^"\\]|\\.)*)"[^{}]{0,240}?"url":"((?:[^"\\]|\\.)*)"')
MEDIA_DIR = os.environ.get("XPOST_MEDIA_DIR", "x-post-media")
MEDIA_MAX_FILES = 20


def _synd_fetch(tid):
    """Return syndication dict, {'__status': ...} for HTTP/tombstone, or None."""
    url = f"{SYND}?id={tid}&lang=en&token=0"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": SYND_UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            if r.status != 200:
                return {"__status": r.status}
            text = r.read().decode("utf-8", "replace")
    except Exception:
        return None
    if len(text) <= 2:
        return {"__status": "empty"}
    try:
        d = json.loads(text)
    except Exception:
        return None
    if isinstance(d, dict) and d.get("__typename") == "TweetTombstone":
        inner = (d.get("tombstone") or {}).get("text") or {}
        return {"__status": "tombstone", "tombstone_text": inner.get("text")}
    if not isinstance(d, dict) or not isinstance(d.get("id_str"), str) or not d["id_str"].isdigit():
        return None
    return d


def _classify_synd(j):
    if j is None:
        return {"code": "upstream_down", "kind": "transport_error"}
    st = j.get("__status")
    if isinstance(st, int):
        return {"code": "not_found" if st in (400, 404) else "upstream_down", "kind": f"http_{st}", "status": st}
    if st == "tombstone":
        return {"code": "not_found", "kind": "tombstone", "detail": j.get("tombstone_text")}
    if st == "empty":
        return {"code": "upstream_down", "kind": "empty_response"}
    return {"code": "upstream_down", "kind": "transport_error"}


def _page_html(author, tid):
    """Unauthenticated x.com status page HTML, or '' on failure."""
    url = f"https://x.com/{author}/status/{tid}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": SYND_UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8", "Accept-Language": "en"})
        with urllib.request.urlopen(req, timeout=20) as r:
            if r.status != 200:
                return ""
            ct = (r.headers.get("content-type") or "").lower()
            if ct and "html" not in ct:
                return ""
            return r.read().decode("utf-8", "replace")
    except Exception:
        return ""


def _id_key(pid):
    return (len(pid), pid)


def _synd_links(j):
    out = []
    ents = (j or {}).get("entities") or {}
    for e in list(ents.get("urls") or []) + list(ents.get("media") or []):
        if isinstance(e, dict) and e.get("url") and (e.get("expanded_url") or e.get("media_url_https")):
            out.append({"tco": e["url"], "url": e.get("expanded_url") or e.get("media_url_https")})
    return out


def _synd_photos(j):
    out = []
    for m in (j or {}).get("mediaDetails") or []:
        if isinstance(m, dict) and m.get("type") == "photo" and m.get("media_url_https"):
            info = m.get("original_info") or {}
            out.append({"url": m["media_url_https"], "width": info.get("width"), "height": info.get("height")})
    return out


def _synd_tweet(j):
    q = (j or {}).get("quoted_tweet") or {}
    quotes = []
    if q.get("id_str"):
        quotes.append({"id": str(q["id_str"]), "author": (q.get("user") or {}).get("screen_name") or "?",
                       "favorite_count": q.get("favorite_count") if isinstance(q.get("favorite_count"), int) else None,
                       "text": q.get("text") or "", "links": _synd_links(q), "media": _synd_photos(q)})
    art = (j or {}).get("article") or {}
    return {"id": j["id_str"], "author": (j.get("user") or {}).get("screen_name") or "?",
            "created_at": j.get("created_at"),
            "favorite_count": j.get("favorite_count") if isinstance(j.get("favorite_count"), int) else None,
            "text": j.get("text") or "", "is_note": "note_tweet" in j, "is_article": bool(art),
            "article_title": art.get("title"), "article_preview": art.get("preview_text"),
            "full_text": None, "parent": j.get("in_reply_to_status_id_str") or None,
            "quotes": quotes, "links": _synd_links(j), "media": _synd_photos(j)}


def _expand_links(text, links):
    out = text or ""
    for link in sorted(links, key=lambda l: -len(l["tco"])):
        if link["tco"] in out:
            out = out.replace(link["tco"], link["url"])
    return out


def _json_str(raw):
    try:
        v = json.loads(f'"{raw}"')
        return v if isinstance(v, str) else None
    except Exception:
        return None


def _note_full_text(html, truncated):
    """Recover a truncated note tweet's full text from page HTML, or None."""
    un = html.replace('\\"', '"').replace("\\\\", "\\")
    texts = []
    for m in TEXT_JSON_RE.finditer(un):
        v = _json_str(m.group(1))
        if v is not None and len(v) > len(truncated) + 20:
            texts.append(v)
    if not texts:
        return None
    key = re.sub(r"\s+", " ", truncated).strip()
    key = re.sub(r"\s*https?://t\.co/\w+\s*$", "", key, flags=re.I)
    key = re.sub(r"…\s*$", "", key).strip()[:120]
    if not key:
        return None
    starts = [t for t in texts if re.sub(r"\s+", " ", t).strip().startswith(key)]
    return max(starts, key=len) if starts else None


def _extract_json_array(text, start):
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        c = text[i]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(text[start:i + 1])
                except Exception:
                    return None
    return None


def _article_code_blocks(html):
    un = html.replace('\\"', '"').replace("\\\\", "\\")
    codes = []
    for m in re.finditer(r'class="x-article-code group', un):
        s = un.find("<pre", m.start())
        e = un.find("</pre>", s) if s >= 0 else -1
        if s < 0 or e < 0:
            continue
        import html as _h
        txt = _h.unescape(re.sub(r"<[^>]+>", "", un[s:e])).strip()
        if txt and txt not in codes:
            codes.append(txt)
    return codes


def _article_full_text(html, title, preview):
    """Rebuild an X Article body from the page's content_state blocks."""
    un = html.replace('\\"', '"').replace("\\\\", "\\")
    idx = un.find('"content_state"')
    if idx < 0:
        return None
    bidx = un.find('"blocks":', idx)
    if bidx < 0:
        return None
    start = un.find("[", bidx)
    if start < 0:
        return None
    blocks = _extract_json_array(un, start)
    if not blocks:
        return None
    parts = []
    for b in blocks:
        if not isinstance(b, dict):
            continue
        btype = b.get("type") or "unstyled"
        text = b.get("text") or ""
        if btype == "atomic":
            parts.append(("atomic", None))
            continue
        if not text.strip():
            continue
        parts.append(("text", f"## {text}" if btype.startswith("header") else text))
    texts = [v for k, v in parts if k == "text"]
    if not texts:
        return None
    if preview:
        plain = re.sub(r"^## ", "", "\n\n".join(texts), flags=re.M)
        if not re.sub(r"\s+", " ", plain).strip().startswith(re.sub(r"\s+", " ", preview).strip()[:40]):
            return None
    codes = _article_code_blocks(html)
    atomic_at = [i for i, (k, _) in enumerate(parts) if k == "atomic"]
    if len(codes) == 1 and atomic_at:
        parts[atomic_at[-1]] = ("text", f"```\n{codes[0]}\n```")
    elif codes:
        for code in codes:
            parts.append(("text", f"```\n{code}\n```"))
    body = "\n\n".join(v for k, v in parts if k == "text")
    if title and re.sub(r"\s+", " ", title).strip() not in re.sub(r"\s+", " ", body):
        body = f"# {title}\n\n{body}"
    return body


def _candidates(html, known, min_id):
    primary = REST_ID_RE.findall(html) + CONV_RE.findall(html)
    found = list(dict.fromkeys(primary))
    if found:
        return sorted((c for c in found if _id_key(c) > _id_key(min_id) and c not in known), key=_id_key)
    return sorted((c for c in dict.fromkeys(FALLBACK_ID_RE.findall(html)) if _id_key(c) > _id_key(min_id) and c not in known), key=_id_key)


def _download_media(posts):
    """Download photos (small variant) for posts. Returns (files_total, notes)."""
    total, failed, capped = 0, 0, False
    for p in posts:
        files = []
        for i, m in enumerate(p.get("media") or []):
            if total >= MEDIA_MAX_FILES:
                capped = True
                break
            url = m["url"]
            if not _is_twimg_media_url(url):
                failed += 1
                continue
            ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp"):
                ext = ".jpg"
            path = os.path.join(MEDIA_DIR, p["id"], f"{i + 1}-small{ext}")
            if not (os.path.isfile(path) and os.path.getsize(path) > 0):
                try:
                    req = urllib.request.Request(url + "?name=small", headers={"User-Agent": SYND_UA, "Accept": "image/*,*/*"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        if r.status != 200:
                            failed += 1
                            continue
                        body = r.read()
                    if not body or len(body) > 20 * 1024 * 1024:
                        failed += 1
                        continue
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    with open(path, "wb") as fh:
                        fh.write(body)
                except Exception:
                    failed += 1
                    continue
            total += 1
            files.append({"type": "photo", "width": m.get("width"), "height": m.get("height"),
                          "path": path, "url": url, "medium_url": url + "?name=medium"})
        if files:
            p["media_files"] = files
    notes = []
    if capped:
        notes.append(f"media download stopped after {MEDIA_MAX_FILES} files (run cap); later images were not fetched.")
    if failed:
        notes.append(f"{failed} image(s) could not be downloaded.")
    return total, notes


def build_synd_thread(start_id):
    """Build an author thread via syndication + status pages.

    Returns dict with posts, ancestors, replies, quoted, diagnostics.
    Raises SystemExit(3) with an error dict when the start post is unavailable.
    """
    posts, known, pages = [], set(), {}
    cur = start_id
    while cur and cur not in known and len(posts) < 500:
        known.add(cur)
        j = _synd_fetch(cur)
        if not j or "__status" in j:
            if cur == start_id and not posts:
                raise SystemExit(json.dumps({"start_id": start_id, "error": _classify_synd(j)}, ensure_ascii=False))
            break
        posts.append(_synd_tweet(j))
        cur = posts[-1]["parent"]
    if not posts:
        raise SystemExit(json.dumps({"start_id": start_id, "error": {"code": "upstream_down", "kind": "transport_error"}}, ensure_ascii=False))
    posts.sort(key=lambda p: _id_key(p["id"]))
    root_author = posts[0]["author"]
    ancestors = [p for p in posts if p["author"] != root_author]
    if ancestors:
        posts = [p for p in posts if p["author"] == root_author]

    def load_page(pid, author):
        key = f"{author}/{pid}"
        if key not in pages:
            pages[key] = _page_html(author, pid)
        return pages[key]

    start_post = next((p for p in posts if p["id"] == start_id), None) or next((p for p in ancestors if p["id"] == start_id), None)
    start_html = load_page(start_id, start_post["author"]) if start_post else ""
    start_page_ok = bool(start_html)
    replies, excluded = [], 0
    for hop in range(12):
        if not posts:
            break
        newest = max(posts, key=lambda p: _id_key(p["id"]))["id"]
        html = load_page(newest, posts[0]["author"])
        cands = _candidates(html, known, newest) if html else []
        if not cands:
            break
        added = 0
        for pid in cands:
            j = _synd_fetch(pid)
            if not j or "__status" in j:
                excluded += 1
                known.add(pid)
                continue
            p = _synd_tweet(j)
            if p["author"] == posts[0]["author"] and p["parent"] and any(q["id"] == p["parent"] for q in posts):
                posts.append(p)
                known.add(pid)
                added += 1
            elif p["parent"] and p["parent"] in known:
                replies.append(p)
                known.add(pid)
            else:
                excluded += 1
                known.add(pid)
        if not added:
            break
    if start_html:
        for pid in _candidates(start_html, known, "0"):
            j = _synd_fetch(pid)
            if not j or "__status" in j:
                excluded += 1
                known.add(pid)
                continue
            p = _synd_tweet(j)
            if p["parent"] and p["parent"] in known:
                replies.append(p)
                known.add(pid)
            else:
                excluded += 1
                known.add(pid)
    uncompleted = 0
    for p in posts:
        if p["is_article"]:
            html = load_page(p["id"], p["author"])
            full = _article_full_text(html, p["article_title"], p["article_preview"]) if html else None
            if full:
                p["full_text"] = full
            else:
                uncompleted += 1
            continue
        if not p["is_note"]:
            continue
        html = load_page(p["id"], p["author"])
        full = _note_full_text(html, p["text"]) if html else None
        if full and len(full) > len(p["text"]):
            p["full_text"] = full
        else:
            uncompleted += 1
    posts.sort(key=lambda p: _id_key(p["id"]))
    replies.sort(key=lambda p: _id_key(p["id"]))
    quoted, info, order, done = [], {}, [], set()
    for p in posts:
        for q in p["quotes"]:
            if q["id"] not in info:
                info[q["id"]] = {"q": q, "quote_of": p["id"]}
                order.append(q["id"])
    i = 0
    while i < len(order):
        qid = order[i]
        i += 1
        if qid in done:
            continue
        done.add(qid)
        j = _synd_fetch(qid)
        if j and "__status" not in j:
            entry = info.get(qid)
            if entry:
                entry["q"]["author"] = (j.get("user") or {}).get("screen_name") or entry["q"]["author"]
                entry["q"]["text"] = j.get("text") or entry["q"]["text"]
                entry["q"]["links"] = _synd_links(j)
                entry["q"]["media"] = _synd_photos(j)
            qt = j.get("quoted_tweet") or {}
            if qt.get("id_str") and str(qt["id_str"]) not in info:
                nid = str(qt["id_str"])
                info[nid] = {"q": {"id": nid, "author": (qt.get("user") or {}).get("screen_name") or "?",
                                   "favorite_count": qt.get("favorite_count") if isinstance(qt.get("favorite_count"), int) else None,
                                   "text": qt.get("text") or "", "links": _synd_links(qt), "media": _synd_photos(qt)}, "quote_of": qid}
                order.append(nid)
    post_ids = {p["id"] for p in posts}
    for qid in order:
        if qid in post_ids or any(c["id"] == qid for c in quoted):
            continue
        if qid in info:
            quoted.append({**info[qid]["q"], "quote_of": info[qid]["quote_of"]})
    chain_ok = all(idx == 0 or any(q["id"] == p["parent"] for q in posts) for idx, p in enumerate(posts))
    return {"start_id": start_id, "root_id": posts[0]["id"] if posts else None,
            "author": posts[0]["author"] if posts else None, "posts": posts,
            "ancestors": ancestors, "replies": replies, "quoted": quoted,
            "excluded": excluded,
            "diagnostics": {"chain_ok": chain_ok,
                            "start_included": any(p["id"] == start_id for p in posts + ancestors + replies),
                            "notes_completed": sum(1 for p in posts if p.get("full_text")),
                            "tco_remaining": 0, "start_page_ok": start_page_ok,
                            "uncompleted_longform": uncompleted}}


def _post_text(p):
    return _expand_links(p.get("full_text") or p["text"], p["links"])


def _fav(p):
    n = p.get("favorite_count")
    return f" · fav {n}" if isinstance(n, int) else ""


def render_synd_thread(t, media_notes=None):
    head = f"[x-thread] @{t['posts'][0]['author']} / {len(t['posts'])} posts / root={t['posts'][0]['id']} / start={t['start_id']}"
    lines = [head]
    for i, p in enumerate(t["posts"]):
        lines += ["", f"{i + 1}. {p['id']} · {p.get('created_at') or '?'}{_fav(p)}", _post_text(p)]
        for f in p.get("media_files") or []:
            dims = f"{f['width']}x{f['height']}" if f.get("width") and f.get("height") else ""
            lines.append(f"[media] photo {dims} -> {f['path']}".replace("  ", " "))
    if t["quoted"]:
        lines += ["", f"[x-thread] quoted by the thread ({len(t['quoted'])}):"]
        for q in t["quoted"]:
            lines.append(f"- {q['id']} · @{q['author']} · quoted by {q['quote_of']}{_fav(q)}")
            lines.append(f"  {_expand_links(q['text'], q['links']).replace(chr(10), ' ')}")
    if t["ancestors"]:
        lines += ["", f"[x-thread] start path between the start post and the root, by other authors ({len(t['ancestors'])}):"]
        for p in t["ancestors"]:
            lines.append(f"- {p['id']} · @{p['author']} · {p.get('created_at') or '?'}{_fav(p)} → {p['parent'] or '-'}")
            lines.append(f"  {_post_text(p).replace(chr(10), ' ')}")
    if t["replies"]:
        lines += ["", f"[x-thread] replies by others ({len(t['replies'])}):"]
        for p in t["replies"]:
            lines.append(f"- {p['id']} · @{p['author']} · {p.get('created_at') or '?'} → {p['parent']}")
            lines.append(f"  {_post_text(p).replace(chr(10), ' ')}")
    notes = []
    if not t["diagnostics"]["start_page_ok"]:
        notes.append("the start post's page could not be fetched, so the continuation, the replies and long-form completion may be missing. The posts above come from syndication and are complete as far as they go.")
    if t["diagnostics"]["uncompleted_longform"]:
        notes.append(f"{t['diagnostics']['uncompleted_longform']} long-form post(s) could not be completed from their pages, so their text may be truncated.")
    if t["replies"]:
        notes.append("the reply list shows only what the public page exposes without a login, so its count is a floor, not a total.")
    notes += (media_notes or [])
    if notes:
        lines += ["", "[x-thread] notes:"]
        lines += [f"- {n}" for n in notes]
    return "\n".join(lines)


def _synd_json(t):
    def shape(p, fav=True):
        d = {"id": p["id"], "author": p["author"], "created_at": p.get("created_at"),
             "text": _post_text(p), "is_note": p["is_note"], "is_article": p.get("is_article", False),
             "article_title": p.get("article_title"), "note_completed": bool(p.get("full_text")),
             "parent": p["parent"], "url": f"https://x.com/{p['author']}/status/{p['id']}"}
        if fav and isinstance(p.get("favorite_count"), int):
            d["favorite_count"] = p["favorite_count"]
        if p.get("media_files"):
            d["media"] = p["media_files"]
        return d
    t["diagnostics"]["tco_remaining"] = len(re.findall(r"https://t\.co/\w+", render_synd_thread(t)))
    return {"start_id": t["start_id"], "root_id": t["root_id"], "author": t["author"],
            "posts": [shape(p) for p in t["posts"]],
            "ancestors": [shape(p) for p in t["ancestors"]],
            "replies": [shape(p, fav=False) for p in t["replies"]],
            "quoted": [{"id": q["id"], "author": q["author"], "text": _expand_links(q["text"], q["links"]),
                        "quote_of": q["quote_of"], "url": f"https://x.com/{q['author']}/status/{q['id']}"} for q in t["quoted"]],
            "excluded": t["excluded"], "diagnostics": t["diagnostics"]}


# ---------------- v2: browse endpoints --------------------------------------

def _status_line(s, full=False):
    a = s.get("author") or {}
    txt = (s.get("text") or "").strip().replace("\n", " ")
    head = f"@{a.get('screen_name', '?')}"
    meta = []
    for k in ("likes", "reposts", "replies", "bookmarks"):
        if s.get(k) is not None:
            meta.append(f"{k}={s[k]}")
    if s.get("created_at"):
        meta.append(str(s["created_at"])[:16])
    if s.get("pinned"):
        meta.append("pinned")
    line = f"{head} ({s.get('id')})"
    if meta:
        line += "  [" + ", ".join(meta) + "]"
    line += f"\n    {txt if full else txt[:200]}"
    return line


def _cursor_hint(d):
    c = d.get("cursor") or {}
    if c.get("bottom"):
        return f"(more available: --cursor {c['bottom']})"
    return ""


def cmd_tweet(args):
    source, t = v1_tweet(args.ref)
    # Long-form completion: if the FxEmbed article body is empty, rebuild it
    # from the public status page; if the text looks truncated, try the page.
    handle, tid = parse_ref(args.ref)
    author = ((t.get("author") or {}).get("screen_name") or handle or "")
    if tid and author:
        if t.get("article") and not _article_text(t.get("article")).strip():
            html = _page_html(author, tid)
            full = _article_full_text(html, (t["article"] or {}).get("title"), (t["article"] or {}).get("preview_text")) if html else None
            if full:
                t["article"]["content"] = {"blocks": [{"text": full}]}
        elif (t.get("text") or "").rstrip().endswith("…"):
            html = _page_html(author, tid)
            full = _note_full_text(html, t["text"]) if html else None
            if full:
                t["text"] = full
    if getattr(args, "media", False):
        photos = ((t.get("media") or {}).get("photos") or [])
        saved = []
        for i, item in enumerate(photos[:MEDIA_MAX_FILES]):
            url = item.get("url")
            if not url or not _is_twimg_media_url(url):
                continue
            ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp"):
                ext = ".jpg"
            path = os.path.join(MEDIA_DIR, str(t.get("id") or tid), f"{i + 1}-small{ext}")
            if not (os.path.isfile(path) and os.path.getsize(path) > 0):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": SYND_UA, "Accept": "image/*,*/*"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        body = r.read()
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    with open(path, "wb") as fh:
                        fh.write(body)
                except Exception:
                    continue
            saved.append(path)
        t["_media_files"] = saved
    if args.json:
        print(json.dumps({"source": source,
                          "evidence": "PARTIAL" if t.get("_partial") else "PASS",
                          "post": t}, ensure_ascii=False, indent=2))
    else:
        print(fmt_v1(source, t))
        for path in t.get("_media_files") or []:
            print(f"[media] photo -> {path}")


def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(text)


def _fail(args, message, code=1):
    if getattr(args, "json", False):
        print(json.dumps({"source": None, "evidence": "FAIL",
                          "error": message}, ensure_ascii=False, indent=2))
    else:
        print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def _compact_status(s):
    a = s.get("author") or {}
    media = s.get("media") or {}
    urls = [it.get("url") for key in ("videos", "photos")
            for it in (media.get(key) or []) if isinstance(it, dict) and it.get("url")]
    out = {
        "id": s.get("id"),
        "url": s.get("url") or (f"https://x.com/{a.get('screen_name')}/status/{s.get('id')}"
                                if a.get("screen_name") and s.get("id") else None),
        "author": {"name": a.get("name"), "screen_name": a.get("screen_name")},
        "created_at": s.get("created_at"),
        "text": s.get("text"),
        "likes": s.get("likes"),
        "reposts": s.get("reposts") if s.get("reposts") is not None else s.get("retweets"),
        "replies": s.get("replies"),
        "views": s.get("views"),
    }
    if urls:
        out["media"] = urls
    if s.get("pinned"):
        out["pinned"] = True
    return out


def _fx_get(path, retries=1):
    """GET an FxEmbed v2 path, retrying transient 404/5xx once. Raises the
    last error; callers fall back or fail cleanly."""
    last = None
    for attempt in range(retries + 1):
        try:
            return get_json(f"{V2}{path}")
        except urllib.error.HTTPError as e:
            last = e
            if e.code not in (404, 500, 502, 503) or attempt == retries:
                raise
            time.sleep(2)
        except Exception as e:
            last = e
            if attempt == retries:
                raise
            time.sleep(2)
    raise last


def cmd_xthread(args):
    handle, tid = parse_ref(args.ref)
    if not tid:
        _fail(args, f"not an X status URL or post ID: {args.ref}", code=2)
    try:
        t = build_synd_thread(tid)
    except SystemExit as e:
        # Syndication is down/blocked (403 since 2026-12-19 checks): fall
        # back to the FxEmbed thread so xthread still returns the posts,
        # labelled PARTIAL because ancestors/quotes are not separated.
        print(f"[xthread] syndication failed ({e}); falling back to fxembed thread",
              file=sys.stderr)
        try:
            d = _fx_get(f"/thread/{tid}")
            thread = d.get("thread") or []
        except Exception as fx_e:
            _fail(args, f"xthread unavailable: syndication failed ({e}) and "
                        f"fxembed failed ({fx_e})", code=3)
        if not thread:
            _fail(args, f"xthread unavailable: syndication failed ({e}) and "
                        f"fxembed returned no posts", code=3)
        text = (f"thread: {len(thread)} posts (via fxembed; syndication down)\n"
                + "\n\n".join(_status_line(s, full=True) for s in thread))
        _emit(args, {"source": "fxembed", "evidence": "PARTIAL",
                     "note": "syndication down; fxembed thread fallback, "
                             "ancestors/quotes not separated",
                     "posts": [_compact_status(s) for s in thread]}, text)
        return
    media_notes = []
    if getattr(args, "media", False):
        _total, media_notes = _download_media(list(t["posts"]) + list(t["ancestors"]) + list(t["quoted"]))
    if getattr(args, "json", False):
        payload = _synd_json(t)
        diag = payload.get("diagnostics") or {}
        payload["source"] = "syndication"
        payload["evidence"] = "PASS" if diag.get("chain_ok") and not diag.get("uncompleted_longform") else "PARTIAL"
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render_synd_thread(t, media_notes))


def cmd_thread(args):
    handle, tid = parse_ref(args.ref)
    if not tid:
        _fail(args, f"not an X status URL or post ID: {args.ref}", code=2)
    try:
        d = _fx_get(f"/thread/{tid}")
        thread = d.get("thread") or []
    except Exception as e:
        print(f"[thread] fxembed failed ({e}); falling back to syndication thread", file=sys.stderr)
        thread = []
    if not thread:
        if getattr(args, "json", False) or getattr(args, "media", False):
            return cmd_xthread(args)
        print("[thread] fxembed returned no posts; falling back to syndication thread", file=sys.stderr)
        return cmd_xthread(args)
    text = f"thread: {len(thread)} posts\n" + "\n\n".join(
        _status_line(s, full=True) for s in thread)
    _emit(args, {"source": "fxembed", "evidence": "PARTIAL",
                 "posts": [_compact_status(s) for s in thread]}, text)


def cmd_replies(args):
    handle, tid = parse_ref(args.ref)
    if not tid:
        _fail(args, f"not an X status URL or post ID: {args.ref}", code=2)
    root = None
    thread = []
    replies = []
    cursor = getattr(args, "cursor", None)
    pages = 0
    try:
        while len(replies) < args.count and pages < args.pages:
            q = {"count": min(50, args.count - len(replies))}
            if cursor:
                q["cursor"] = cursor
            d = _fx_get(f"/conversation/{tid}?{urllib.parse.urlencode(q)}")
            if root is None:
                root = d.get("status")
                thread = d.get("thread") or []
            batch = d.get("replies") or []
            replies.extend(batch)
            cursor = ((d.get("cursor") or {}).get("bottom"))
            pages += 1
            if not batch or not cursor:
                break
            time.sleep(0.5)
    except Exception as e:
        _fail(args, f"replies for {tid} unavailable: fxembed conversation failed ({e})", code=3)
    shown = replies[:args.count]
    lines = [f"### ROOT POST: {_status_line(root, full=True) if root else '(unknown)'}\n"]
    if thread:
        lines.append(f"--- thread ({len(thread)}) ---")
        lines += [_status_line(s, full=True) + "\n" for s in thread]
    lines.append(f"--- replies ({len(shown)} shown, {pages} page(s)) ---")
    lines += [_status_line(s, full=True) + "\n" for s in shown]
    if cursor:
        lines.append(f"(more replies available: --cursor {cursor})")
    _emit(args, {"source": "fxembed", "evidence": "PARTIAL",
                 "root": _compact_status(root) if root else None,
                 "thread": [_compact_status(s) for s in thread],
                 "replies": [_compact_status(s) for s in shown],
                 "cursor": cursor}, "\n".join(lines))


def cmd_timeline(args):
    h = args.handle.lstrip("@")
    res, cursor, fx_error = [], getattr(args, "cursor", None), None
    try:
        while len(res) < args.count:
            q = urllib.parse.urlencode({
                "count": min(50, args.count - len(res) + 10),
                "with_replies": "1" if args.replies else "0",
                **({"cursor": cursor} if cursor else {}),
            })
            d = _fx_get(f"/profile/{urllib.parse.quote(h)}/statuses?{q}")
            batch = d.get("results") or []
            if not batch:
                break
            res.extend(batch)
            cursor = ((d.get("cursor") or {}).get("bottom"))
            if not cursor:
                break
            time.sleep(0.5)
    except Exception as e:
        fx_error = e
    if res:
        shown = res[:args.count]
        text = f"@{h}: {len(shown)} posts (via fxembed)\n" + "\n".join(
            _status_line(s) for s in shown)
        if cursor:
            text += f"\n(more available: --cursor {cursor})"
        _emit(args, {"source": "fxembed", "evidence": "PARTIAL", "handle": h,
                     "posts": [_compact_status(s) for s in shown],
                     "cursor": cursor}, text)
        return
    print(f"[timeline] fxembed failed ({fx_error}); trying Nitter profile", file=sys.stderr)
    posts, host = nitter_timeline(h, args.count, with_replies=args.replies)
    if posts:
        text = f"@{h}: {len(posts)} posts (via nitter/{host})\n" + "\n".join(
            _status_line(s) for s in posts)
        _emit(args, {"source": f"nitter/{host}", "evidence": "PARTIAL",
                     "handle": h, "posts": [_compact_status(s) for s in posts],
                     "cursor": None}, text)
        return
    _fail(args, f"timeline for @{h} unavailable: fxembed failed ({fx_error}) "
                f"and no Nitter instance answered", code=3)


def cmd_media(args):
    h = args.handle.lstrip("@")
    cursor = getattr(args, "cursor", None)
    q = {"count": args.count, **({"cursor": cursor} if cursor else {})}
    try:
        d = _fx_get(f"/profile/{urllib.parse.quote(h)}/media?{urllib.parse.urlencode(q)}")
        res = (d.get("results") or [])[:args.count]
        nxt = ((d.get("cursor") or {}).get("bottom"))
        if res:
            text = f"@{h} media: {len(res)} posts (via fxembed)\n" + "\n".join(
                _status_line(s) for s in res)
            if nxt:
                text += f"\n(more available: --cursor {nxt})"
            _emit(args, {"source": "fxembed", "evidence": "PARTIAL", "handle": h,
                         "posts": [_compact_status(s) for s in res],
                         "cursor": nxt}, text)
            return
        fx_error = "fxembed returned no media posts"
    except Exception as e:
        fx_error = e
    print(f"[media] fxembed failed ({fx_error}); trying Nitter media tab", file=sys.stderr)
    posts, host = nitter_media(h, args.count)
    if posts:
        text = f"@{h} media: {len(posts)} posts (via nitter/{host})\n" + "\n".join(
            _status_line(s) for s in posts)
        _emit(args, {"source": f"nitter/{host}", "evidence": "PARTIAL",
                     "handle": h, "posts": [_compact_status(s) for s in posts],
                     "cursor": None}, text)
        return
    _fail(args, f"media for @{h} unavailable: fxembed failed ({fx_error}) "
                f"and no Nitter instance answered", code=3)


def _people_list(args, which):
    h = args.handle.lstrip("@")
    cursor = getattr(args, "cursor", None)
    q = {"count": args.count, **({"cursor": cursor} if cursor else {})}
    try:
        d = _fx_get(f"/profile/{urllib.parse.quote(h)}/{which}?{urllib.parse.urlencode(q)}")
    except Exception as e:
        _fail(args, f"{which} for @{h} unavailable: fxembed failed ({e})", code=3)
    users = [(it.get("user") or it) for it in (d.get("results") or [])][:args.count]
    nxt = ((d.get("cursor") or {}).get("bottom"))
    lines = [f"@{h} {which}: {len(users)} (via fxembed)"]
    lines += [f"  @{u.get('screen_name')}  {u.get('name')}  "
              f"followers={u.get('followers')} following={u.get('following')}"
              for u in users]
    if nxt:
        lines.append(f"(more available: --cursor {nxt})")
    _emit(args, {"source": "fxembed", "evidence": "PARTIAL", "handle": h,
                 which: users, "cursor": nxt}, "\n".join(lines))


def cmd_followers(args):
    _people_list(args, "followers")


def cmd_following(args):
    _people_list(args, "following")


def cmd_user(args):
    h = args.handle.lstrip("@")
    try:
        d = _fx_get(f"/profile/{urllib.parse.quote(h)}")
        user = d.get("user") or d
        if user:
            _emit(args, {"source": "fxembed", "evidence": "PASS", "user": user},
                  json.dumps(user, ensure_ascii=False, indent=2))
            return
        fx_error = "fxembed returned no user"
    except Exception as e:
        fx_error = e
    print(f"[user] fxembed failed ({fx_error}); trying Nitter profile card", file=sys.stderr)
    user, host = nitter_user(h)
    if user:
        _emit(args, {"source": f"nitter/{host}", "evidence": "PARTIAL", "user": user},
              json.dumps(user, ensure_ascii=False, indent=2))
        return
    _fail(args, f"user @{h} unavailable: fxembed failed ({fx_error}) "
                f"and no Nitter instance answered", code=3)


def cmd_trending(args):
    try:
        d = _fx_get(f"/trends?count={args.count}")
    except Exception as e:
        _fail(args, f"trending unavailable: fxembed failed ({e})", code=3)
    trends = (d.get("trends") or [])[:args.count]
    if not trends:  # trends endpoint intermittently returns an empty list
        time.sleep(2)
        try:
            d = _fx_get(f"/trends?count={args.count}")
            trends = (d.get("trends") or [])[:args.count]
        except Exception:
            pass
    text = "\n".join(f"- {t.get('name')}  ({t.get('context', '')})" for t in trends)
    _emit(args, {"source": "fxembed", "evidence": "PARTIAL", "trends": trends}, text)


def cmd_search(args):
    # Nitter first: FxEmbed search is disabled upstream (503), so trying it
    # first only adds latency. It remains the fallback if Nitter is down
    # and FxEmbed search ever comes back.
    posts, host = search_nitter(args.query, args.count, feed=args.feed)
    if posts:
        text = f"search '{args.query}': {len(posts)} results (via nitter/{host})\n" + "\n".join(
            _status_line(s) + f"\n    {s['url']}" for s in posts)
        _emit(args, {"source": f"nitter/{host}", "evidence": "PARTIAL",
                     "query": args.query, "feed": args.feed,
                     "results": [_compact_status(s) for s in posts]}, text)
        return
    print("[search] no Nitter instance answered; trying FxEmbed", file=sys.stderr)
    q = urllib.parse.urlencode({"q": args.query, "count": args.count, "feed": args.feed})
    try:
        d = get_json(f"{V2}/search?{q}")
        res = [_compact_status(it.get("status") or it) for it in (d.get("results") or [])]
    except Exception as e:
        _fail(args, f"search unavailable: no Nitter instance answered and "
                    f"fxembed failed ({e}); this is not zero results", code=3)
    if res:
        text = f"search '{args.query}': {len(res)} results (via fxembed)\n" + "\n".join(
            _status_line(s) for s in res)
        _emit(args, {"source": "fxembed", "evidence": "PARTIAL",
                     "query": args.query, "feed": args.feed, "results": res}, text)
        return
    _fail(args, "search unavailable: no Nitter instance answered and fxembed "
                "returned no results; this is not zero results", code=3)


def cmd_search_users(args):
    users, host = search_users_nitter(args.query, args.count)
    if users:
        text = f"people search '{args.query}': {len(users)} results (via nitter/{host})\n" + "\n".join(
            f"  @{u['screen_name']}  {u['name']}" for u in users)
        _emit(args, {"source": f"nitter/{host}", "evidence": "PARTIAL",
                     "query": args.query, "users": users}, text)
        return
    cursor = getattr(args, "cursor", None)
    q = {"q": args.query, "count": args.count,
         **({"cursor": cursor} if cursor else {})}
    try:
        d = get_json(f"{V2}/search/users?{urllib.parse.urlencode(q)}")
        found = [(it.get("user") or it) for it in (d.get("results") or [])][:args.count]
        nxt = ((d.get("cursor") or {}).get("bottom"))
    except Exception as e:
        _fail(args, f"people search unavailable: no Nitter instance answered and "
                    f"fxembed failed ({e}); this is not zero results", code=3)
    text = f"people search '{args.query}': {len(found)} results (via fxembed)\n" + "\n".join(
        f"  @{u.get('screen_name')}  {u.get('name')}  followers={u.get('followers')}"
        for u in found)
    if nxt:
        text += f"\n(more available: --cursor {nxt})"
    _emit(args, {"source": "fxembed", "evidence": "PARTIAL", "query": args.query,
                 "users": found, "cursor": nxt}, text)


def _probe(label, fn, expect_down=False):
    t0 = time.time()
    try:
        ok, detail = fn()
    except Exception as e:
        ok, detail = False, str(e)[:120]
    if expect_down and not ok:
        status = "DISABLED"
    else:
        status = "OK" if ok else "DOWN"
    return {"channel": label, "status": status, "detail": detail,
            "seconds": round(time.time() - t0, 1)}


def _synd_probe():
    d = _synd_fetch("20") or {}
    return bool(d.get("id_str")), "tweet payload" if d.get("id_str") else "no payload"


def channel_status():
    """Probe every channel in parallel; returns a list of dicts."""
    def http_ok(url, ua=UA):
        def f():
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=10) as r:
                r.read(2048)
                return r.status == 200, f"HTTP {r.status}"
        return f
    def nit():
        posts, host = search_nitter("bitcoin", 3)
        return bool(posts), f"{host}: {len(posts)} tweets" if posts else "no instance answered"
    probes = [
        ("fxtwitter-v1", http_ok(f"{V1}/jack/status/20"), False),
        ("fxembed-status", http_ok(f"{V2}/status/20"), False),
        ("fxembed-conversation", http_ok(f"{V2}/conversation/20?count=1"), False),
        ("fxembed-statuses", http_ok(f"{V2}/profile/jack/statuses?count=3&with_replies=1"), False),
        ("fxembed-profile", http_ok(f"{V2}/profile/jack"), False),
        ("fxembed-trends", http_ok(f"{V2}/trends?count=1"), False),
        ("fxembed-search", http_ok(f"{V2}/search?q=test&count=1"), True),
        ("vxtwitter", http_ok("https://api.vxtwitter.com/jack/status/20"), False),
        ("syndication", _synd_probe, False),
        ("oembed", http_ok("https://publish.twitter.com/oembed?omit_script=1&url="
                           + urllib.parse.quote("https://x.com/jack/status/20", safe="")), False),
        ("nitter-search", nit, False),
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(probes)) as ex:
        return list(ex.map(lambda p: _probe(p[0], p[1], expect_down=p[2]), probes))


def cmd_status(args):
    rows = channel_status()
    lines = ["xpost channel health:"]
    for r in rows:
        note = " (known upstream-disabled)" if r["status"] == "DISABLED" else ""
        lines.append(f"{r['status']:<8} {r['channel']:<24} {r['detail']}  ({r['seconds']}s){note}")
    _emit(args, {"source": "probe", "evidence": "PASS", "channels": rows},
          "\n".join(lines))


def cmd_batch(args):
    refs = [ln.strip() for ln in open(args.file, encoding="utf-8")
            if ln.strip() and not ln.strip().startswith("#")]
    # Dedup by post id (falling back to the raw ref), preserving order;
    # duplicates reuse the first result instead of refetching.
    keys, unique = [], []
    for ref in refs:
        _h, tid = parse_ref(ref)
        key = tid or ref
        keys.append(key)
        if key not in [k for k, _ in unique]:
            unique.append((key, ref))
    def fetch(item):
        key, ref = item
        try:
            source, t = v1_tweet(ref)
            return key, {"ref": ref, "source": source,
                         "evidence": "PARTIAL" if t.get("_partial") else "PASS",
                         "post": t}
        except SystemExit as e:
            return key, {"ref": ref, "source": None, "evidence": "FAIL",
                         "error": str(e)}
        except Exception as e:  # one bad ref must not sink the batch
            return key, {"ref": ref, "source": None, "evidence": "FAIL",
                         "error": f"{type(e).__name__}: {e}"}
    jobs = max(1, getattr(args, "jobs", 4))
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
        results = dict(ex.map(fetch, unique))
    ordered = [results[k] for k in keys]
    if getattr(args, "json", False):
        print(json.dumps({"source": "batch", "evidence": "PARTIAL",
                          "results": ordered}, ensure_ascii=False, indent=2))
        return
    blocks = []
    for r in ordered:
        if r["evidence"] == "FAIL":
            blocks.append(f"[{r['ref']}] -> {r['error']}")
        else:
            blocks.append(fmt_v1(r["source"], r["post"]))
    print(("\n" + "-" * 72 + "\n").join(blocks))


def main(argv=None):
    p = argparse.ArgumentParser(prog="xpost", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text, **kw):
        sp = sub.add_parser(name, help=help_text)
        sp.add_argument("--json", action="store_true",
                        help="machine-readable JSON envelope (source/evidence/...)")
        return sp

    t = add("tweet", "one post, full detail")
    t.add_argument("ref")
    t.add_argument("--media", action="store_true", help="also download the post's photos")
    t.set_defaults(fn=cmd_tweet)

    th = add("thread", "unroll a thread")
    th.add_argument("ref")
    th.add_argument("--media", action="store_true", help="also download thread photos (syndication path)")
    th.set_defaults(fn=cmd_thread)

    xt = add("xthread", "rebuild a thread via syndication + status page")
    xt.add_argument("ref")
    xt.add_argument("--media", action="store_true", help="also download thread photos")
    xt.set_defaults(fn=cmd_xthread)

    r = add("replies", "thread + comments")
    r.add_argument("ref")
    r.add_argument("--count", type=int, default=20)
    r.add_argument("--pages", type=int, default=5)
    r.add_argument("--cursor", help="resume from a previous replies cursor")
    r.set_defaults(fn=cmd_replies)

    tl = add("timeline", "a user's recent posts")
    tl.add_argument("handle")
    tl.add_argument("--count", type=int, default=20)
    tl.add_argument("--replies", action="store_true")
    tl.add_argument("--cursor", help="resume from a previous timeline cursor (FxEmbed)")
    tl.set_defaults(fn=cmd_timeline)

    m = add("media", "a user's posts with media")
    m.add_argument("handle")
    m.add_argument("--count", type=int, default=20)
    m.add_argument("--cursor", help="resume from a previous media cursor (FxEmbed)")
    m.set_defaults(fn=cmd_media)

    f = add("followers", "list followers")
    f.add_argument("handle")
    f.add_argument("--count", type=int, default=50)
    f.add_argument("--cursor", help="resume from a previous followers cursor")
    f.set_defaults(fn=cmd_followers)

    fg = add("following", "list accounts they follow")
    fg.add_argument("handle")
    fg.add_argument("--count", type=int, default=50)
    fg.add_argument("--cursor", help="resume from a previous following cursor")
    fg.set_defaults(fn=cmd_following)

    u = add("user", "profile")
    u.add_argument("handle")
    u.set_defaults(fn=cmd_user)

    tr = add("trending", "trending topics")
    tr.add_argument("--count", type=int, default=20)
    tr.set_defaults(fn=cmd_trending)

    s = add("search", "search posts (Nitter, falls back to FxEmbed)")
    s.add_argument("query")
    s.add_argument("--count", type=int, default=20)
    s.add_argument("--feed", default="latest", choices=["latest", "top", "media"])
    s.set_defaults(fn=cmd_search)

    st = add("status", "channel health check")
    st.set_defaults(fn=cmd_status)

    su = add("search-users", "search people")
    su.add_argument("query")
    su.add_argument("--count", type=int, default=20)
    su.add_argument("--cursor", help="resume from a previous people-search cursor (FxEmbed)")
    su.set_defaults(fn=cmd_search_users)

    b = add("batch", "read many posts")
    b.add_argument("file")
    b.add_argument("--jobs", type=int, default=4, help="parallel fetches (default 4)")
    b.set_defaults(fn=cmd_batch)

    args = p.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()

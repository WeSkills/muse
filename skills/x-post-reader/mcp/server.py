"""xpost MCP server — browse X/Twitter from any MCP client.

Exposes the same capabilities as scripts/xpost.py as MCP tools, so Claude
Desktop / Codex / Cursor / any MCP host can call them directly instead of
running a script.

Install:
    pip install mcp        # or: uv pip install mcp
Run (stdio transport):
    python mcp/server.py
"""
import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import xpost  # noqa: E402  (reuse the CLI's API layer)

from mcp.server.fastmcp import FastMCP  # noqa: E402

mcp = FastMCP("xpost")


def _err(e):
    raise RuntimeError(str(e))


def _compact(t):
    """Trim a tweet/status object to the fields an LLM actually needs."""
    a = t.get("author") or {}
    out = {
        "id": t.get("id"),
        "url": t.get("url"),
        "text": t.get("text"),
        "author": {
            "name": a.get("name"),
            "screen_name": a.get("screen_name"),
            "followers": a.get("followers"),
        },
        "created_at": t.get("created_at"),
        "likes": t.get("likes"),
        "reposts": t.get("reposts") if t.get("reposts") is not None else t.get("retweets"),
        "replies": t.get("replies"),
        "bookmarks": t.get("bookmarks"),
        "views": t.get("views"),
    }
    art = t.get("article")
    if art:
        blocks = (art.get("content") or {}).get("blocks") or []
        out["article"] = {
            "title": art.get("title"),
            "text": "\n".join((b.get("text") or "") for b in blocks),
        }
    media = t.get("media") or {}
    urls = []
    for key in ("videos", "photos"):
        for it in (media.get(key) or []):
            if it.get("url"):
                urls.append(it["url"])
    if urls:
        out["media"] = urls
    return out


def _dump(obj):
    return json.dumps(obj, ensure_ascii=False)


@mcp.tool()
def get_tweet(url_or_id: str) -> str:
    """Read one X/Twitter post: full text, author, engagement, media, and the full
    long-form (X Article) body if present. Pass an x.com/twitter.com URL or a bare
    numeric id. Read-only."""
    try:
        src, t = xpost.v1_tweet(url_or_id)
    except SystemExit as e:
        _err(e)
    return _dump({"source": src,
                  "evidence": "PARTIAL" if t.get("_partial") else "PASS",
                  "post": _compact(t)})


@mcp.tool()
def get_replies(url_or_id: str, count: int = 20) -> str:
    """Get the comments/replies under a post, plus its thread. count caps how many
    replies are returned (default 20, paged automatically). Read-only."""
    _h, tid = xpost.parse_ref(url_or_id)
    if not tid:
        _err(f"could not parse a tweet id from {url_or_id!r}")
    root, thread, replies, cursor = None, [], [], None
    try:
        while len(replies) < count:
            q = {"count": min(50, count - len(replies))}
            if cursor:
                q["cursor"] = cursor
            d = xpost._fx_get(f"/conversation/{tid}?{urllib.parse.urlencode(q)}")
            if root is None:
                root, thread = d.get("status"), d.get("thread") or []
            batch = d.get("replies") or []
            replies.extend(batch)
            cursor = ((d.get("cursor") or {}).get("bottom"))
            if not batch or not cursor:
                break
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"replies unavailable: fxembed conversation failed ({e})"})
    return _dump({
        "source": "fxembed", "evidence": "PARTIAL",
        "root": _compact(root) if root else None,
        "thread": [_compact(s) for s in thread],
        "replies": [_compact(s) for s in replies[:count]],
        "cursor": cursor,
    })


@mcp.tool()
def get_thread(url_or_id: str) -> str:
    """Unroll a thread (a post and its author's replies to it). Falls back to
    the syndication rebuild when FxEmbed fails. Read-only."""
    _h, tid = xpost.parse_ref(url_or_id)
    if not tid:
        _err(f"could not parse a tweet id from {url_or_id!r}")
    try:
        d = xpost._fx_get(f"/thread/{tid}")
        thread = d.get("thread") or []
    except Exception:
        thread = []
    if thread:
        return _dump({"source": "fxembed", "evidence": "PARTIAL",
                      "posts": [_compact(s) for s in thread]})
    try:
        built = xpost.build_synd_thread(tid)
    except SystemExit as e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"thread unavailable: fxembed and syndication both failed ({e})"})
    payload = xpost._synd_json(built)
    payload["source"] = "syndication"
    payload["evidence"] = "PARTIAL"
    return _dump(payload)


@mcp.tool()
def get_xthread(url_or_id: str) -> str:
    """Rebuild a thread via syndication (ancestors/quoted/replies separated,
    with diagnostics); falls back to the FxEmbed thread when syndication is
    down. Read-only."""
    _h, tid = xpost.parse_ref(url_or_id)
    if not tid:
        _err(f"could not parse a tweet id from {url_or_id!r}")
    try:
        built = xpost.build_synd_thread(tid)
        payload = xpost._synd_json(built)
        diag = payload.get("diagnostics") or {}
        payload["source"] = "syndication"
        payload["evidence"] = "PASS" if diag.get("chain_ok") else "PARTIAL"
        return _dump(payload)
    except SystemExit as e:
        synd_error = e
    try:
        d = xpost._fx_get(f"/thread/{tid}")
        thread = d.get("thread") or []
    except Exception as fx_e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"xthread unavailable: syndication ({synd_error}) and fxembed ({fx_e}) both failed"})
    if not thread:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": "xthread unavailable: syndication down and fxembed returned no posts"})
    return _dump({"source": "fxembed", "evidence": "PARTIAL",
                  "note": "syndication down; fxembed thread fallback",
                  "posts": [_compact(s) for s in thread]})


@mcp.tool()
def get_timeline(handle: str, count: int = 20, include_replies: bool = False) -> str:
    """List a user's recent posts (their timeline). Falls back to the Nitter
    profile page when FxEmbed statuses fails. Read-only."""
    h = handle.lstrip("@")
    try:
        q = urllib.parse.urlencode({"count": count, "with_replies": "1" if include_replies else "0"})
        d = xpost._fx_get(f"/profile/{urllib.parse.quote(h)}/statuses?{q}")
        posts = [_compact(s) for s in (d.get("results") or [])][:count]
        if posts:
            return _dump({"source": "fxembed", "evidence": "PARTIAL",
                          "posts": posts, "cursor": d.get("cursor")})
        fx_error = "fxembed returned no posts"
    except Exception as e:
        fx_error = e
    posts, host = xpost.nitter_timeline(h, count, with_replies=include_replies)
    if posts:
        return _dump({"source": f"nitter/{host}", "evidence": "PARTIAL",
                      "posts": posts, "cursor": None})
    return _dump({"source": None, "evidence": "FAIL",
                  "error": f"timeline unavailable: fxembed ({fx_error}) and Nitter both failed"})


@mcp.tool()
def get_media(handle: str, count: int = 20) -> str:
    """List a user's posts that contain media. Falls back to the Nitter media
    tab when FxEmbed fails. Read-only."""
    h = handle.lstrip("@")
    try:
        d = xpost._fx_get(f"/profile/{urllib.parse.quote(h)}/media?count={count}")
        posts = [_compact(s) for s in (d.get("results") or [])][:count]
        if posts:
            return _dump({"source": "fxembed", "evidence": "PARTIAL",
                          "posts": posts, "cursor": d.get("cursor")})
        fx_error = "fxembed returned no media posts"
    except Exception as e:
        fx_error = e
    posts, host = xpost.nitter_media(h, count)
    if posts:
        return _dump({"source": f"nitter/{host}", "evidence": "PARTIAL", "posts": posts})
    return _dump({"source": None, "evidence": "FAIL",
                  "error": f"media unavailable: fxembed ({fx_error}) and Nitter both failed"})


@mcp.tool()
def get_followers(handle: str, count: int = 50) -> str:
    """List a user's followers. Read-only."""
    h = handle.lstrip("@")
    try:
        d = xpost._fx_get(f"/profile/{urllib.parse.quote(h)}/followers?count={count}")
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"followers unavailable: fxembed failed ({e})"})
    users = [(it.get("user") or it) for it in (d.get("results") or [])][:count]
    return _dump({"source": "fxembed", "evidence": "PARTIAL",
                  "followers": users, "cursor": d.get("cursor")})


@mcp.tool()
def get_following(handle: str, count: int = 50) -> str:
    """List the accounts a user follows. Read-only."""
    h = handle.lstrip("@")
    try:
        d = xpost._fx_get(f"/profile/{urllib.parse.quote(h)}/following?count={count}")
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"following unavailable: fxembed failed ({e})"})
    users = [(it.get("user") or it) for it in (d.get("results") or [])][:count]
    return _dump({"source": "fxembed", "evidence": "PARTIAL",
                  "following": users, "cursor": d.get("cursor")})


@mcp.tool()
def get_user(handle: str) -> str:
    """Get a user's profile (bio, followers, join date, counts). Falls back to
    the Nitter profile card when FxEmbed fails. Read-only."""
    h = handle.lstrip("@")
    try:
        d = xpost._fx_get(f"/profile/{urllib.parse.quote(h)}")
        user = d.get("user") or d
        if user:
            return _dump({"source": "fxembed", "evidence": "PASS", "user": user})
        fx_error = "fxembed returned no user"
    except Exception as e:
        fx_error = e
    user, host = xpost.nitter_user(h)
    if user:
        return _dump({"source": f"nitter/{host}", "evidence": "PARTIAL", "user": user})
    return _dump({"source": None, "evidence": "FAIL",
                  "error": f"user unavailable: fxembed ({fx_error}) and Nitter both failed"})


@mcp.tool()
def get_trending(count: int = 20) -> str:
    """Get currently trending topics on X/Twitter. Read-only."""
    try:
        d = xpost._fx_get(f"/trends?count={count}")
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL",
                      "error": f"trending unavailable: fxembed failed ({e})"})
    return _dump({"source": "fxembed", "evidence": "PARTIAL",
                  "trends": (d.get("trends") or [])[:count]})


@mcp.tool()
def search(query: str, count: int = 20, feed: str = "latest") -> str:
    """Search X/Twitter posts (feed: latest|top|media). FxEmbed search is
    disabled upstream (503), so Nitter goes first and FxEmbed is the
    fallback. If both fail, the error says search is unavailable — that is
    not zero results. Read-only."""
    posts, host = xpost.search_nitter(query, count, feed=feed)
    if posts:
        return _dump({"source": f"nitter/{host}", "evidence": "PARTIAL",
                      "results": posts})
    q = urllib.parse.urlencode({"q": query, "count": count, "feed": feed})
    try:
        d = xpost.get_json(f"{xpost.V2}/search?{q}")
        results = [_compact(it.get("status") or it) for it in (d.get("results") or [])]
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL", "results": [],
                      "error": f"search unavailable: no Nitter instance answered and fxembed failed ({e}); this is not zero results"})
    if results:
        return _dump({"source": "fxembed", "evidence": "PARTIAL",
                      "results": results, "cursor": d.get("cursor")})
    return _dump({"source": None, "evidence": "FAIL", "results": [],
                  "error": "search unavailable: no Nitter instance answered and fxembed returned no results; this is not zero results"})


@mcp.tool()
def search_users(query: str, count: int = 20) -> str:
    """Search X/Twitter users by name or handle. FxEmbed people search is
    disabled upstream (503), so Nitter's users tab goes first. Read-only."""
    users, host = xpost.search_users_nitter(query, count)
    if users:
        return _dump({"source": f"nitter/{host}", "evidence": "PARTIAL",
                      "users": users})
    q = urllib.parse.urlencode({"q": query, "count": count})
    try:
        d = xpost.get_json(f"{xpost.V2}/search/users?{q}")
        found = [(it.get("user") or it) for it in (d.get("results") or [])][:count]
    except Exception as e:
        return _dump({"source": None, "evidence": "FAIL", "users": [],
                      "error": f"people search unavailable: no Nitter instance answered and fxembed failed ({e}); this is not zero results"})
    return _dump({"source": "fxembed", "evidence": "PARTIAL",
                  "users": found, "cursor": d.get("cursor")})


@mcp.tool()
def batch_tweets(refs: list) -> str:
    """Read many posts at once (URLs or ids). Duplicates are fetched once,
    failures are isolated per item. Read-only."""
    import concurrent.futures
    keys, unique = [], []
    for ref in refs:
        _h, tid = xpost.parse_ref(str(ref))
        key = tid or str(ref)
        keys.append(key)
        if key not in [k for k, _ in unique]:
            unique.append((key, str(ref)))
    def fetch(item):
        key, ref = item
        try:
            src, t = xpost.v1_tweet(ref)
            return key, {"ref": ref, "source": src,
                         "evidence": "PARTIAL" if t.get("_partial") else "PASS",
                         "post": _compact(t)}
        except SystemExit as e:
            return key, {"ref": ref, "source": None, "evidence": "FAIL",
                         "error": str(e)}
        except Exception as e:
            return key, {"ref": ref, "source": None, "evidence": "FAIL",
                         "error": f"{type(e).__name__}: {e}"}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        results = dict(ex.map(fetch, unique))
    return _dump({"source": "batch", "evidence": "PARTIAL",
                  "results": [results[k] for k in keys]})


@mcp.tool()
def channel_status() -> str:
    """Probe every read channel (FxEmbed, vxTwitter, syndication, oEmbed,
    Nitter) and report OK/DOWN/DISABLED per channel. Read-only."""
    return _dump({"source": "probe", "evidence": "PASS",
                  "channels": xpost.channel_status()})


if __name__ == "__main__":
    mcp.run()

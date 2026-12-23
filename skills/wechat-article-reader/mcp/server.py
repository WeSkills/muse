"""wechat-article-reader MCP server — read WeChat Official Account articles
from any MCP client.

Exposes the read-only capabilities of scripts/wechat_article.py as MCP
tools, with the same {source, evidence, results} envelope and the same
error contract ({code, message, next_action}) as the CLI's --json output.

Browser-fallback contract: this server never drives a browser. When a
result's error.next_action is "browser_fallback" (captcha_blocked /
transport_error / empty_body), the calling agent should open the exact
same URL in its own real browser, pass the human check there read-only,
and report that read as source=browser with its own evidence grade.

No file writing: --save / --download-images / --store-browser and the
cache management modes (--cache-prune/--cache-clear) stay CLI-only, so
an MCP client can never make this server write to disk. The CLI's
opt-in local cache (--cache DIR) may be READ here when the caller
explicitly passes cache_dir (fresh hits return source="cache" with no
network request, keeping origin/original_source: "desktop-ua" for
script reads, "browser" for browser-fallback reads stored via the
CLI's --store-browser), but this server never creates, writes,
refreshes, prunes or even touches (LRU mtime) cache entries.

Install:
    pip install "mcp<2"        # FastMCP v1 interface, same pin as x-post-reader
Run (stdio transport):
    python mcp/server.py

The core script (scripts/wechat_article.py) stays standard-library only;
this file is the optional MCP layer. Without the mcp package it still
imports (tool functions stay callable/testable) but refuses to serve.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import wechat_article as wx  # noqa: E402  (reuse the CLI's API layer)

try:
    from mcp.server.fastmcp import FastMCP
    _mcp = FastMCP("wechat-article-reader")
    HAS_MCP = True
except Exception:  # mcp package missing/incompatible: import guard
    _mcp = None
    HAS_MCP = False

TOOLS = {}


def tool(fn):
    TOOLS[fn.__name__] = fn
    return _mcp.tool()(fn) if _mcp is not None else fn


def _dump(obj):
    return json.dumps(obj, ensure_ascii=False)


def _overall(results):
    grades = [r.get("evidence", "FAIL") for r in results]
    if all(g in ("FAIL", "UNKNOWN") for g in grades):
        return "FAIL"
    return "PARTIAL" if any(g != "PASS" for g in grades) else "PASS"


def _envelope(results):
    return _dump({"source": wx.envelope_source(results),
                  "evidence": _overall(results), "results": results})


def _bad_input(message):
    """Structured validation error, same shape as a read failure."""
    return _envelope([wx.error_result("", "invalid_input", message)])


def _validate(timeout, max_chars=None, delay=None, cache_ttl_days=None):
    """Mirror the CLI's argument rules. Returns an error string or None."""
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) \
            or not 3 <= timeout <= 30:
        return "timeout must be between 3 and 30 seconds"
    if max_chars is not None and (isinstance(max_chars, bool)
                                  or not isinstance(max_chars, int) or max_chars < 0):
        return "max_chars can't be negative"
    if delay is not None and (isinstance(delay, bool)
                              or not isinstance(delay, (int, float))
                              or not 0 <= delay <= 60):
        return "delay must be between 0 and 60 seconds"
    if cache_ttl_days is not None and (isinstance(cache_ttl_days, bool)
                                       or not isinstance(cache_ttl_days, (int, float))
                                       or not 0 < cache_ttl_days <= 3650):
        return "cache_ttl_days must be >0 and <=3650"
    return None


def _validate_cache(cache_dir, cache_ttl_days):
    if cache_dir is not None and (not isinstance(cache_dir, str)
                                  or not cache_dir.strip()):
        return "cache_dir must be a non-empty directory path or null"
    return _validate(12, cache_ttl_days=cache_ttl_days)


def _read_one(url, max_chars=30000, images=False, meta_only=False, timeout=wx.TIMEOUT,
              cache_dir=None, cache_ttl_days=wx.CACHE_TTL_DAYS):
    try:
        # read_only_cache: an explicit cache_dir may be hit, never written.
        info = wx.read_article_cached(
            url, with_images=bool(images), meta_only=meta_only, timeout=timeout,
            cache_dir=cache_dir, cache_ttl_days=cache_ttl_days,
            read_only_cache=True)
    except wx.ReadError as e:
        return wx.error_result(url, e.code, str(e), e.evidence)
    except Exception as e:  # never surface a traceback to the client
        return wx.error_result(
            url, "unexpected",
            f"Unexpected problem while reading this page ({e.__class__.__name__}: {e}).")
    if "text" in info:
        info = dict(info)
        info["text"], info["cut"] = wx.cut(info["text"], max_chars)
        if info["cut"] and info.get("evidence") == "PASS":
            info["evidence"] = "PARTIAL"
    return info


@tool
def read_article(url: str, max_chars: int = 30000, images: bool = False,
                 timeout: float = 12, cache_dir: str = None,
                 cache_ttl_days: float = 30) -> str:
    """Read one public WeChat Official Account article (mp.weixin.qq.com link)
    as Markdown with title, account, author, publish time, cover and sub-links.
    No login/cookie. Returns the {source, evidence, results} envelope; on
    error.next_action == "browser_fallback" the calling agent should open the
    same URL in its real browser and pass the human check there (this server
    does not drive a browser). Optional cache_dir reads the CLI's opt-in
    local cache read-only: a fresh hit returns source="cache" with no
    network request; this server never writes cache entries. Read-only,
    writes no files."""
    problem = _validate(timeout, max_chars=max_chars) \
        or _validate_cache(cache_dir, cache_ttl_days)
    if problem:
        return _bad_input(problem)
    if not isinstance(url, str) or not url.strip():
        return _bad_input("url must be a non-empty mp.weixin.qq.com link")
    return _envelope([_read_one(url, max_chars=max_chars, images=images,
                                 timeout=timeout, cache_dir=cache_dir,
                                 cache_ttl_days=cache_ttl_days)])


@tool
def read_articles(urls: list, max_chars: int = 30000, images: bool = False,
                  timeout: float = 12, delay: float = 2.0,
                  cache_dir: str = None, cache_ttl_days: float = 30) -> str:
    """Read several WeChat article links in one batch. Tracking-parameter
    variants of the same article are deduplicated (canonical identity),
    and short/long forms of the same article reuse the first read once
    its page identity is learned (deduped/alias_hit, no second request).
    Reads are spaced `delay` seconds apart, and one failure does not stop
    the rest. Same envelope and browser-fallback contract as read_article:
    hand only the browser_fallback failures to a real browser afterwards.
    Optional cache_dir is read-only as in read_article; cache hits make no
    request and skip the delay. Read-only, writes no files."""
    problem = _validate(timeout, max_chars=max_chars, delay=delay) \
        or _validate_cache(cache_dir, cache_ttl_days)
    if problem:
        return _bad_input(problem)
    if not isinstance(urls, list) or not urls \
            or not all(isinstance(u, str) and u.strip() for u in urls):
        return _bad_input("urls must be a non-empty list of mp.weixin.qq.com links")
    if len(urls) > 20:
        return _bad_input("at most 20 links per batch; split larger batches")
    results, fetched, batch_memory = [], 0, []
    for url in wx.dedupe_urls(urls):
        # Short/long forms of an article already read in this batch
        # reuse it via learned identity: no request, no delay.
        deduped = wx.find_batch_duplicate(batch_memory, url)
        if deduped is not None:
            results.append(deduped)
            continue
        hit = bool(cache_dir and wx._valid_link(url)
                   and wx.cache_lookup(cache_dir, url,
                                       ttl_days=cache_ttl_days) is not None)
        if not hit:
            if fetched:
                time.sleep(delay)
            fetched += 1
        result = _read_one(url, max_chars=max_chars, images=images,
                           timeout=timeout, cache_dir=cache_dir,
                           cache_ttl_days=cache_ttl_days)
        wx.remember_batch_result(batch_memory, result)
        results.append(result)
    return _envelope(results)


@tool
def article_metadata(url: str, timeout: float = 12, cache_dir: str = None,
                     cache_ttl_days: float = 30) -> str:
    """Get only an article's metadata (title, account, author, publish time,
    cover, description) without extracting the body. Evidence is always
    PARTIAL. Same envelope and browser-fallback contract as read_article.
    Optional cache_dir may answer from a fresh full cached copy read-only;
    metadata itself is never stored. Read-only, writes no files."""
    problem = _validate(timeout) or _validate_cache(cache_dir, cache_ttl_days)
    if problem:
        return _bad_input(problem)
    if not isinstance(url, str) or not url.strip():
        return _bad_input("url must be a non-empty mp.weixin.qq.com link")
    return _envelope([_read_one(url, max_chars=0, meta_only=True,
                                 timeout=timeout, cache_dir=cache_dir,
                                 cache_ttl_days=cache_ttl_days)])


@tool
def channel_status() -> str:
    """Report this server's read channels and defaults WITHOUT touching the
    network (probing WeChat just to report status would itself risk a human
    check). The desktop-UA channel is therefore reported as not probed; the
    browser channel belongs to the calling agent. Read-only."""
    return _dump({
        "source": "config",
        "evidence": "PARTIAL",
        "channels": {
            "desktop-ua": {
                "status": "not_probed",
                "note": "direct mp.weixin.qq.com fetch; data-centre IPs often "
                        "get the 环境异常 human check or time out",
                "default_timeout_seconds": wx.TIMEOUT,
                "timeout_range_seconds": [3, 30],
            },
            "cache": {
                "status": "opt_in_read_only",
                "note": "pass cache_dir explicitly to read the CLI's local "
                        "cache (fresh hits: source=cache, no request, origin "
                        "preserved: desktop-ua or browser); this server "
                        "never writes, refreshes, prunes or touches entries "
                        "or alias files — short/long alias hits work "
                        "read-only with origin preserved; populate and "
                        "manage it via the CLI (--cache DIR, "
                        "--store-browser for browser-fallback reads, "
                        "--cache-stats/--cache-prune/--cache-clear)",
                "default_ttl_days": wx.CACHE_TTL_DAYS,
                "default_max_entries": wx.CACHE_MAX_ENTRIES,
                "default_max_mb": wx.CACHE_MAX_MB,
                "capacity_note": "CLI stores prune expired/corrupt first, "
                                 "then least-recently-used, to the entry/MB "
                                 "caps (0 = unlimited); MCP hits do not "
                                 "update the LRU clock",
            },
            "browser": {
                "status": "caller_provided",
                "note": "on error.next_action == browser_fallback, the calling "
                        "agent opens the same URL in its real browser; this "
                        "server never drives a browser",
            },
        },
        "tools": sorted(TOOLS),
        "writes_files": False,
    })


if __name__ == "__main__":
    if not HAS_MCP:
        print('The mcp package is not installed. Install it with: '
              'pip install "mcp<2"', file=sys.stderr)
        sys.exit(2)
    _mcp.run()

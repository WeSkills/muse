#!/usr/bin/env python3
"""Offline tests for short<->long identity learning + cache aliases.

    python3 tests/test_identity_alias.py
"""
import io
import json
import os
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "mcp"))
import wechat_article as wx  # noqa: E402
import server  # noqa: E402

SHORT = "https://mp.weixin.qq.com/s/TestArticle123"
LONG = ("https://mp.weixin.qq.com/s?__biz=MzTestBiz123==&mid=2655000001"
        "&idx=1&sn=0123456789abcdef0123456789abcdef")
LONG_ID = ("long", "MzTestBiz123==", "2655000001", "1",
           "0123456789abcdef0123456789abcdef")
SHORT_ID = ("short", "TestArticle123")
BODY = "正文段落，内容完整。" * 40


def page(extra_head="", extra_script=""):
    return f"""<!DOCTYPE html><html><head>
<meta property="og:title" content="测试标题">{extra_head}
<script>var nickname = "测试公众号"; var ct = "1766293140";{extra_script}</script>
</head><body><h1 id="activity-name">测试标题</h1>
<div id="js_content"><p>{BODY}</p></div></body></html>"""


def script_info(url, evidence="PASS", title="脚本标题", identities=None):
    info = {"url": url, "title": title, "account": "测试公众号",
            "author": "", "published": "", "cover": "", "description": "",
            "kind": "", "text": BODY, "images": [], "links": [],
            "note": "", "chars": len(BODY), "source": "desktop-ua",
            "evidence": evidence}
    if identities:
        wx.attach_identity(info, identities)
    return info


class IdentityCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cache = str(Path(self.tmp.name) / "cache")

    def tearDown(self):
        self.tmp.cleanup()

    def entries(self):
        folder = Path(self.cache)
        return sorted(folder.glob("*.json")) if folder.exists() else []

    def aliases(self):
        folder = Path(self.cache) / "aliases"
        return sorted(folder.glob("*.json")) if folder.exists() else []


class TestExtractIdentities(IdentityCase):
    def test_msg_link_long_from_short_page(self):
        info = wx.parse_page(
            page(extra_script=f'var msg_link = "{LONG.replace("&", "&amp;")}";'),
            SHORT)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        self.assertEqual([tuple(a) for a in info["aliases"]], [SHORT_ID])
        self.assertEqual(info["identity_fields"]["biz"], "MzTestBiz123==")

    def test_var_fields_and_old_names(self):
        info = wx.parse_page(page(extra_script=(
            'var biz = "MzTestBiz123=="; var appmsgid = "2655000001";'
            'var itemidx = "1"; var sign = "0123456789abcdef0123456789abcdef";')),
            SHORT)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        info = wx.parse_page(page(extra_script=(
            'var biz="MzTestBiz123=="; var mid=2655000001; var idx=1;'
            'var sn="0123456789abcdef0123456789abcdef";')), SHORT)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        info = wx.parse_page(page(extra_script=(
            '"biz":"MzTestBiz123==","mid":"2655000001","idx":"1",'
            '"sn":"0123456789abcdef0123456789abcdef"')), SHORT)
        self.assertEqual(tuple(info["identity"]), LONG_ID)

    def test_og_url_canonical_short_link_final_url(self):
        info = wx.parse_page(
            page(extra_head=f'<meta property="og:url" content="{LONG}">'),
            SHORT)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        info = wx.parse_page(
            page(extra_head=f'<link rel="canonical" href="{SHORT}">'), LONG)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        self.assertEqual([tuple(a) for a in info["aliases"]], [SHORT_ID])
        info = wx.parse_page(
            page(extra_script=f'var short_link = "{SHORT}";'), LONG)
        self.assertIn(list(SHORT_ID), info["aliases"])
        info = wx.parse_page(page(), SHORT, final_url=LONG)
        self.assertEqual(tuple(info["identity"]), LONG_ID)
        self.assertEqual(info["final_url"], LONG)

    def test_no_identity_fields_no_guess(self):
        info = wx.parse_page(page(), SHORT)
        self.assertEqual(tuple(info["identity"]), SHORT_ID)
        self.assertEqual(info["aliases"], [])
        # body links to other articles are never identity sources
        other = page().replace(BODY, BODY + f' <a href="{LONG}">x</a>')
        info = wx.parse_page(other, SHORT)
        self.assertEqual(tuple(info["identity"]), SHORT_ID)

    def test_old_long_param_names_in_url(self):
        old = ("https://mp.weixin.qq.com/s?__biz=MzTestBiz123==&appmsgid=2655000001"
               "&itemidx=1&sign=0123456789abcdef0123456789abcdef")
        self.assertEqual(wx.article_identity(old), LONG_ID)


class TestCacheAliases(IdentityCase):
    def test_short_store_long_hit_and_reverse(self):
        info = script_info(SHORT, identities=[SHORT_ID, LONG_ID])
        self.assertTrue(wx.cache_store(self.cache, SHORT, info))
        self.assertEqual(len(self.entries()), 1)   # canonical long entry
        self.assertEqual(len(self.aliases()), 1)   # short alias file
        hit = wx.cache_lookup(self.cache, LONG)
        self.assertEqual(hit["source"], "cache")
        self.assertEqual(tuple(hit["identity"]), LONG_ID)
        hit = wx.cache_lookup(self.cache, SHORT)
        self.assertTrue(hit["alias_hit"])
        self.assertEqual(hit["requested_identity"], list(SHORT_ID))
        # reverse: long store that learned the short form
        cache2 = str(Path(self.tmp.name) / "cache2")
        wx.cache_store(cache2, LONG, script_info(LONG, identities=[LONG_ID, SHORT_ID]))
        hit = wx.cache_lookup(cache2, SHORT)
        self.assertEqual(hit["source"], "cache")
        self.assertTrue(hit["alias_hit"])

    def test_browser_final_url_and_fields_build_alias(self):
        data = {"url": SHORT, "final_url": LONG + "&scene=21",
                "title": "浏览器标题", "text": BODY, "evidence": "PARTIAL"}
        report = wx.store_browser_result(self.cache, data)
        self.assertTrue(report["stored"])
        self.assertEqual(tuple(report["identity"]), LONG_ID)
        hit = wx.cache_lookup(self.cache, LONG)
        self.assertEqual(hit["origin"], "browser")
        cache2 = str(Path(self.tmp.name) / "cache2")
        data = {"url": SHORT, "biz": "MzTestBiz123==", "mid": 2655000001,
                "idx": 1, "sn": "0123456789abcdef0123456789abcdef",
                "title": "浏览器标题", "text": BODY, "evidence": "PASS"}
        wx.store_browser_result(cache2, data)
        self.assertEqual(wx.cache_lookup(cache2, LONG)["origin"], "browser")
        for bad in ({"url": SHORT, "biz": "MzTestBiz123==", "text": BODY},
                    {"url": SHORT, "final_url": "https://evil.example/s/x",
                     "text": BODY},
                    {"url": SHORT, "biz": "!!", "mid": "1", "text": BODY}):
            with self.assertRaises(wx.ReadError):
                wx.store_browser_result(cache2, bad)

    def test_browser_not_downgrade_across_forms_but_learns_alias(self):
        wx.cache_store(self.cache, SHORT, script_info(SHORT))  # fresh script, short key
        report = wx.store_browser_result(self.cache, {
            "url": SHORT, "final_url": LONG, "title": "浏览器版",
            "text": BODY, "evidence": "PARTIAL"})
        self.assertFalse(report["stored"])
        self.assertEqual(report["reason"], "kept_existing")
        hit = wx.cache_lookup(self.cache, LONG)  # alias learned anyway
        self.assertEqual(hit["origin"], "desktop-ua")
        self.assertEqual(hit["title"], "脚本标题")

    def test_old_entry_migration_on_cli_hit_readonly_scan_hit(self):
        # Pre-alias entry keyed by short identity, content knows long.
        info = script_info(SHORT, identities=[SHORT_ID, LONG_ID])
        folder = Path(self.cache)
        folder.mkdir(parents=True)
        path = wx._cache_path(self.cache, SHORT_ID)
        entry = {"schema": wx.CACHE_SCHEMA, "identity": list(SHORT_ID),
                 "origin": "desktop-ua", "cached_at": time.time(),
                 "fetched_at": "2026-12-23T00:00:00+08:00", "info": info}
        path.write_text(json.dumps(entry, ensure_ascii=False), encoding="utf-8")
        # MCP-style read-only lookup: scan finds it, writes nothing.
        hit = wx.cache_lookup(self.cache, LONG, touch=False)
        self.assertEqual(hit["source"], "cache")
        self.assertEqual(self.aliases(), [])
        self.assertTrue(path.exists())
        # CLI lookup migrates: canonical long entry + short alias.
        hit = wx.cache_lookup(self.cache, LONG, touch=True)
        self.assertEqual(tuple(hit["identity"]), LONG_ID)
        self.assertEqual(len(self.entries()), 1)
        self.assertEqual(len(self.aliases()), 1)
        self.assertFalse(path.exists())
        self.assertTrue(wx.cache_lookup(self.cache, SHORT)["alias_hit"])

    def test_corrupt_alias_is_miss_and_prune_cleans_orphans(self):
        wx.cache_store(self.cache, SHORT,
                       script_info(SHORT, identities=[SHORT_ID, LONG_ID]))
        alias_path = self.aliases()[0]
        alias_path.write_text("{broken", encoding="utf-8")
        # Corrupt alias alone is a silent miss; the scan fallback still
        # finds the entry by its stored aliases (self-healing), and a
        # read-only lookup does not repair the alias file.
        hit = wx.cache_lookup(self.cache, SHORT, touch=False)
        self.assertIsNotNone(hit)
        self.assertEqual(alias_path.read_text(encoding="utf-8"), "{broken")
        report = wx.cache_prune(self.cache)
        self.assertEqual(report["deleted_aliases"], 1)
        self.assertEqual(report["deleted_by_reason"]["corrupt_alias"], 1)
        # Next CLI hit rebuilds the alias from the entry's identities.
        self.assertIsNotNone(wx.cache_lookup(self.cache, SHORT, touch=True))
        self.assertEqual(len(self.aliases()), 1)
        self.assertIsNotNone(wx._read_alias(self.aliases()[0]))
        # orphan: alias to a deleted entry
        wx._write_alias(self.cache, SHORT_ID, LONG_ID)
        self.entries()[0].unlink()
        stats = wx.cache_stats(self.cache)
        self.assertEqual(stats["aliases"], 1)
        self.assertEqual(stats["orphan_aliases"], 1)
        report = wx.cache_prune(self.cache, dry_run=True)
        self.assertEqual(report["deleted_by_reason"]["orphan_alias"], 1)
        self.assertEqual(len(self.aliases()), 1)  # dry-run deletes nothing
        wx.cache_prune(self.cache)
        self.assertEqual(self.aliases(), [])

    def test_stats_and_capacity_count_entries_not_aliases(self):
        wx.cache_store(self.cache, SHORT,
                       script_info(SHORT, identities=[SHORT_ID, LONG_ID]),
                       max_entries=1)
        stats = wx.cache_stats(self.cache)
        self.assertEqual(stats["entries"], 1)
        self.assertEqual(stats["aliases"], 1)
        self.assertGreater(stats["alias_bytes"], 0)
        self.assertEqual(stats["total_bytes"],
                         stats["entry_bytes"] + stats["alias_bytes"])
        self.assertFalse(stats["over_limit"])  # 1 entry + 1 alias fits cap 1
        report = wx.cache_prune(self.cache, max_entries=1)
        self.assertEqual(report["deleted"], 0)
        # clear removes entries and aliases, unrelated files stay
        stray = Path(self.cache) / "keep.txt"
        stray.write_text("x", encoding="utf-8")
        report = wx.cache_prune(self.cache, clear=True)
        self.assertEqual(report["deleted_entries"], 1)
        self.assertEqual(report["deleted_aliases"], 1)
        self.assertTrue(stray.exists())
        self.assertEqual(self.entries(), [])
        self.assertEqual(self.aliases(), [])

    def test_refresh_preserves_learned_alias(self):
        orig = wx.read_article
        calls = []

        def fake(url, with_images=False, meta_only=False, timeout=wx.TIMEOUT):
            calls.append(url)
            # page hid the long identity this time
            return script_info(url, identities=[SHORT_ID])
        wx.read_article = fake
        try:
            wx.cache_store(self.cache, SHORT,
                           script_info(SHORT, identities=[SHORT_ID, LONG_ID]))
            info = wx.read_article_cached(SHORT, cache_dir=self.cache,
                                          refresh=True)
            self.assertTrue(info["cache_stored"])
            hit = wx.cache_lookup(self.cache, LONG)
            self.assertIsNotNone(hit)  # alias survived the refresh
        finally:
            wx.read_article = orig


class TestBatchMemoryDedupe(IdentityCase):
    def setUp(self):
        super().setUp()
        self.orig = wx.read_article
        self.calls = []
        self.sleeps = []
        self.orig_sleep = wx.time.sleep

        def fake(url, with_images=False, meta_only=False, timeout=wx.TIMEOUT):
            self.calls.append(url)
            return script_info(url, identities=[SHORT_ID, LONG_ID])
        wx.read_article = fake
        wx.time.sleep = lambda s: self.sleeps.append(s)

    def tearDown(self):
        wx.read_article = self.orig
        wx.time.sleep = self.orig_sleep
        super().tearDown()

    def run_cli(self, argv):
        old = sys.argv
        sys.argv = ["wechat_article.py"] + argv
        out = io.StringIO()
        try:
            with redirect_stdout(out):
                wx.main()
        except SystemExit as e:
            return e.code, out.getvalue()
        finally:
            sys.argv = old
        return 0, out.getvalue()

    def test_cli_both_orders_one_request_no_delay(self):
        for urls in ([SHORT, LONG], [LONG, SHORT]):
            self.calls.clear()
            self.sleeps.clear()
            code, out = self.run_cli(urls + ["--json", "--delay", "5"])
            self.assertEqual(code, 0)
            self.assertEqual(len(self.calls), 1)       # one request only
            self.assertEqual(self.sleeps, [])          # deduped: no delay
            results = json.loads(out)["results"]
            self.assertEqual(len(results), 2)
            self.assertTrue(results[1]["deduped"])
            self.assertTrue(results[1]["alias_hit"])
            self.assertEqual(results[1]["url"], urls[1])

    def test_mcp_batch_both_orders_and_alias_cache_hit(self):
        for urls in ([SHORT, LONG], [LONG, SHORT]):
            self.calls.clear()
            self.sleeps.clear()
            d = json.loads(server.read_articles(urls, delay=5))
            self.assertEqual(len(self.calls), 1)
            self.assertEqual(self.sleeps, [])
            self.assertTrue(d["results"][1]["deduped"])
        # MCP read-only alias hit: seeded via CLI store, origin kept
        wx.cache_store(self.cache, SHORT,
                       script_info(SHORT, identities=[SHORT_ID, LONG_ID]))
        self.calls.clear()
        d = json.loads(server.read_article(LONG, cache_dir=self.cache))
        self.assertEqual(self.calls, [])
        self.assertEqual(d["results"][0]["source"], "cache")
        self.assertEqual(d["results"][0]["origin"], "desktop-ua")
        self.assertEqual(tuple(d["results"][0]["identity"]), LONG_ID)


if __name__ == "__main__":
    unittest.main(verbosity=2)

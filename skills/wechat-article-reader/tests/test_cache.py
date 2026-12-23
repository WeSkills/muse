#!/usr/bin/env python3
"""Offline local-cache tests: mocked fetch, no network.

    python3 tests/test_cache.py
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

URL = "https://mp.weixin.qq.com/s/TestArticle123"
LONG = ("https://mp.weixin.qq.com/s?__biz=BIZ&mid=1&idx=1&sn=SN"
        "&scene=21&poc_token=AAA")


def fake_info(url, title="测试标题", with_images=False, meta_only=False):
    text = "" if meta_only else "正文段落。" * 20
    if with_images and not meta_only:
        text += "\n\n![image 1](https://mmbiz.qpic.cn/img/0?wx_fmt=png)\n\n结尾。"
    return {"url": url, "title": title, "account": "测试公众号",
            "author": "测试作者", "published": "2026-12-21 13:19",
            "cover": "", "description": "", "kind": "", "text": text,
            "images": ["https://mmbiz.qpic.cn/img/0?wx_fmt=png"],
            "links": [], "note": "", "chars": len(text),
            "source": "desktop-ua",
            "evidence": "PARTIAL" if meta_only else "PASS"}


class CacheCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cache = str(Path(self.tmp.name) / "cache")
        self.orig = wx.read_article
        self.calls = []
        self.title = "测试标题"
        self.fail = None

        def fake(url, with_images=False, meta_only=False, timeout=wx.TIMEOUT):
            self.calls.append(url)
            if self.fail:
                raise self.fail
            return fake_info(url, title=self.title, with_images=with_images,
                             meta_only=meta_only)
        wx.read_article = fake

    def tearDown(self):
        wx.read_article = self.orig
        self.tmp.cleanup()

    def entries(self):
        folder = Path(self.cache)
        return sorted(folder.glob("*.json")) if folder.exists() else []

    def read(self, url=URL, **kw):
        kw.setdefault("cache_dir", self.cache)
        return wx.read_article_cached(url, **kw)


class TestCacheBasics(CacheCase):
    def test_default_off_touches_nothing(self):
        info = wx.read_article_cached(URL)  # no cache_dir at all
        self.assertEqual(info["evidence"], "PASS")
        self.assertNotIn("cached", info)
        self.assertFalse(Path(self.cache).exists())
        self.assertEqual(len(self.calls), 1)

    def test_miss_stores_then_hit_skips_fetch(self):
        first = self.read()
        self.assertFalse(first["cached"])
        self.assertTrue(first["cache_stored"])
        self.assertEqual(len(self.entries()), 1)
        # hashed filename: no title/URL/identity text leaks into the name
        self.assertNotIn("TestArticle123", self.entries()[0].name)
        second = self.read()
        self.assertEqual(len(self.calls), 1)  # no second request
        self.assertEqual(second["source"], "cache")
        self.assertTrue(second["cached"])
        self.assertIn("cached_at", second)
        self.assertEqual(second["evidence"], "PASS")  # original grade kept
        self.assertIn("cache copy", second["note"])

    def test_tracking_variants_hit(self):
        self.read(LONG)
        hit = self.read(LONG.replace("scene=21&poc_token=AAA", "scene=99"))
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(hit["source"], "cache")
        hit2 = self.read(URL + "?scene=21&poc_token=XYZ")
        self.assertEqual(len(self.calls), 2)  # short form is a distinct entry
        hit3 = self.read(URL)
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(hit3["source"], "cache")

    def test_images_complete_copy_output_layer_decides(self):
        plain = self.read(with_images=False)
        self.assertNotIn("![image", plain["text"])
        stored = json.loads(self.entries()[0].read_text(encoding="utf-8"))
        self.assertIn("![image", stored["info"]["text"])  # complete copy
        with_img = self.read(with_images=True)
        self.assertIn("![image", with_img["text"])
        plain2 = self.read(with_images=False)
        self.assertNotIn("![image", plain2["text"])
        self.assertEqual(len(self.calls), 1)

    def test_failure_never_cached(self):
        self.fail = wx.ReadError("down", code="transport_error")
        with self.assertRaises(wx.ReadError):
            self.read()
        self.assertEqual(self.entries(), [])

    def test_meta_only_never_stored_but_may_hit_full(self):
        meta = self.read(meta_only=True)
        self.assertEqual(meta["evidence"], "PARTIAL")
        self.assertEqual(self.entries(), [])  # no pollution
        self.read()  # full read stores
        calls = len(self.calls)
        meta2 = self.read(meta_only=True)
        self.assertEqual(len(self.calls), calls)  # answered from cache
        self.assertEqual(meta2["source"], "cache")
        self.assertEqual(meta2["evidence"], "PARTIAL")
        self.assertEqual(meta2["text"], "")


class TestCacheFreshness(CacheCase):
    def _age_entry(self, seconds):
        path = self.entries()[0]
        entry = json.loads(path.read_text(encoding="utf-8"))
        entry["cached_at"] = time.time() - seconds
        path.write_text(json.dumps(entry, ensure_ascii=False), encoding="utf-8")

    def test_ttl_expiry_refetches_and_refreshes(self):
        self.read()
        self._age_entry(31 * 86400)
        self.title = "新标题"
        info = self.read(cache_ttl_days=30)
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(info["title"], "新标题")
        again = self.read(cache_ttl_days=30)
        self.assertEqual(len(self.calls), 2)  # refreshed entry is fresh
        self.assertEqual(again["source"], "cache")

    def test_refresh_bypasses_and_updates(self):
        self.read()
        self.title = "刷新后标题"
        info = self.read(refresh=True)
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(info["title"], "刷新后标题")
        self.assertFalse(info["cached"])
        hit = self.read()
        self.assertEqual(hit["title"], "刷新后标题")
        self.assertEqual(len(self.calls), 2)

    def test_failed_refresh_reports_and_keeps_old(self):
        self.read()
        self.fail = wx.ReadError("blocked", code="captcha_blocked")
        with self.assertRaises(wx.ReadError):
            self.read(refresh=True)
        self.fail = None
        hit = self.read()  # old entry still there, still fresh
        self.assertEqual(hit["source"], "cache")


class TestCacheIntegrity(CacheCase):
    def test_corrupt_and_mismatched_entries_are_misses(self):
        self.read()
        path = self.entries()[0]
        path.write_text("{not json", encoding="utf-8")
        self.assertIsNone(wx.cache_lookup(self.cache, URL))
        self.read()  # re-stores a good entry
        entry = json.loads(path.read_text(encoding="utf-8"))
        entry["identity"] = ["short", "SomeOtherArticle"]
        path.write_text(json.dumps(entry), encoding="utf-8")
        self.assertIsNone(wx.cache_lookup(self.cache, URL))
        entry["identity"] = list(wx.article_identity(URL))
        entry["schema"] = 999
        path.write_text(json.dumps(entry), encoding="utf-8")
        self.assertIsNone(wx.cache_lookup(self.cache, URL))

    def test_symlink_file_and_dir_refused(self):
        Path(self.cache).mkdir(parents=True)
        target = Path(self.tmp.name) / "elsewhere.json"
        target.write_text("{}", encoding="utf-8")
        path = wx._cache_path(self.cache, wx.article_identity(URL))
        try:
            path.symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.assertIsNone(wx.cache_lookup(self.cache, URL))
        info = fake_info(URL, with_images=True)
        self.assertFalse(wx.cache_store(self.cache, URL, info))
        self.assertEqual(target.read_text(encoding="utf-8"), "{}")
        link_dir = Path(self.tmp.name) / "linkdir"
        link_dir.symlink_to(Path(self.cache), target_is_directory=True)
        self.assertIsNone(wx.cache_lookup(str(link_dir), URL))
        self.assertFalse(wx.cache_store(str(link_dir), URL, info))


class TestCacheCli(CacheCase):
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

    def test_cli_default_off_and_cache_hit_labelled(self):
        code, _ = self.run_cli([URL, "--json"])
        self.assertEqual(code, 0)
        self.assertFalse(Path(self.cache).exists())
        code, out = self.run_cli([URL, "--cache", self.cache])
        self.assertEqual(code, 0)
        self.assertNotIn("Cached:", out)
        calls = len(self.calls)
        code, out = self.run_cli([URL, "--cache", self.cache])
        self.assertEqual(code, 0)
        self.assertEqual(len(self.calls), calls)  # hit: no fetch
        self.assertIn("Source: cache", out)
        self.assertIn("Cached:", out)

    def test_cli_cache_flag_validation(self):
        for argv in ([URL, "--refresh"], [URL, "--cache-ttl", "7"],
                     [URL, "--cache", self.cache, "--cache-ttl", "0"],
                     [URL, "--cache", self.cache, "--cache-ttl", "99999"]):
            code, _ = self.run_cli(argv)
            self.assertEqual(code, 2, argv)
        self.assertEqual(self.calls, [])


class TestCacheMcp(CacheCase):
    def test_mcp_read_only_hit_and_miss_never_writes(self):
        # miss through MCP: fetches, but writes nothing
        d = json.loads(server.read_article(URL, cache_dir=self.cache))
        self.assertEqual(d["evidence"], "PASS")
        self.assertEqual(self.entries(), [])
        # seed via the CLI-side store, then MCP hits without fetching
        wx.cache_store(self.cache, URL, fake_info(URL, with_images=True))
        calls = len(self.calls)
        d = json.loads(server.read_article(URL, cache_dir=self.cache))
        self.assertEqual(len(self.calls), calls)
        self.assertEqual(d["source"], "cache")
        self.assertEqual(d["results"][0]["source"], "cache")
        self.assertIn("cached_at", d["results"][0])

    def test_mcp_cache_param_validation(self):
        d = json.loads(server.read_article(URL, cache_dir=self.cache,
                                           cache_ttl_days=0))
        self.assertEqual(d["results"][0]["error"]["code"], "invalid_input")
        d = json.loads(server.read_article(URL, cache_dir="  "))
        self.assertEqual(d["results"][0]["error"]["code"], "invalid_input")
        self.assertEqual(self.calls, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)

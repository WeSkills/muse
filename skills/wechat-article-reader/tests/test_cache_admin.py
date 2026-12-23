#!/usr/bin/env python3
"""Offline tests for browser-result cache storage + cache capacity/admin.

    python3 tests/test_cache_admin.py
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
URL2 = "https://mp.weixin.qq.com/s/OtherArticle456"
URL3 = "https://mp.weixin.qq.com/s/ThirdArticle789"
URL4 = "https://mp.weixin.qq.com/s/FourthArticle000"
BODY = "浏览器读到的正文段落，内容完整。" * 40


def browser_result(url=URL, **over):
    data = {"url": url, "title": "浏览器标题", "account": "测试公众号",
            "author": "测试作者", "published": "2026-12-21 13:19",
            "cover": "https://mmbiz.qpic.cn/cover/0?wx_fmt=jpeg",
            "text": BODY, "images": [], "links": [],
            "evidence": "PARTIAL", "note": "题图未加载"}
    data.update(over)
    return data


def script_info(url, evidence="PASS", title="脚本标题"):
    return {"url": url, "title": title, "account": "测试公众号",
            "author": "", "published": "", "cover": "", "description": "",
            "kind": "", "text": BODY, "images": [], "links": [],
            "note": "", "chars": len(BODY), "source": "desktop-ua",
            "evidence": evidence}


class AdminCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cache = str(Path(self.tmp.name) / "cache")

    def tearDown(self):
        self.tmp.cleanup()

    def entries(self):
        folder = Path(self.cache)
        return sorted(folder.glob("*.json")) if folder.exists() else []

    def entry_path(self, url):
        return wx._cache_path(self.cache, wx.article_identity(url))

    def seed(self, url, evidence="PASS", age_days=0, mtime_age=0):
        now = time.time()
        ok = wx.cache_store(self.cache, url, script_info(url, evidence))
        self.assertTrue(ok)
        path = self.entry_path(url)
        if age_days:  # age the entry in place, like time passing would
            entry = json.loads(path.read_text(encoding="utf-8"))
            entry["cached_at"] = now - age_days * 86400
            path.write_text(json.dumps(entry, ensure_ascii=False),
                            encoding="utf-8")
        os.utime(path, (now - mtime_age, now - mtime_age))
        return path

    def run_cli(self, argv, stdin_bytes=None):
        old_argv, old_stdin = sys.argv, sys.stdin
        sys.argv = ["wechat_article.py"] + argv
        if stdin_bytes is not None:
            sys.stdin = io.TextIOWrapper(io.BytesIO(stdin_bytes),
                                         encoding="utf-8")
        out = io.StringIO()
        try:
            with redirect_stdout(out):
                wx.main()
        except SystemExit as e:
            return e.code, out.getvalue()
        finally:
            sys.argv, sys.stdin = old_argv, old_stdin
        return 0, out.getvalue()


class TestBrowserStore(AdminCase):
    def test_store_then_hit_preserves_origin_and_evidence(self):
        report = wx.store_browser_result(self.cache, browser_result(
            images=["https://mmbiz.qpic.cn/a/0", "https://evil.example/x.png",
                    "//mmbiz.qlogo.cn/b/0"],
            links=[URL2, "https://evil.example/s/x", URL],
            cover="https://evil.example/cover.jpg"))
        self.assertTrue(report["stored"])
        self.assertEqual(report["reason"], "stored")
        self.assertEqual(report["filtered"],
                         {"images": 1, "links": 2, "cover": 1})
        hit = wx.cache_lookup(self.cache, URL + "?scene=99")
        self.assertEqual(hit["source"], "cache")
        self.assertEqual(hit["origin"], "browser")
        self.assertEqual(hit["original_source"], "browser")
        self.assertEqual(hit["evidence"], "PARTIAL")  # never upgraded
        self.assertIn("browser fallback", hit["note"])
        self.assertEqual(hit["images"], ["https://mmbiz.qpic.cn/a/0",
                                         "https://mmbiz.qlogo.cn/b/0"])
        self.assertEqual(hit["links"], [URL2])
        self.assertEqual(hit["cover"], "")

    def test_envelope_unwrap_defaults_and_short_pass_downgrade(self):
        data = {"results": [{"url": URL, "text": "短正文。"}]}
        report = wx.store_browser_result(self.cache, data)
        self.assertTrue(report["stored"])
        hit = wx.cache_lookup(self.cache, URL)
        self.assertEqual(hit["evidence"], "PARTIAL")  # missing -> PARTIAL
        self.assertEqual(hit["title"], "短正文。")
        report = wx.store_browser_result(
            self.cache, browser_result(URL2, text="只有一句。", evidence="PASS"))
        self.assertEqual(report["evidence"], "PARTIAL")

    def test_validation_rejects_and_stores_nothing(self):
        bad = [
            browser_result(title="环境异常", text="当前环境异常，完成验证后即可继续访问。"),
            browser_result(text="该内容已被发布者删除"),
            browser_result(url="https://evil.example/s/x"),
            browser_result(evidence="FAIL"),
            browser_result(text=123),
            browser_result(images="not-a-list"),
            browser_result(source="desktop-ua"),
            browser_result(text="   "),
            {"text": BODY},
            "not an object",
        ]
        for data in bad:
            with self.assertRaises(wx.ReadError, msg=repr(data)[:60]):
                wx.store_browser_result(self.cache, data)
        self.assertEqual(self.entries(), [])

    def test_long_article_about_captcha_is_accepted(self):
        report = wx.store_browser_result(self.cache, browser_result(
            title="谈谈环境异常", text="本文讨论环境异常与验证码。" + BODY))
        self.assertTrue(report["stored"])

    def test_fresh_script_entry_not_downgraded_by_browser(self):
        self.seed(URL, evidence="PASS")
        for evidence in ("PARTIAL", "PASS"):  # lower and equal both kept
            report = wx.store_browser_result(
                self.cache, browser_result(evidence=evidence, title="浏览器版"))
            self.assertFalse(report["stored"])
            self.assertEqual(report["reason"], "kept_existing")
        hit = wx.cache_lookup(self.cache, URL)
        self.assertEqual(hit["origin"], "desktop-ua")
        self.assertEqual(hit["title"], "脚本标题")
        # explicit force (--refresh) overwrites
        report = wx.store_browser_result(
            self.cache, browser_result(title="浏览器版"), force=True)
        self.assertTrue(report["stored"])
        self.assertEqual(wx.cache_lookup(self.cache, URL)["origin"], "browser")

    def test_higher_evidence_browser_and_expired_script_replace(self):
        self.seed(URL, evidence="PARTIAL")
        report = wx.store_browser_result(
            self.cache, browser_result(evidence="PASS", title="完整版"))
        self.assertTrue(report["stored"])  # PASS beats fresh PARTIAL script
        self.seed(URL2, evidence="PASS", age_days=31)  # expired script entry
        report = wx.store_browser_result(
            self.cache, browser_result(URL2, evidence="PARTIAL"))
        self.assertTrue(report["stored"])
        # newer browser replaces older browser; script replaces browser
        report = wx.store_browser_result(
            self.cache, browser_result(URL2, title="更新的浏览器版"))
        self.assertTrue(report["stored"])
        self.assertTrue(wx.cache_store(self.cache, URL2, script_info(URL2)))
        self.assertEqual(wx.cache_lookup(self.cache, URL2)["origin"],
                         "desktop-ua")

    def test_cli_store_file_and_stdin_and_rejection(self):
        f = Path(self.tmp.name) / "browser.json"
        f.write_text(json.dumps(browser_result(), ensure_ascii=False),
                     encoding="utf-8")
        code, out = self.run_cli(["--cache", self.cache,
                                  "--store-browser", str(f)])
        self.assertEqual(code, 0)
        report = json.loads(out)["results"][0]
        self.assertTrue(report["stored"])
        self.assertEqual(report["identity"], ["short", "TestArticle123"])
        # stdin, kept_existing is still exit 0 with stored=false
        code, out = self.run_cli(
            ["--cache", self.cache, "--store-browser", "-"],
            stdin_bytes=json.dumps(browser_result(URL2)).encode())
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["results"][0]["stored"])
        code, out = self.run_cli(
            ["--cache", self.cache, "--store-browser", "-"],
            stdin_bytes=b"{not json")
        self.assertEqual(code, 2)
        self.assertFalse(json.loads(out)["results"][0]["stored"])


class TestCapacity(AdminCase):
    def test_max_entries_lru_on_store_protects_just_written(self):
        self.seed(URL, mtime_age=300)
        self.seed(URL2, mtime_age=200)
        self.seed(URL3, mtime_age=100)
        ok = wx.cache_store(self.cache, URL4, script_info(URL4),
                            max_entries=3)
        self.assertTrue(ok)
        self.assertFalse(self.entry_path(URL).exists())  # oldest used goes
        for url in (URL2, URL3, URL4):
            self.assertTrue(self.entry_path(url).exists(), url)

    def test_max_mb_prune_and_protected_over_limit(self):
        self.seed(URL, mtime_age=100)
        size = self.entry_path(URL).stat().st_size
        tiny_mb = size / (1024 * 1024) * 1.5  # fits one entry, not two
        wx.cache_store(self.cache, URL2, script_info(URL2), max_mb=tiny_mb)
        self.assertFalse(self.entry_path(URL).exists())
        self.assertTrue(self.entry_path(URL2).exists())
        # a single entry larger than the cap is protected, kept over limit
        report = wx.cache_prune(self.cache, max_mb=0.000001,
                                protect=[self.entry_path(URL2)])
        self.assertEqual(report["deleted"], 0)
        self.assertTrue(report["over_limit_after"])

    def test_expired_and_corrupt_deleted_first(self):
        self.seed(URL2, mtime_age=9999)                # fresh, long unused
        self.seed(URL, age_days=31, mtime_age=0)       # expired, recently used
        corrupt = Path(self.cache) / ("a" * 64 + ".json")
        corrupt.write_text("{broken", encoding="utf-8")
        report = wx.cache_prune(self.cache)  # within capacity, still cleans
        self.assertEqual(report["deleted_by_reason"]["expired"], 1)
        self.assertEqual(report["deleted_by_reason"]["corrupt"], 1)
        self.assertFalse(self.entry_path(URL).exists())
        self.assertTrue(self.entry_path(URL2).exists())

    def test_hit_touch_updates_lru_mcp_hit_does_not(self):
        path = self.seed(URL, mtime_age=5000)
        before = path.stat().st_mtime
        hit = wx.read_article_cached(URL, cache_dir=self.cache)
        self.assertEqual(hit["source"], "cache")
        self.assertGreater(path.stat().st_mtime, before)
        os.utime(path, (before, before))
        d = json.loads(server.read_article(URL, cache_dir=self.cache))
        self.assertEqual(d["source"], "cache")
        self.assertEqual(path.stat().st_mtime, before)  # MCP writes nothing


class TestAdminCommands(AdminCase):
    def test_stats_prune_dry_run_and_clear(self):
        wx.store_browser_result(self.cache, browser_result(URL2))
        self.seed(URL, age_days=31)
        code, out = self.run_cli(["--cache", self.cache, "--cache-stats"])
        self.assertEqual(code, 0)
        stats = json.loads(out)["cache_stats"]
        self.assertEqual(stats["entries"], 2)
        self.assertEqual(stats["expired_entries"], 1)
        self.assertEqual(stats["fresh_entries"], 1)
        self.assertEqual(stats["origins"], {"desktop-ua": 1, "browser": 1})
        self.assertEqual(stats["limits"]["max_entries"], 500)
        # dry-run reports but deletes nothing
        code, out = self.run_cli(["--cache", self.cache, "--cache-prune",
                                  "--dry-run"])
        report = json.loads(out)["cache_prune"]
        self.assertEqual(report["deleted"], 1)
        self.assertEqual(len(self.entries()), 2)
        code, out = self.run_cli(["--cache", self.cache, "--cache-prune"])
        self.assertEqual(json.loads(out)["cache_prune"]["deleted"], 1)
        self.assertEqual(len(self.entries()), 1)
        # clear removes the rest
        code, out = self.run_cli(["--cache", self.cache, "--cache-clear"])
        self.assertEqual(json.loads(out)["cache_clear"]["deleted"], 1)
        self.assertEqual(self.entries(), [])
        # stats on a missing directory creates nothing
        missing = str(Path(self.tmp.name) / "nope")
        code, out = self.run_cli(["--cache", missing, "--cache-stats"])
        self.assertEqual(json.loads(out)["cache_stats"]["entries"], 0)
        self.assertFalse(Path(missing).exists())

    def test_unrelated_and_symlink_files_untouched(self):
        self.seed(URL)
        folder = Path(self.cache)
        notes = folder / "notes.txt"
        notes.write_text("keep me", encoding="utf-8")
        other = folder / "abc.json"
        other.write_text("{}", encoding="utf-8")
        target = Path(self.tmp.name) / "target.json"
        target.write_text("{}", encoding="utf-8")
        link = folder / ("b" * 64 + ".json")
        try:
            link.symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        code, out = self.run_cli(["--cache", self.cache, "--cache-clear"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["cache_clear"]["deleted"], 1)
        self.assertTrue(notes.exists() and other.exists() and link.is_symlink())
        self.assertEqual(target.read_text(encoding="utf-8"), "{}")

    def test_cli_param_validation(self):
        f = str(Path(self.tmp.name) / "b.json")
        for argv in (["--store-browser", f],                       # no --cache
                     ["--cache-stats"],                            # no --cache
                     ["--cache", self.cache, "--cache-max-entries", "-1", URL],
                     ["--cache", self.cache, "--cache-max-mb", "-1", URL],
                     ["--cache-max-entries", "10", URL],           # needs --cache
                     ["--cache", self.cache, "--cache-stats", URL],
                     ["--cache", self.cache, "--dry-run", URL],
                     ["--cache", self.cache, "--cache-clear", "--cache-ttl", "7"],
                     ["--cache", self.cache, "--cache-stats", "--cache-prune"],
                     ["--cache", self.cache, "--store-browser", f, URL]):
            code, _ = self.run_cli(argv)
            self.assertEqual(code, 2, argv)

    def test_mcp_browser_origin_hit_and_status(self):
        wx.store_browser_result(self.cache, browser_result())
        d = json.loads(server.read_article(URL, cache_dir=self.cache))
        result = d["results"][0]
        self.assertEqual(result["source"], "cache")
        self.assertEqual(result["origin"], "browser")
        self.assertEqual(result["original_source"], "browser")
        status = json.loads(server.channel_status())
        cache = status["channels"]["cache"]
        self.assertEqual(cache["default_max_entries"], 500)
        self.assertEqual(cache["default_max_mb"], 200.0)
        self.assertIn("--store-browser", cache["note"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

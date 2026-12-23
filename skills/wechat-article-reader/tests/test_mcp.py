#!/usr/bin/env python3
"""Offline MCP tool-layer tests: no network, no mcp package required.

    python3 tests/test_mcp.py
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mcp"))
import server  # noqa: E402

URL = "https://mp.weixin.qq.com/s/TestArticle123"


def fake_info(url, **kw):
    return {"url": url, "title": "测试标题", "account": "测试公众号",
            "author": "测试作者", "published": "2026-12-21 13:19",
            "cover": "", "description": "", "kind": "", "text": "正文" * 40,
            "images": [], "links": [], "note": "", "chars": 80,
            "source": "desktop-ua",
            "evidence": "PARTIAL" if kw.get("meta_only") else "PASS"}


class TestMcpTools(unittest.TestCase):
    def setUp(self):
        self.orig = server.wx.read_article
        self.calls = []

        def fake(url, **kw):
            self.calls.append((url, kw))
            return fake_info(url, **kw)
        server.wx.read_article = fake

    def tearDown(self):
        server.wx.read_article = self.orig

    def test_tool_registry(self):
        self.assertEqual(sorted(server.TOOLS),
                         ["article_metadata", "channel_status",
                          "read_article", "read_articles"])

    def test_read_article_envelope(self):
        d = json.loads(server.read_article(URL))
        self.assertEqual(d["source"], "desktop-ua")
        self.assertEqual(d["evidence"], "PASS")
        self.assertEqual(d["results"][0]["title"], "测试标题")

    def test_max_chars_cut_downgrades(self):
        d = json.loads(server.read_article(URL, max_chars=10))
        self.assertEqual(d["evidence"], "PARTIAL")
        self.assertTrue(d["results"][0]["cut"])

    def test_invalid_link_structured_error(self):
        server.wx.read_article = self.orig  # real validation, no network
        d = json.loads(server.read_article("https://example.com/s/abc"))
        err = d["results"][0]["error"]
        self.assertEqual(err["code"], "invalid_url")
        self.assertEqual(err["next_action"], "fix_input")
        self.assertEqual(d["evidence"], "FAIL")

    def test_parameter_bounds(self):
        for call in (lambda: server.read_article(URL, timeout=99),
                     lambda: server.read_article(URL, timeout=1),
                     lambda: server.read_article(URL, max_chars=-1),
                     lambda: server.read_articles([URL], delay=61),
                     lambda: server.read_articles([]),
                     lambda: server.read_articles([URL] * 21),
                     lambda: server.article_metadata(""),
                     lambda: server.read_article(URL, timeout=True)):
            d = json.loads(call())
            self.assertEqual(d["results"][0]["error"]["code"], "invalid_input")
            self.assertEqual(d["results"][0]["error"]["next_action"], "fix_input")
        self.assertEqual(self.calls, [])  # validation happens before any fetch

    def test_batch_dedupe_and_isolation(self):
        def flaky(url, **kw):
            self.calls.append((url, kw))
            if "Bad" in url:
                raise server.wx.ReadError("blocked", code="captcha_blocked")
            return fake_info(url, **kw)
        server.wx.read_article = flaky
        d = json.loads(server.read_articles(
            [URL, URL + "?scene=1&poc_token=x",
             "https://mp.weixin.qq.com/s/BadOne"], delay=0))
        self.assertEqual(len(self.calls), 2)  # tracking variant read once
        self.assertEqual(len(d["results"]), 2)
        self.assertEqual(d["evidence"], "PARTIAL")
        err = d["results"][1]["error"]
        self.assertEqual(err["next_action"], "browser_fallback")

    def test_metadata_is_partial(self):
        d = json.loads(server.article_metadata(URL))
        self.assertEqual(d["evidence"], "PARTIAL")
        self.assertTrue(self.calls[0][1]["meta_only"])

    def test_channel_status_no_network(self):
        d = json.loads(server.channel_status())
        self.assertEqual(d["channels"]["desktop-ua"]["status"], "not_probed")
        self.assertFalse(d["writes_files"])
        self.assertEqual(self.calls, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)

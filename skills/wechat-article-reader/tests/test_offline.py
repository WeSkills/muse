#!/usr/bin/env python3
"""Offline parser tests: constructed HTML fixtures, no network.

    python3 -m unittest discover -s tests -v     (from the skill root)
    python3 tests/test_offline.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import wechat_article as wx  # noqa: E402

URL = "https://mp.weixin.qq.com/s/TestArticle123"

ARTICLE = """<!DOCTYPE html><html><head>
<meta property="og:title" content="测试标题">
<meta property="og:description" content="测试摘要">
<meta property="og:image" content="https://mmbiz.qpic.cn/cover/0?wx_fmt=jpeg">
<meta name="author" content="测试作者">
<script>var nickname = htmlDecode("测试公众号"); var ct = "1766293140";</script>
</head><body>
<h1 id="activity-name">测试标题</h1>
<div id="js_content">
<p>第一段，带<strong>加粗</strong>和<a href="https://mp.weixin.qq.com/s/Other">链接</a>。</p>
<h2>小节标题</h2>
<ul><li>要点一</li><li>要点二</li></ul>
<ol><li>第一步</li><li>第二步</li></ol>
<blockquote><p>引用一句</p></blockquote>
<pre><code>x = 1
print(x)</code></pre>
<table><tr><th>列A</th><th>列B</th></tr><tr><td>1</td><td>2</td></tr></table>
<p><img data-src="https://mmbiz.qpic.cn/img/0?wx_fmt=png"></p>
<p>结尾段。</p>
</div>
<div class="rich_media_tool">点赞 在看 分享</div>
</body></html>"""

CAPTCHA = """<html><head><title>环境异常</title></head><body>
<div id="verify-captcha"></div><p>当前环境异常，完成验证后即可继续访问。</p>
<script src="https://captcha.gtimg.com/TCaptcha.js"></script></body></html>"""

DELETED = "<html><body><p>该内容已被发布者删除</p></body></html>"

IMAGE_POST = """<html><head>
<meta property="og:title" content="图片帖">
<meta property="og:description" content="图片说明">
<script>var item_show_type = "8";</script></head><body>
<div id="js_image_content">
<img data-src="https://mmbiz.qpic.cn/a/0?wx_fmt=jpeg">
<img data-src="https://mmbiz.qpic.cn/b/0?wx_fmt=jpeg">
</div></body></html>"""


class TestParseArticle(unittest.TestCase):
    def setUp(self):
        self.info = wx.parse_page(ARTICLE, URL, with_images=True)

    def test_metadata(self):
        self.assertEqual(self.info["title"], "测试标题")
        self.assertEqual(self.info["account"], "测试公众号")
        self.assertEqual(self.info["author"], "测试作者")
        self.assertEqual(self.info["cover"], "https://mmbiz.qpic.cn/cover/0?wx_fmt=jpeg")
        self.assertTrue(self.info["published"].startswith("2025-12-21"))  # ct, Beijing

    def test_evidence_pass(self):
        self.assertEqual(self.info["evidence"], "PASS")
        self.assertEqual(self.info["source"], "desktop-ua")

    def test_markdown_structure(self):
        t = self.info["text"]
        for needle in ("**加粗**", "[链接](https://mp.weixin.qq.com/s/Other)",
                       "## 小节标题", "- 要点一", "1. 第一步", "> 引用一句",
                       "```\nx = 1", "| 列A | 列B |", "|---|---|", "| 1 | 2 |",
                       "![image 1](https://mmbiz.qpic.cn/img/0?wx_fmt=png)", "结尾段。"):
            self.assertIn(needle, t)
        self.assertNotIn("点赞 在看", t)  # page chrome after the body is excluded

    def test_images_collected(self):
        self.assertEqual(self.info["images"], ["https://mmbiz.qpic.cn/img/0?wx_fmt=png"])

    def test_meta_only_is_partial(self):
        info = wx.parse_page(ARTICLE, URL, meta_only=True)
        self.assertEqual(info["evidence"], "PARTIAL")
        self.assertEqual(info["title"], "测试标题")
        self.assertEqual(info["text"], "")


class TestBlockPages(unittest.TestCase):
    def test_captcha_is_fail_not_article(self):
        with self.assertRaises(wx.ReadError) as cm:
            wx.parse_page(CAPTCHA, URL)
        self.assertEqual(cm.exception.code, "captcha_blocked")
        self.assertEqual(cm.exception.evidence, "FAIL")

    def test_deleted(self):
        with self.assertRaises(wx.ReadError) as cm:
            wx.parse_page(DELETED, URL)
        self.assertEqual(cm.exception.code, "deleted")

    def test_empty_body_unknown(self):
        with self.assertRaises(wx.ReadError) as cm:
            wx.parse_page("<html><body><p>hello</p></body></html>", URL)
        self.assertEqual(cm.exception.code, "empty_body")
        self.assertEqual(cm.exception.evidence, "UNKNOWN")

    def test_article_about_captcha_not_blocked(self):
        page = ARTICLE.replace("第一段", "本文讨论环境异常与请输入验证码的问题。第一段")
        info = wx.parse_page(page, URL)
        self.assertEqual(info["evidence"], "PASS")


class TestImagePost(unittest.TestCase):
    def test_image_post_partial_with_image_links(self):
        info = wx.parse_page(IMAGE_POST, URL, with_images=True)
        self.assertEqual(info["evidence"], "PARTIAL")
        self.assertEqual(len(info["images"]), 2)


class TestCleanUrl(unittest.TestCase):
    def test_accepts_short_and_long_links(self):
        self.assertEqual(wx.clean_url("https://mp.weixin.qq.com/s/abc123"),
                         "https://mp.weixin.qq.com/s/abc123")
        self.assertTrue(wx.clean_url(
            "mp.weixin.qq.com/s?__biz=X&mid=1&idx=1&sn=Y").startswith("https://"))
        self.assertEqual(wx.clean_url("「https://mp.weixin.qq.com/s/abc123」"),
                         "https://mp.weixin.qq.com/s/abc123")

    def test_rejects_other_hosts_and_paths(self):
        for bad in ("https://example.com/s/abc",
                    "https://mp.weixin.qq.com.evil.example/s/abc",
                    "https://mp.weixin.qq.com/mp/profile_ext?action=home",
                    "https://user:pass@mp.weixin.qq.com/s/abc"):
            with self.assertRaises(wx.ReadError) as cm:
                wx.clean_url(bad)
            self.assertEqual(cm.exception.code, "invalid_url", bad)


class TestGuards(unittest.TestCase):
    def test_image_host_whitelist(self):
        self.assertTrue(wx.is_image_host("mmbiz.qpic.cn"))
        self.assertTrue(wx.is_image_host("mmbiz.qlogo.cn"))
        self.assertFalse(wx.is_image_host("evilqpic.cn"))
        self.assertFalse(wx.is_image_host("qpic.cn.evil.example"))

    def test_redirect_guard_refuses_other_host(self):
        guard = wx.GuardedRedirects(wx.is_article_host)
        req = wx.urllib.request.Request(URL)
        with self.assertRaises(wx.ReadError) as cm:
            guard.redirect_request(req, None, 302, "Found", {},
                                   "https://evil.example/steal")
        self.assertEqual(cm.exception.code, "redirect_blocked")


class TestFallbackContract(unittest.TestCase):
    def test_browser_fallback_codes(self):
        for code in ("captcha_blocked", "transport_error", "empty_body"):
            self.assertEqual(wx.next_action_for(code), "browser_fallback", code)
        self.assertEqual(wx.next_action_for("rate_limited"), "wait_and_retry_later")
        self.assertEqual(wx.next_action_for("deleted"), "none")
        self.assertEqual(wx.next_action_for("invalid_url"), "fix_input")

    def test_error_result_shape(self):
        r = wx.error_result(URL, "captcha_blocked", "blocked")
        self.assertEqual(r["evidence"], "FAIL")
        self.assertEqual(r["error"]["next_action"], "browser_fallback")

    def test_default_timeout_is_short(self):
        self.assertEqual(wx.TIMEOUT, 12)

    def test_timeout_is_not_retried(self):
        calls = []

        class FakeOpener:
            def open(self, req, timeout=None):
                calls.append(timeout)
                raise TimeoutError("timed out")

        orig = wx.urllib.request.build_opener
        wx.urllib.request.build_opener = lambda *a, **k: FakeOpener()
        try:
            with self.assertRaises(wx.ReadError) as cm:
                wx.http_get(URL)
        finally:
            wx.urllib.request.build_opener = orig
        self.assertEqual(cm.exception.code, "transport_error")
        self.assertEqual(calls, [12])  # one attempt only: fail fast to browser


class TestRound2(unittest.TestCase):
    def _fake_opener(self, fn):
        orig = wx.urllib.request.build_opener
        wx.urllib.request.build_opener = lambda *a, **k: fn()
        self.addCleanup(setattr, wx.urllib.request, "build_opener", orig)

    def test_gzip_bomb_capped(self):
        import gzip as gz
        import io

        class Resp(io.BytesIO):
            def geturl(self):
                return URL
            headers = {"Content-Type": "text/html"}
            def __enter__(self):
                return self
            def __exit__(self, *a):
                return False

        bomb = gz.compress(b"A" * 200000)
        self._fake_opener(lambda: type("O", (), {"open": lambda s, r, timeout=None: Resp(bomb)})())
        with self.assertRaises(wx.ReadError) as cm:
            wx.http_get(URL, limit=10000)
        self.assertEqual(cm.exception.code, "too_large")

    def test_http_429_and_403_mapping_no_retry(self):
        for code, want, action in ((429, "rate_limited", "wait_and_retry_later"),
                                   (403, "captcha_blocked", "browser_fallback")):
            calls = []

            def make(code=code, calls=calls):
                class O:
                    def open(self, req, timeout=None):
                        calls.append(1)
                        raise wx.urllib.error.HTTPError(
                            URL, code, "x", {"Retry-After": "60"}, None)
                return O()
            self._fake_opener(make)
            with self.assertRaises(wx.ReadError) as cm:
                wx.http_get(URL)
            self.assertEqual(cm.exception.code, want)
            self.assertEqual(wx.next_action_for(cm.exception.code), action)
            self.assertEqual(len(calls), 1)
            if code == 429:
                self.assertIn("Retry-After: 60", str(cm.exception))

    def test_metadata_variants(self):
        m = wx.metadata('<meta content="T1" property="og:title">'
                        "<meta property='og:image' content='https://mmbiz.qpic.cn/c'>")
        self.assertEqual((m["title"], m["cover"]), ("T1", "https://mmbiz.qpic.cn/c"))
        m = wx.metadata("<h1 id='activity-name'>T3</h1><script>var nickname='ACC';"
                        "var author=\"AU\"; var publish_time='2026-01-02 03:04';</script>")
        self.assertEqual((m["title"], m["account"], m["author"], m["published"]),
                         ("T3", "ACC", "AU", "2026-01-02 03:04"))

    def test_table_no_th_and_nested(self):
        page = ('<div id="js_content"><table><tr><td>a</td><td>b</td></tr>'
                '<tr><td>1</td><td>2</td></tr></table><p>' + "pad " * 20 + "</p></div>")
        text, _, _ = wx.body_markdown(page, False)
        self.assertIn("| a | b |", text)          # row 1 stays data
        self.assertTrue(text.startswith("| | |"))
        page = ('<div id="js_content"><table><tr><th>o</th><td><table>'
                '<tr><td>i1</td><td>i2</td></tr></table></td></tr></table><p>'
                + "pad " * 20 + "</p></div>")
        text, _, _ = wx.body_markdown(page, False)
        self.assertIn("i1; i2", text)
        self.assertNotIn("\\|", text)

    def test_images_dedupe_and_external_not_collected(self):
        page = ('<div id="js_content"><p><img data-src="https://mmbiz.qpic.cn/a/0">'
                '<img data-src="https://mmbiz.qpic.cn/a/0">'
                '<img src="https://evil.example/x.png"></p><p>' + "pad " * 20 + "</p></div>")
        text, images, _ = wx.body_markdown(page, True)
        self.assertEqual(images, ["https://mmbiz.qpic.cn/a/0"])
        self.assertIn("evil.example", text)  # visible in text, never downloaded

    def test_paren_href_and_sublinks(self):
        page = ('<div id="js_content"><p><a href="https://example.com/a_(b)">p</a> '
                '<a href="https://mp.weixin.qq.com/s/Sub1?scene=1">s</a></p><p>'
                + "pad " * 20 + "</p></div>")
        info = wx.parse_page(page, URL)
        self.assertIn("[p](https://example.com/a_%28b%29)", info["text"])
        self.assertEqual(info["links"], ["https://mp.weixin.qq.com/s/Sub1?scene=1"])

    def test_charset_gbk(self):
        self.assertEqual(wx.decode_page("中文".encode("gbk"), "text/html; charset=gbk"), "中文")
        self.assertIn("中文", wx.decode_page(b'<meta charset="gbk">' + "中文".encode("gbk")))

    def test_dedupe_canonical(self):
        urls = ["https://mp.weixin.qq.com/s/ABC?scene=1",
                "https://mp.weixin.qq.com/s/ABC?poc_token=x",
                "https://mp.weixin.qq.com/s?__biz=B&mid=1&idx=1&sn=S&scene=2",
                "https://mp.weixin.qq.com/s?__biz=B&mid=1&idx=2&sn=S2",
                "https://mp.weixin.qq.com/s/DEF"]
        self.assertEqual(len(wx.dedupe_urls(urls)), 4)

    def test_url_file(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("# comment\n\nhttps://mp.weixin.qq.com/s/A\n  https://mp.weixin.qq.com/s/B  \n")
            name = f.name
        self.assertEqual(wx.read_url_file(name),
                         ["https://mp.weixin.qq.com/s/A", "https://mp.weixin.qq.com/s/B"])

    def test_short_body_partial(self):
        info = wx.parse_page('<meta property="og:title" content="t">'
                             '<div id="js_content"><p>short</p></div>', URL)
        self.assertEqual(info["evidence"], "PARTIAL")
        self.assertIn("Very short", info["note"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

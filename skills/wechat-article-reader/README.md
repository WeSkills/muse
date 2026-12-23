# wechat-article-reader

Read public WeChat Official Account articles （微信公众号文章，
`mp.weixin.qq.com` links) as clean Markdown — title, account, author,
publish time, cover — with no login, no cookie, no token and nothing
to install (Python 3.9+ standard library only).

把公众号链接发给助手，拿回干净的 Markdown。不用登录、不用 cookie、
不用装任何依赖。

## Use / 使用

```bash
python3 scripts/wechat_article.py "https://mp.weixin.qq.com/s/XXXXXXXX"
python3 scripts/wechat_article.py LINK1 LINK2 --max-chars 8000
python3 scripts/wechat_article.py LINK --json          # {source, evidence, results}
python3 scripts/wechat_article.py LINK --meta-only     # metadata only (PARTIAL)
python3 scripts/wechat_article.py LINK --save ~/Notes/wechat --download-images
python3 scripts/wechat_article.py LINK --timeout 12   # 3-30s, default 12, no timeout retry
python3 scripts/wechat_article.py --file urls.txt     # one link per line, # comments skipped
python3 scripts/wechat_article.py LINK --cache ~/Notes/wechat-cache  # opt-in cache, off by default
python3 scripts/wechat_article.py --cache DIR --store-browser result.json  # ingest browser-fallback read
python3 scripts/wechat_article.py --cache DIR --cache-stats     # cache report (read-only)
python3 scripts/wechat_article.py --cache DIR --cache-prune --dry-run
python3 tests/test_offline.py                          # offline parser tests
python3 tests/test_mcp.py                              # offline MCP tool tests
python3 tests/test_cache.py                            # offline cache tests
python3 tests/test_cache_admin.py                      # browser ingest + capacity/admin tests
python3 tests/test_identity_alias.py                   # short<->long identity/alias tests
```

| Option | What it does |
|---|---|
| several links | read in turn, `--delay` seconds apart (default 2.0); one failure doesn't stop the batch; short/long forms of the same article reuse the first read once its identity is learned (`deduped`, no second request) |
| `--max-chars N` | cut printed body after N chars (default 30000, `0` = whole); evidence becomes PARTIAL |
| `--images` | keep image links in the text |
| `--meta-only` | title/account/author/published/cover/description only |
| `--save FOLDER` | save each article as `DATE TITLE.md` |
| `--download-images` | with `--save`: download up to 50 images (`*.qpic.cn` / `*.qlogo.cn` only) |
| `--json` | `{source, evidence, results}` envelope with per-article evidence, error codes and `next_action` |
| `--timeout SECONDS` | per-request timeout 3–30 (default 12); timeouts are not retried, so a blocked network fails fast |
| `--file FILE` | read links from a file (one per line, `#` comments skipped); merged with CLI links and deduped by article identity, tracking parameters ignored |
| `--cache DIR` | opt-in local cache (off by default): successes stored by canonical identity (long form preferred, hashed filenames) plus alias files for the other link form, so short and long links hit the same entry once either was read; fresh hits served as `source=cache` with no request; failures and `--meta-only` never stored |
| `--cache-ttl DAYS` | cache freshness, >0–3650 (default 30; needs `--cache`); expired entries are never served stale |
| `--refresh` | with `--cache`: bypass lookup, re-read, update the entry on success; with `--store-browser`: force-overwrite a fresh script entry |
| `--store-browser FILE` | with `--cache`: ingest one browser-fallback result (JSON file or `-` stdin) as `origin=browser`, validated (WeChat URL, PASS/PARTIAL, no verification pages); include `final_url` or `biz`/`mid`/`idx`/`sn` to teach the short<->long alias; never downgrade-overwrites a fresh script entry |
| `--cache-max-entries N` / `--cache-max-mb N` | cache capacity (defaults 500 entries / 200 MB, `0` = unlimited; aliases don't count as entries but their bytes count); after each store, expired/corrupt/orphan-alias then least-recently-used entries are pruned |
| `--cache-stats` / `--cache-prune` / `--cache-clear` | cache management (JSON, no links): read-only report / delete expired+over-capacity / delete all entries; `--dry-run` previews prune/clear |

Exit codes: `0` all read · `2` bad input · `3` at least one article
could not be read. Evidence grades: PASS full body, PARTIAL
preview/caption/meta-only/cut/very-short-body, FAIL blocked/deleted/unreachable,
UNKNOWN page without a readable body. A verification page
（环境异常） is always reported as `captcha_blocked`, never as the
article. JSON results also list sub-article links found in the
body (`links`, collection posts) without auto-reading them. Cache
hits keep their original evidence grade and carry `cached_at` plus
`origin` (`desktop-ua` script read or `browser` fallback read) — a
cache copy, not a live read; the original may have been edited or
deleted since. Results carry `identity`/`aliases`: the canonical
article identity learned from the page (`msg_link`, `og:url`, final
URL, `var biz/mid/idx/sn`) and the other known link forms. First
sight of one form when only the other is cached (no alias yet) still
needs one read to learn the mapping — the URLs alone don't reveal
it. The cache directory holds full article text, so its privacy is
the user's to manage.

## MCP server

`mcp/server.py` exposes `read_article` / `read_articles` /
`article_metadata` / `channel_status` to MCP clients
(`pip install "mcp<2"`, stdio; config examples in `mcp/README.md`).
Same `{source, evidence, results}` envelope and `next_action`
browser-fallback contract as the CLI; read-only and never writes
files — saving stays CLI-only. Passing `cache_dir` explicitly lets
it read the CLI cache read-only (hits: `source=cache`, short/long
alias hits included); it never writes or refreshes entries or
aliases.

## Limits / 限制

- Public articles only: no login-gated, followers-only or paid body
  beyond the free preview; no comments or read counts; no account
  following or in-WeChat search.
- Data-centre IPs often get WeChat's "环境异常" human check, and
  direct fetches may time out. The script reports that honestly
  (`captcha_blocked` / `transport_error`, `next_action:
  browser_fallback`) instead of guessing; the agent then opens the
  same URL in a real browser, passes the slider check read-only, and
  reports it as `source: browser` with its own evidence grade (full
  protocol in `SKILL.md`). 机房 IP 常撞「环境异常」或直连超时，
  脚本如实报错并给出浏览器兜底信号，不拿验证页冒充正文。

## Provenance / 来源

Based on [cathyzhang0905/wechat-article-reader](https://github.com/cathyzhang0905/wechat-article-reader)
(MIT, commit `ac063ec`), with captcha/meta detection ideas adapted
from [Diyforfun2026/wechat-article-skill](https://github.com/Diyforfun2026/wechat-article-skill)
(MIT) — its curl_cffi / Chrome-CDP / Sogou fallback tiers were not
adopted. Local modifications by WeSkills are listed in `SKILL.md`
(Provenance) and `LICENSE`.

## License

MIT — see `LICENSE` (upstream copyright notices retained).

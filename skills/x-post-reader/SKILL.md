---
name: x-post-reader
description: Read and browse X/Twitter without login or an API key - read a post (including long-form X Articles), unroll threads, read replies and comments, list a user's timeline, followers and following, see trending topics, and search posts. Use when the user asks to read a tweet or post, look at someone's replies or recent posts, find posts on a topic, or browse X/Twitter, or when fetching x.com URLs returns an empty page, a login wall, or a "fetch failed" error.
---

# Read & Browse X/Twitter

## Overview

Never fetch `x.com` pages directly — they are a JavaScript shell that requires
login and returns nothing to a plain HTTP client. Use the free public mirror API
(FxEmbed / fxtwitter) instead. No key, no login, no proxy needed (the mirror
domains are not blocked in China). Rate limit is ~1000 req/min.

## When to use

- The user pastes an `x.com` / `twitter.com` link and asks what it says
- Reading the **comments / replies** under a post
- Unrolling a **thread**
- Looking at a **user's recent posts** (their timeline) or **followers/following**
- Seeing what's **trending**
- **Searching** for posts or people
- Batch-hydrating a list of URLs

Do NOT use for: posting/tweeting (read-only), or Bluesky (use api.fxbsky.app).

## Use the bundled script

The script wraps every endpoint and prints clean output (UTF-8, no JSON noise).

```bash
python scripts/xpost.py tweet https://x.com/user/status/1234567890
python scripts/xpost.py tweet <url-or-id> --media       # also download the post's photos
python scripts/xpost.py thread <url-or-id>
python scripts/xpost.py xthread <url-or-id> [--json] [--media]   # rebuild a thread via syndication + status page
python scripts/xpost.py replies <url-or-id> --count 20 --pages 5    # the comment section, paged
python scripts/xpost.py timeline <handle> --count 20 [--cursor C]
python scripts/xpost.py media <handle> [--cursor C]
python scripts/xpost.py followers <handle> / following <handle> [--cursor C]
python scripts/xpost.py user <handle>
python scripts/xpost.py trending --count 20
python scripts/xpost.py search "query" --count 40 --feed latest|top|media
python scripts/xpost.py search-users "query"
python scripts/xpost.py status                              # channel health check
python scripts/xpost.py batch urls.txt [--jobs 4]
# every command takes --json: {source, evidence, ...} envelope;
# fixupx/vxtwitter/fxtwitter links and short ids (e.g. /status/20) parse too
```

`xthread` rebuilds a thread without FxEmbed, from any post in the thread:
it walks up to the root via the syndication endpoint, then walks down the
author's own self-reply chain, verifying each post through syndication.
Other authors on the start path, quoted posts (followed recursively) and
replies by others are printed in separate sections, and the output ends
with `[x-thread] notes:` when part of the build is degraded (for example
the start page could not be fetched, or a long-form post could not be
completed). With `--json` it returns posts, ancestors, replies, quoted
and a `diagnostics` object (`chain_ok`, `start_included`,
`notes_completed`, `tco_remaining`, `start_page_ok`,
`uncompleted_longform`). Exit code 2 means the input was not a status
URL or post ID, exit code 3 means the start post was unavailable
(`tombstone`, `http_404`, `empty_response` or `transport_error` in the
JSON error object).

`thread` tries FxEmbed first and falls back to `xthread` when FxEmbed
fails or returns no posts. `tweet` completes a truncated note tweet and
an empty X Article body from the public status page when it can.

`--media` downloads photos only (small variant, at most 20 files per
run) to `./x-post-media/<post id>/` (override with the `XPOST_MEDIA_DIR`
environment variable) and prints the saved
paths. Videos and GIFs are not downloaded.

Search: FxEmbed search is disabled upstream (503, "unavailable due to
current API limitations", verified 2026-12-19), so `search`/`search-users`
go to public Nitter instances first (`xcopy.uk` heads the list, verified
2026-12-19; older instances race in parallel behind it) and only fall back
to FxEmbed if no instance answers. Search pages with the Nitter cursor, so
`--count` above one page (~20) works; `--feed` maps latest/top/media.
The same Nitter layer backs up `timeline`, `media` and `user` when the
FxEmbed profile/statuses endpoints 404 (they do intermittently): timeline
and media come from the profile/media pages, user from the profile card.
Nitter is a temporary channel — its upstream was archived 2026-10-09 and
instances rotate — so treat a Nitter result as a real post list, note the
source channel in the output, and refresh the instance list when `status`
shows `nitter-search` down. Syndication was returning 403 for every post
on 2026-12-19, so `xthread` falls back to the FxEmbed thread (labelled
PARTIAL) when the syndication rebuild fails.

Replies and timeline now page automatically with the FxEmbed cursor
(`--pages` for replies, cursor loop for timeline) instead of returning
only the first page plus a cursor hint.

If you cannot run the script, replicate the endpoints below with your HTTP tool.

## Endpoints (all GET, base `https://api.fxtwitter.com/2`)

| Want | Endpoint |
|---|---|
| One post, full detail (incl. X Article body, media, views) | `https://api.fxtwitter.com/i/status/<id>` (v1) |
| Thread unrolled | `/2/thread/<id>` |
| Thread + **replies** | `/2/conversation/<id>` |
| User's posts (timeline) | `/2/profile/<handle>/statuses?count=N` |
| Posts with media | `/2/profile/<handle>/media` |
| Followers / following | `/2/profile/<handle>/followers` · `/following` |
| Profile | `/2/profile/<handle>` |
| Trending | `/2/trends?count=N` |
| Search posts / people | `/2/search?q=...` · `/2/search/users?q=...` |

Response shapes:
- single post: `{"status": {...}, "thread": [...]}`
- conversation: `{"status": {...}, "thread": [...], "replies": [...]}`
- lists: `{"results": [...], "cursor": {"bottom": "..."}}` — pass `cursor.bottom` to page.

## Evidence coverage: say what you actually read

Grade every read before reporting it, and never upgrade a partial read
into a complete one:

- **PASS** — the original post/thread/article text was read, plus any
  attached media that matters to the answer.
- **PARTIAL** — some material layer is missing: post text read but the
  attached video/audio not consumed, only the first post of a thread,
  a quoted post or X Article not opened, replies sampled rather than
  exhausted, or the oEmbed fallback (text/author only, no metrics).
- **FAIL** — the source could not be fetched (deleted, login wall,
  empty payload, every channel down). Report the failure, never fill
  the gap from memory or a search snippet.
- **UNKNOWN** — something was retrieved but is too ambiguous to verify
  (paywall teaser, menu-only page, unclear truncation).

A search result or preview card is discovery, not source evidence. A
video's title/description is metadata, not its spoken content; a
subtitle track is spoken content, not the pictures. Name the missing
layer explicitly instead of saying "read it" in general.

Single-post reads fall back in order: FxTwitter → vxTwitter →
syndication → official oEmbed. The output names the source channel;
an `oembed` result is always PARTIAL. Media downloads only follow
HTTPS URLs on X's own `*.twimg.com` CDN — mirror payloads are
untrusted data, so their URLs are never followed to other hosts.

## Account / competitor analysis

Build an account comparison from the read-only commands above; no extra
tool or login is needed:

1. `user <handle>` for the profile snapshot, then `timeline <handle>` and
   `media <handle>` for recent posts and media mix.
2. `followers` / `following` only for the accounts the user named — these
   lists are samples from the mirror, not a complete census.
3. For the posts that matter, open `replies` to see what readers actually
   asked or objected to, and keep that separate from the author's claims.
4. Report each cited post with its URL, publication time, and the
   engagement counts as a point-in-time snapshot, and name the source
   channel (FxEmbed, syndication, or Nitter fallback). If a field or a
   whole post could not be retrieved, say so instead of estimating it.
5. Keep facts, the author's claims, and your own inference in separate
   sentences. A high engagement count shows reach, not correctness, and
   a mirror result does not prove a post is still live on X.

## Common mistakes

- Fetching `x.com` directly → empty JS shell / `fetch failed`. Use the mirror API.
- FxEmbed search is disabled upstream (503) — search runs on Nitter first.
  Both channels can be down at once (seen 2026-12-16); the script then
  reports "search unavailable" (exit 3), never zero results. Use
  `trending`, a named account's `timeline`, or a known post's `replies`
  instead of inventing coverage. Exit codes: 0 ok, 1 generic failure,
  2 bad input, 3 channel unavailable.
- On Windows, PowerShell `>` redirect re-encodes output to UTF-16; capture stdout
  directly, or pipe `| Out-File -Encoding utf8`.
- Reusing one HTTP connection behind a proxy can 401; open a fresh request per call.
- The v2 `status` object has no `views`/`media`/`article` — use the v1 `tweet` path
  (the script's `tweet` subcommand) when you need those.

## Rate limits

~1000 requests/minute per IP. Engagement counts are point-in-time snapshots.

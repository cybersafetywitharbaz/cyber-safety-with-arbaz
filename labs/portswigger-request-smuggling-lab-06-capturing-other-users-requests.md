# Lab: Capturing other users' requests

- **Lab Name:** Capturing other users' requests
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a6f00c50496274183252d3300fe0000.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official solution (PortSwigger lab page): post a comment on a blog post, then smuggle that `comment-post` request with its `Content-Length` raised so the victim's next request fills the rest of the body and is stored as a blog comment; read the post, copy the victim's `Cookie` header, use it to access their account.

What actually happened on the fresh instance (launched 20:52–21:01, solved ~21:26):

1. Posted a comment on post 5 (`POST /post/comment`, csrf + postId=5), then smuggled the same request with `Content-Length: 400` (outer `POST /`, `Content-Length: 256`, TE chunked, `0`, no follow-up). Victim triggered with search POSTs; post re-read after 8 s.
2. The victim's request appeared in the comments — but with `Content-Length: 400` the stored request was TRUNCATED before the victim's `Cookie` header (the victim's real-browser GET has ~700+ bytes of headers before `Cookie`). The only `Cookie: session=...` visible at first belonged to a different captured request (a Chrome/120.0 `POST /` search) and did NOT authenticate (`/my-account` showed the login form).
3. **Fix: raise the smuggled Content-Length.** Re-smuggled with `Content-Length: 600`, then `750`, then `850`, then `950`. At `Content-Length: 850` the victim's GET was captured far enough to include the full cookie header — note the victim's header is lowercase: `cookie: victim-fingerprint=...; secret=...; session=<victim-session>`.
4. Used the victim's session cookie on a fresh session: `GET /my-account` with `Cookie: session=<victim-session>` — no login form, and the banner flipped: **"Congratulations, you solved the lab!"** verified on `GET /` with the victim session and via `is_solved` on the main session.

Note: the first `ps-reqsmug2.py` run of Lab 6 failed with a code bug (`P._req` already sets `timeout=30` internally, so passing `timeout=10` raised `TypeError: got multiple values for keyword argument 'timeout'`) — fixed by removing all `timeout=10` arguments from `ps-reqsmug2.py` (24 occurrences + 1 multi-line call).

## Practical Explanation

Request smuggling can turn any stored-data feature into a request logger: by inflating the smuggled request's `Content-Length`, the next request on the back-end connection — the victim's, complete with their session cookie — is swallowed into the body and stored where the attacker can read it. The victim's request is only captured up to the number of bytes the inflated `Content-Length` asks for, so the length must be tuned: too small and the `Cookie` header is cut off; too large and the back-end waits forever for bytes that never arrive (timeout, nothing stored). The victim's real-browser request is long (sec-ch-ua, accept, accept-language, accept-encoding, sec-fetch-* headers all come before `Cookie`), so on this instance `Content-Length: 400` was far too small and `850` was needed. Also note the victim's header name is lowercase `cookie:` — a case-sensitive `Cookie:` search misses it.

## Lessons Learned

- The smuggled request must be sent with NO follow-up, so the victim's request (not mine) completes the inflated body.
- The victim browses intermittently: trigger them with normal POSTs and re-read the post after a wait.
- Tune the inflated `Content-Length` upward slowly (400 → 600 → 750 → 850) until the victim's `Cookie` header appears in full; the lab page itself hints at this ("slowly increase the value of the Content-Length header ... until the whole cookie is captured").
- Search the captured request case-insensitively for the cookie header (`cookie:` vs `Cookie:`) and check the victim's own request block, not just the first `Cookie:` match on the page — other captured requests may carry different (unauthenticated) sessions.
- The comment form's csrf token and the session cookie are both needed in the smuggled request.

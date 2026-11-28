# Lab: Mystery lab challenge (instance 1 — NOT SOLVED, diagnosis)

- **Lab name:** Mystery lab challenge
- **Vulnerability type:** Unknown (Mystery lab — objective hidden by design)
- **Difficulty:** Hidden by design (Mystery lab)
- **Topic:** Essential Skills — Identifying unknown vulnerabilities
- **Status:** NOT SOLVED — instance expired before the vulnerability was found
- **Instance:** https://0abb006003570ad782831faf005e0042.web-security-academy.net/ (launched 29 Nov 01:25–01:32, cloud Env 1; blog app, 10 posts, accounts + exploit server https://exploit-0a2a005e03240a9782951ecf01d70032.exploit-server.net)
- **Note:** the Mystery lab counts as ONE lab entry for the topic — the second Mystery instance (lab-04-mystery-challenge.md) WAS solved, so the topic entry is complete. This file records the first instance's diagnosis only.

## What was tested (all negative)

- **Comments:** name / comment / website fields are HTML-encoded on output (`<b>` → `&lt;b&gt;`, `"` in the author-link href → `&quot;`). No stored XSS via comment body, name, or website link.
- **Search (`GET /?search=`):** reflected HTML-encoded in the `<h1>` (`&lt;script&gt;...`); no `<script>` block on this instance (unlike instance 2). No reflected XSS. Boolean SQLi test negative (`zzz' AND '1'='1` and `zzz' AND '1'='2` both return 0 results; `'` returns all 10 posts only because post text contains apostrophes). UNION SELECT (1–5 columns) returns 0 results.
- **`postId`:** strictly validated — `400 "Invalid blog post ID"` for quotes, `AND 1=1`, traversal. No SQLi/path traversal.
- **Login:** `wiener`/`peter` works; SQLi in username (`administrator'--`, `' OR '1'='1`) fails. No forgot-password, no register/signup endpoints (404). Session cookie is an opaque random token (not forgeable).
- **Change email (`POST /my-account/change-email`):** CSRF token is session-bound and validated — no token → 400, wrong token → 400, cross-session token → 400, token in query string → 400, duplicated token → 400, `text/plain` body → 400, GET → 405. Email value itself is HTML-encoded on output (no stored XSS via email).
- **Comment CSRF:** posting without a token → 400.
- **SSRF via comment website field:** posted a comment with the website set to the exploit server (unique path) — no server-side fetch appeared in the exploit-server access log.
- **Clickjacking:** `X-Frame-Options: SAMEORIGIN` on the account page.
- **IDOR:** `GET /my-account?id=carlos` / `?id=administrator` shows a login page, not the other user's account. Change-email with an `id` parameter is also NOT an IDOR: posting `id=carlos` + a marker email changed **wiener's own** email to the marker (verified: wiener's email read back as the marker), and posting `id=administrator` + a second marker again changed wiener's email to the second marker — the `id` parameter is ignored; the endpoint always acts on the session user.
- **Image endpoint:** `/image/blog/posts/..%2f..%2f..%2fetc%2fpasswd` → 404. No traversal.
- **Other endpoints:** `/my-account/change-password`, `/my-account/delete`, `/admin`, `/admin/delete?username=carlos` → 404. `/robots.txt`, `/.git/HEAD` → 404.

## Diagnosis / retry plan

The instance has an exploit server and a Chrome victim, so the intended attack is almost certainly a victim-delivery exploit (CSRF/XSS/clickjacking class), but every standard vector above is closed on this instance. The vulnerability was not identified before the instance expired (~40 min after launch). On a fresh instance, re-run this checklist first (it is cheap), then look harder at: the login flow (any redirect/`next` parameter), the comment confirmation page, and any JavaScript on the post pages. Do NOT re-run the `</script>` search breakout — this instance has no `searchTerms` script block.

# XXE Lab 5 — Exploiting XXE via Image File Upload

- **Lab Name:** Exploiting XXE via image file upload
- **Vulnerability Type:** XXE injection (SVG upload, server-side rendering)
- **Difficulty:** Practitioner
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a8200c9047a927a80a83a91009a0062.web-security-academy.net/`

1. Fetched a blog post page (`/post?postId=5`) and took the comment
   form's CSRF token. The form posts to `/post/comment` with fields
   `csrf`, `postId`, `name`, `email`, `website`, `comment` and a file
   input `avatar`.
2. Posted a comment with a malicious SVG avatar:
   `<?xml version="1.0" standalone="yes"?><!DOCTYPE test
   [ <!ENTITY xxe SYSTEM "file:///etc/hostname"> ]><svg ...><text
   font-size="16" x="0" y="16">&xxe;</text></svg>`
   (multipart `avatar=@xxe.svg;type=image/svg+xml`).
   First attempt failed with HTTP 400 "Invalid CSRF token (session does
   not contain a CSRF token)" — the CSRF token is tied to a session
   cookie, so the post page must be fetched **with a cookie jar** and the
   upload must reuse the same jar.
3. The server's Batik library rendered the SVG and the hostname appeared
   as text in the avatar PNG: `/post/comment/avatars?filename=1.png`
   (128×128 PNG).
4. `tesseract` (installed during this run via apt) OCR'd the PNG:
   `Odb3135197cc` — the first character is `0`, not `O` (hostnames are
   hex). A second avatar (`2.png`) OCR'd identically, confirming it.
5. Submitted the fresh hostname via `POST /submitSolution`
   (form-urlencoded `answer=0db3135197cc`) → `200 {"correct":true}`.
6. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance): `0db3135197cc`
- The 27 Nov answer (`35fd92cd3482`) is a different per-instance value
  and does not transfer.

## Retry history / mistakes

- During a severe PortSwigger edge outage (up-windows of a few seconds
  every ~10 minutes), the retry loop re-ran the **whole** flow on every
  failure — including re-uploading the SVG — because the PNG fetch kept
  failing while uploads succeeded. That spammed 22 identical comments
  (avatars `1.png`–`22.png`) onto post 5 before the loop was killed.
  The fix was to stop uploading and fetch `1.png` directly with its own
  retry loop. Lesson: retry only the failed step, never the whole flow.
- `tesseract-ocr` was not installed at the start of this run; `apt-get
  update` + install finished mid-run and provided `/usr/bin/tesseract`.

## Practical Explanation

An image upload that accepts SVG is an XML parser in disguise. The
server renders the SVG with Batik, which resolves external entities —
so an XXE entity for `file:///etc/hostname` is rendered into the output
image as text. Fix: reject SVG uploads (or sanitize them), and disable
external entity resolution in every XML parser.

## Lessons Learned

- A CSRF token without its session cookie is worthless — keep one cookie
  jar for the whole flow.
- OCR is a legitimate exfil channel here: the secret only exists as
  pixels in the rendered image.
- When the network flaps, make the retry loop idempotent per step.

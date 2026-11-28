# Lab: Web cache poisoning via HTTP/2 request tunnelling

- **Lab Name:** Web cache poisoning via HTTP/2 request tunnelling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a35004e0498e862828a2937007800d9.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Web cache poisoning via HTTP/2 request tunnelling (official solution). Step 1: CRLF injection via the `:path` pseudo-header (`/?cachebuster=1 HTTP/1.1\r\nFoo: bar`) — a normal response confirms the injection. Step 2: tunnel a request for another endpoint via `:path` (HEAD, `:path` = `/?cachebuster=2 HTTP/1.1\r\nHost: <lab>\r\n\r\nGET /post?postId=1 HTTP/1.1\r\nFoo: bar`) — the tunnelled response is visible nested in the main response. Step 3: tunnel the XSS gadget `GET /resources?<script>alert(1)</script>` with padding after `</script>` so the tunnelled response exceeds the main response's Content-Length, and re-poison every ~5 s until the victim visits the home page and the alert fires.

## Practical Explanation

HTTP/2 pseudo-headers are downgraded verbatim: a CRLF in `:path` lets you tunnel a whole second request inside the first, and the cache stores the tunnelled response under the first request's URL — poisoning the cache for every visitor. The padding matters: the tunnelled response must be longer than the main response's Content-Length, or the front-end blocks waiting for the missing bytes.

## Lessons Learned

- Raw HTTP/2 frames are required (the `h2` library rejects CRLF in `:path`).
- Keep re-poisoning every ~5 s: the victim visits the home page ~every 10 s and the cache entry must be poisoned when they arrive.

# Lab: Obfuscating the TE header

- **Lab Name:** Obfuscating the TE header
- **Vulnerability Type:** Request Smuggling — TE.CL with obfuscated Transfer-Encoding header
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a5800a004f6924f8134d57c007d00a2.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Same objective as the basic TE.CL lab (Lab 15): make the back-end see a smuggled request with an unrecognized method (`GPOST`), detected by the 403 "Unrecognized method GPOST". The difference is that this front-end rejects a plain `Transfer-Encoding: chunked` header, so the TE header must be obfuscated so the front-end still honours it (or fails to strip it) while the back-end treats the request as chunked.

The obfuscation that works is **duplicate Transfer-Encoding headers** — one `chunked`, one `identity`:

```
POST / HTTP/1.1
Host: <lab-host>
Content-Type: application/x-www-form-urlencoded
Content-Length: 4
Transfer-Encoding: chunked
Transfer-Encoding: identity

5c
GPOST / HTTP/1.1
Content-Type: application/x-www-form-urlencoded
Content-Length: 15

x=1
0

```

The front-end honours the first header (or falls back to `Content-Length` and forwards the whole stream), while the back-end treats the request as chunked and parses the smuggled `GPOST` request after the 4-byte body. Send the request **twice**; the second response is `403 "Unrecognized method GPOST"`, and a fresh `GET /` shows the "Congratulations, you solved the lab!" banner (verified).

Tried and **failed** on this lab: `Transfer-Encoding: xchunked`, and `Transfer-Encoding : chunked` (space before the colon) — neither produced the desync. The duplicate-header form was the one that worked.

## Practical Explanation

Front-ends that try to normalise or reject `Transfer-Encoding` often only check the most common spellings. Sending the header twice — `chunked` plus `identity` — exploits the disagreement between the two parsers: the front-end sees (or tolerates) a form it does not treat as chunked, so it forwards the raw bytes, while the back-end picks up the `chunked` value and parses the body as chunks. The smuggled request then lands exactly as in the basic TE.CL lab. The chunk size is again `5c` (92 bytes) for the same smuggled `GPOST` request with `Content-Length: 15` and body `x=1`.

## Lessons Learned

- TE obfuscation is about parser disagreement, not about finding a "magic" header: try duplicate headers, header-name variations and whitespace tricks, and verify each one by whether the smuggled method is actually seen (the 403 signal), not by whether the request is merely accepted.
- `xchunked` and a space before the colon did not work here; the duplicate `chunked` + `identity` pair did. Different front-ends accept different obfuscations, so keep a short list and test each.
- As in Lab 15, send the attack twice and watch for the 403 "Unrecognized method GPOST" — the front-end closes the connection after one response, so the banner on a fresh `GET /` is the confirmation.
- Instances expire after ~15 min inactivity or ~1 h since creation, so keep requests flowing and work promptly.

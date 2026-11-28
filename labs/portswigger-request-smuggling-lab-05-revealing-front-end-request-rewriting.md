# Lab: Revealing front-end request rewriting

- **Lab Name:** Revealing front-end request rewriting
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a770030042f2696808a8a9b00840027.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

Two steps (official solution). Step 1 — reveal the rewriting: CL.TE smuggle a `POST /` search request with Content-Length: 200 and body `search=test`; the follow-up request's rewritten form is absorbed into the search value and reflected as `0 search results for 'test...'` — it revealed the front-end adds `X-hCsqCH-Ip: 87.81.231.45`. Step 2 — use it: smuggle `GET /admin/delete?username=carlos` with `Host: localhost` AND `X-hCsqCH-Ip: 127.0.0.1`, so the back-end treats the request as coming from 127.0.0.1 and serves the admin panel, deleting carlos.

## Practical Explanation

Front-end proxies often add headers (the client's IP, TLS details, a user id) before forwarding to the back-end. If the back-end trusts one of those headers for access control (here: only 127.0.0.1 may use /admin), revealing the header name lets you spoof it — the smuggled request carries the header with the trusted value.

## Lessons Learned

- To reveal rewriting, smuggle a request whose reflected parameter is LAST in the body (search=test) with an inflated Content-Length, so the next request's rewritten form is swallowed into the reflected value.
- The follow-up must supply enough bytes to complete the inflated body (CL:200 needs 189 bytes of follow-up).

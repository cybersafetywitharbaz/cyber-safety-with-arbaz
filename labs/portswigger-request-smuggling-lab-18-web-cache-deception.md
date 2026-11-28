# Lab: Web cache deception

- **Lab Name:** Web cache deception
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED 28 Nov 2026 (2 rounds x 45 s wait, no API key in cached pages)
- **Instance:** https://0aa700d9045eb51181fcd97300e500c8.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official CL.TE payload tried 2 rounds (smuggle `GET /my-account` with `X-Ignore: X`, no follow-up, 45 s wait, then checked tracking.js, blog.svg and `/` for the API key). No API key appeared in any cached page.

## Practical Explanation

The smuggle needs the victim's request to complete it with their Cookie; if the victim's request landed on a different back-end connection, or the account page was cached under a different URL, the key never appears. The earlier round's failure had the same signature (desync visible — tracking.js sometimes returned the 3884-byte home page — but no key).

## Lessons Learned

- Retry on a fresh instance; try more rounds and check more static URLs (/resources/css/*, /post pages) for the cached account page.
- Confirm the smuggle is live first: the desync is visible when a static resource returns the wrong content length.

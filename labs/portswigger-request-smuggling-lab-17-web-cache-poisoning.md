# Lab: Web cache poisoning

- **Lab Name:** Web cache poisoning
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED 28 Nov 2026 (30 poison rounds, cache never held the 302)
- **Instance:** https://0a8500d1049a0904818c0c4000170046.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official CL.TE payload tried 30 rounds (smuggle `GET /post/next?postId=3` with `Host: <exploit-server>`, follow-up `GET /resources/js/tracking.js` on the same connection; exploit file stored at /post on the exploit server). A plain tracking.js GET never returned the 302 — the cache never stored the redirect.

## Practical Explanation

The smuggle itself worked in round 1 (the 302 was seen on the attack connection), but the front-end did not cache it under tracking.js — the back-end connection-pool race means the smuggled response is usually delivered to the wrong request, and the cache only stores a response when it is (mis)attributed to a tracking.js request.

## Lessons Learned

- Retry on a fresh instance with more poison rounds; vary the timing between the attack and the tracking.js check.
- Confirm the exploit file is served correctly (GET <exploit>/post?postId=4).

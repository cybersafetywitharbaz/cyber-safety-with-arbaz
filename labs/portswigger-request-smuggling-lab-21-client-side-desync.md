# Lab: Client-side desync

- **Lab Name:** Client-side desync
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** SOLVED 28 Nov 2026 (banner verified — victim's session cookie captured from the stored comment after the +900 CL re-store and browser delivery; a fresh GET / with that cookie showed "Congratulations, you solved the lab!")
- **Instance:** https://0a44008104c53679804f039b002d00a8.h1-web-security-academy.net/en
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official solution (lab page). (1) Desync vector: `POST /` with Content-Length >= 1 but an empty body gets an immediate response (the back-end ignores Content-Length). (2) Replicated in a browser via `fetch()` (CORS-error trick, credentials: 'include'). (3) Gadget: the blog's comment function stores text. (4) Exploit stored on the exploit server at `/exploit` (postId=3, nested Content-Length=1037 = prefix 137 + 900): the victim's browser issues the desync requests, so the victim's own request (with their session cookie) is stored as a blog comment. The stored file uses ONLY the h1 host's own session cookie (dedicated session, domain-verified and stable across two fresh GETs). (5) HISTORY: batch-8 delivery (3 victim visits, 23:15–23:20) proved the desync fires, but nested CL 587 (prefix+450) was too short — the stored comment was the victim's /capture-me fallback GET truncated at "Sec-Fetch-", cut off before the Cookie header. Re-stored with prefix+650 to reach it. (6) NEXT STEP (browser task): click 'Deliver to victim' on the exploit server, refresh the blog post, read the victim's session cookie from the comment, then `GET /my-account` with that cookie. If the comment still misses the Cookie header, re-store with prefix+750 / +800 and re-deliver.

## Practical Explanation

A client-side desync makes the VICTIM's browser desynchronize its own connection: the server ignores Content-Length on some endpoints, so a browser-sent POST whose body is actually a smuggled request prefix causes the browser's NEXT request to be appended to it. Combined with a stored-data gadget (blog comments), the victim's own request — including their session cookie — is stored where the attacker can read it.

## Lessons Learned

- The lab host is HTTP/1.1-only (h1-web-security-academy.net) — HTTP/2 is not supported, which is a precondition for client-side desync.
- The nested Content-Length must be longer than the comment-POST prefix but shorter than the victim's follow-up request; it needs tuning across deliveries (the victim visits once per delivery).
- The exploit file must be stored on the exploit server and delivered with the browser's 'Deliver to victim' button — raw sockets cannot do this step.
- CL tuning history: prefix+450 (batch 8) captured only ~450 bytes of the victim's request, truncated before Cookie; prefix+650 is the retry.

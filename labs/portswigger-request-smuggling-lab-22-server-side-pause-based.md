# Lab: Server-side pause-based request smuggling

- **Lab Name:** Server-side pause-based request smuggling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a3000b30361d8c981b784f900f5009d.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

Pause-based request smuggling (official solution, Apache 2.4.52): send `POST /resources` headers with `Content-Length` set to the smuggled request's length, then PAUSE 61 seconds before sending the smuggled bytes. The back-end times out waiting for the POST body and treats the incoming bytes as a new request. First attempt smuggled `GET /admin/` with `Host: <lab>` (the admin panel's 'only accessible to local users' message confirmed the vulnerability); second attempt with `Host: localhost` returned the admin panel and its delete form (action /admin/delete, csrf token); third attempt replicated the form submission (`POST /admin/delete/` — trailing slash — csrf first, then username=carlos) via the same pause technique and deleted carlos. The outer request carries the anonymous session cookie from a plain GET / (the blog app rejects wiener:peter, carlos:montoya and administrator:admin with 'Invalid username or password', and the official solution needs no login — just the session cookie). Earlier failures: the delete used /admin/delete without the trailing slash, so the back-end 302-redirected it and the delete never executed.

## Practical Explanation

Some servers (here Apache 2.4.52) wait a fixed time for a request body, then give up and process the next bytes as a new request. Pausing longer than that timeout between a request's headers and its body lets you smuggle a request without any CL/TE disagreement at all — the desync is purely timing-based.

## Lessons Learned

- The pause must exceed the back-end's body timeout (61 s here).
- Read the admin panel's delete form first: the submission needs its csrf token.
- Each attempt costs 61+ s; budget the instance's 1 h lifetime accordingly.

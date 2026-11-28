# Lab: Scanning non-standard data structures

- **Lab name:** Scanning non-standard data structures
- **Vulnerability type:** Cross-site scripting (stored) via session cookie
- **Difficulty:** Practitioner
- **Topic:** Essential Skills — Using Burp Scanner during manual testing
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0a63002d04bbb7d180f217f900c10003.web-security-academy.net/ (launched 29 Nov 01:25–01:32, cloud Env 1)

## Solution

1. Log in as `wiener` / `peter`. The session cookie is a non-standard data structure: `session=wiener:<token>` — the cleartext username followed by a token, separated by a colon. The application treats the cookie value as two distinct inputs.
2. The username from the cookie is reflected unescaped on the account page: `GET /my-account?id=wiener` shows `<p>Your username is: wiener</p>`.
3. Replace the username part of the session cookie with an XSS payload (keeping the same token) and request the account page:
   ```
   Cookie: session=<svg onload=fetch('/admin/delete?username=carlos')>:<token>
   ```
   The payload executes in the browser of anyone who views that account page — including the lab's victim/admin user.
4. The victim's browser executed the payload: the `fetch()` ran with the admin's session and called the admin delete (a GET link, `/admin/delete?username=carlos`, no CSRF form on this app). Within ~30 seconds the banner flipped — fresh `GET /` showed **"Congratulations, you solved the lab!"** (verified again with a fresh anonymous session before the instance expired).
5. Notes: requesting `/my-account?id=wiener` with the poisoned cookie returned `500` (the server chokes on the payload when rendering its own page), but the stored value still executed in the victim's browser. The official solution uses Burp Collaborator to exfiltrate the admin's cookie first; the direct `fetch('/admin/delete?username=carlos')` shortcut achieves the same goal without any collaborator, because the payload runs with the admin's session.

## Practical explanation

Burp Scanner cannot parse the cookie's custom `username:token` format automatically, so it never tests the username part — that is the "non-standard data structure" lesson: you must manually select the cleartext portion as the insertion point. Once you do, it is a plain stored XSS: the cookie value is trusted and reflected into HTML without encoding, so a script planted in it runs in the victim's browser with the victim's privileges. The fix is to HTML-encode the username on output (and to use a structured, signed session token instead of a hand-rolled `user:token` string).

## Lessons learned

- When a value has internal structure (`user:token`, `a-b-c`), test each part separately — scanners only test what they can parse.
- A stored XSS does not need a collaborator when the goal is an action: make the payload perform the admin action directly (`fetch('/admin/delete?username=carlos')`) instead of exfiltrating the cookie first.
- The payload need not render cleanly for the attacker (the 500 on our own request) — what matters is that it executes in the victim's browser.

# Lab: Exploiting time-sensitive vulnerabilities — SOLVED 29 Nov 2026 (banner verified)

- **Lab Name:** Exploiting time-sensitive vulnerabilities
- **Vulnerability Type:** Race Conditions topic — broken cryptography (timestamp-based password-reset token, NOT a race condition)
- **Difficulty:** Practitioner
- **Instance:** https://0ae300f6037139ad809a4964008b00d1.web-security-academy.net/ (launched 29 Nov 00:30 PKT, cloud Env 1)
- **Exploit server:** https://exploit-0ab3005b036f39d580bd485d019100c3.exploit-server.net (email client at `/email`)

## Solution

1. The lab contains a password-reset mechanism. The reset link is `/forgot-password?user=<username>&token=<token>`. The token is a fixed-length hash, different on every request — so its input includes some changing internal state (timestamp). The `user` parameter is separate from the token, suggesting the username is **not** hashed into the token: a token generated for one user may be valid for another.
2. Two reset requests from the **same session** are processed sequentially (PHP per-session locking — the session cookie shows a PHP back-end), so they always get different timestamps and different tokens. The fix is to use **two different sessions**: `GET /forgot-password` twice (no session cookie), keeping each session's cookie + CSRF token.
3. Send the pair as a **single-packet attack** (`~/workspace/scripts/ps_singlepacket.py`, one HTTP/2 connection, final bytes released together; each stream carries its own session's cookie + CSRF):
   - Session A: `POST /forgot-password`, `username=wiener`
   - Session B: `POST /forgot-password`, `username=carlos`
   When both are processed at the same instant (same timestamp), both users are assigned the **identical** token.
4. Read wiener's reset email from the email client (wiener's address is `wiener@exploit-0ab3005b036f39d580bd485d019100c3.exploit-server.net`; the inbox is a plain table, newest first — the reset link is inline text, NOT a `data-dirty` attribute). Take the newest token.
5. Visit the reset link with the username swapped: `/forgot-password?user=carlos&token=<wiener's token>`. If the tokens collided, the password-set form appears (otherwise 400 "Invalid token"). The form has hidden fields `csrf`, `token`, `user=carlos` plus `new-password-1` / `new-password-2` (note: the password inputs use **single quotes** around `name=` — parsers expecting double quotes miss them).
6. Submit the form (POST to the same URL, all fields incl. `user=carlos`, new password `NewPass123!`) → 302. Log in as `carlos` with the new password → admin panel → delete carlos via the GET link `/admin/delete?username=carlos` — banner "Congratulations, you solved the lab!" verified on a fresh `GET /`.

## Practical Explanation

This lab sits in the Race Conditions topic but is really broken cryptography exposed by careful timing. A password-reset token should be an unpredictable random value. Here it is a hash of (something that includes) the current timestamp, and the username is not part of the hash input. Two requests processed in the same second therefore produce the same token, and because the username travels separately from the token, the attacker's own token can be replayed against the victim's username. The PHP session lock is the obstacle that forces the two requests onto two different sessions — otherwise they serialize and never share a timestamp.

## Lessons Learned

- Always check whether the back-end serialises per-session requests (PHP session locking) — if it does, a race needs separate sessions, not just parallel requests.
- The two exploit-server inboxes in this topic render differently: Lab 4's uses `data-dirty` attributes (closing `'></div>`), Lab 5's renders the body as plain table text — verify the format per lab before parsing.
- Form-field parsers must handle both single- and double-quoted attributes (`name='new-password-1'`).
- The reset form POSTs to the same URL (no `action` attribute) and needs ALL hidden fields (`csrf`, `token`, `user`) plus both password fields — posting to `/forgot-password` without the query string returns 404, and omitting fields returns 400.
- Developer fix: generate reset tokens with a cryptographically secure random source, and bind the token to the username (hash the username into it, or store the token against the user server-side).

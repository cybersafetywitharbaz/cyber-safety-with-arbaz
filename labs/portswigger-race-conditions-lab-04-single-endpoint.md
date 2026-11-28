# Lab: Single-endpoint race conditions — SOLVED 29 Nov 2026 (banner verified)

- **Lab Name:** Single-endpoint race conditions
- **Vulnerability Type:** Race Conditions — single-endpoint (email-change collision)
- **Difficulty:** Practitioner
- **Instance:** https://0a000037036544bd8063587500e700e5.web-security-academy.net/ (launched 29 Nov 00:30 PKT, cloud Env 1)
- **Exploit server:** https://exploit-0a2a0017031f444380e3577c01db00a1.exploit-server.net (email client at `/email`)

## Solution

1. Log in as `wiener:peter`. The account email is `wiener@exploit-0a2a0017031f444380e3577c01db00a1.exploit-server.net`; the email client shows every mail to that domain.
2. Goal: claim the address `carlos@ginandjuice.shop`. Someone with that address has a pending invite to be an administrator, but has not created an account — whoever verifies that address inherits admin privileges.
3. The endpoint is `POST /my-account/change-email` (`csrf` from `GET /my-account` + `email`). The site stores only ONE pending email address at a time. The race window is between the moment the site kicks off the confirmation-email task and the moment it reads the pending address from the database to render the email: a parallel request can change the stored pending address in between, so the confirmation email is sent to the wrong address — with the wrong address in its body.
4. Send the two requests as a **single-packet attack** (`~/workspace/scripts/ps_singlepacket.py`, one HTTP/2 connection, final bytes released together):
   - `email=anything@exploit-0a2a0017031f444380e3577c01db00a1.exploit-server.net`
   - `email=carlos@ginandjuice.shop`
   Then check the email client for a confirmation email whose **body** says "To confirm your email change to carlos@ginandjuice.shop" and click its confirmation link immediately.
5. Pitfalls found while solving (all fixed in the solver):
   - The email client is a **table**, not per-email links: each row's body lives in a `data-dirty='...'` attribute, and the attribute closes with `'></div>` (not `'</div>`) — the first parser missed every email.
   - Confirmation links from earlier attempts are **stale** (each new change-email request invalidates the previous token — clicking an old link returns 400 "This link is invalid"). Only the newest 2 emails from the just-fired gate may be clicked, and only immediately.
   - A 20-stream gate is *worse* than a 2-stream gate: later requests in the same gate overwrite the token, so the colliding email's token is stale by the time it is clicked. The winning run used the plain 2-request gate, repeated until the collision landed (the account email became `carlos@ginandjuice.shop` and the admin link appeared on My Account).
6. With admin access, delete the user `carlos` via the **GET link** `/admin/delete?username=carlos` (the admin panel has no form/CSRF — the Delete actions are plain links) — banner "Congratulations, you solved the lab!" verified on a fresh `GET /`.

## Practical Explanation

A single-endpoint race happens when one endpoint, hit concurrently with different parameters, produces unintended behaviour because its steps are not atomic. Here the "change email" flow is: store the new pending address → start an async task that reads the pending address and emails a confirmation link. If a second request changes the pending address after the first request's task has started but before it reads the address, the first request's email is rendered with the second request's address — and it is delivered to the first request's address. So an attacker receives a confirmation link for the victim's address, clicks it, and owns that address.

## Lessons Learned

- The exploit server's email client renders bodies inside `data-dirty` attributes — always inspect the raw HTML of the inbox page before writing a parser.
- Tokens are single-use and overwritten by every new request: click the *newest* colliding link immediately; never reuse an old one.
- The admin delete in this lab is a GET link, not a POST with CSRF — always read the `/admin` page instead of assuming the usual form.
- Developer fix: generate the confirmation email (address + token) atomically with the pending-address update, in one transaction, so a concurrent request cannot change the address mid-flight.

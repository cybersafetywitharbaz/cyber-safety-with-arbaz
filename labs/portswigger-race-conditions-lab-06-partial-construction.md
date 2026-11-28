# Lab: Partial construction race conditions — SOLVED (banner verified)

- **Lab Name:** Partial construction race conditions
- **Vulnerability Type:** Race Conditions — partial construction (email-verification bypass)
- **Difficulty:** Expert
- **Instance:** https://0af50016047ac60c8064e42d0093004b.web-security-academy.net/ (launched fresh 29 Nov 01:07 PKT, cloud Env 1)
- **Exploit server:** https://exploit-0afa00c604efc619800be3f6015c00c3.exploit-server.net/ (email client at /email — not needed for the solve)

## Status

**SOLVED 29 Nov 01:26 PKT — "Congratulations, you solved the lab!" banner verified on a fresh `GET /`, and `carlos` confirmed gone from `/admin`.** Race Conditions now 5/6, total 206/274.

## Solution

1. **Recon.** Registration is `POST /register` with `csrf`, `username`, `email`, `password` (form built by `/resources/static/users.js`). Only `@ginandjuice.shop` email addresses are accepted. The confirmation is `POST /confirm?token=<token>` (also from `users.js`, `confirmEmail()` — no body, no CSRF).
2. **Probe the confirm endpoint.** Arbitrary token → `400 "Incorrect token: <token>"`. No token → `Missing parameter: token`. Empty token (`token=`) → `Forbidden` (patched). Empty array (`token[]=`) → `400 "Incorrect token: Array"` — the array form is NOT caught by the empty-token patch, so it can match an uninitialised token.
3. **The race window.** Registration creates the user row in steps: (1) insert row, (2) generate + store the confirmation token, (3) email the token. Between (1) and (2) the row exists with a **null/uninitialised token** — a `token[]=` confirmation landing in that gap confirms the account without ever seeing the real token.
4. **Simultaneous spray does NOT work.** One registration + 50× `POST /confirm?token[]=` released in a single packet (all final bytes in one TCP write, `~/workspace/scripts/ps_singlepacket.py`) — 5 attempts, all 250 confirms returned `400 "Incorrect token: Array"`. Every confirm landed either before the row existed or after the token was stored.
5. **Staggered release works.** Release the registration's final byte FIRST, then release the confirm final bytes in groups at increasing delays. The winning delay pattern (attempt 3) was `[0.010, 0.030, 0.060, 0.120, 0.250, 0.500]` seconds between groups of ~7 confirms: confirm #31 returned **200** (full HTML page), and the account logged in successfully. Script: `~/workspace/scripts/ps-race-lab6.py`.
   - Note: confirms need a **1-byte body** (`x`, `Content-Length: 1`) so their final byte can be withheld for the gate — the endpoint reads the token from the query string and ignores the body. Confirms were sent with **no session cookie** (fresh session each) to avoid PHP session locking serialising them behind the registration.
6. **Admin delete.** The race-created account (`stag6x3` / `Stag6pass!`) **has admin access**: `GET /admin` lists `carlos - Delete` and `stag6x3 - Delete` as plain GET links (no CSRF form — the shared `admin_delete` helper fails here with "no csrf on /admin", exactly as in Lab 4). `GET /admin/delete?username=carlos` → 200, banner flipped, `carlos` gone from `/admin`.

## Practical explanation

Creating a database record in several steps leaves a half-built object visible to other requests for a sliver of time. Here the user row exists before its confirmation token is written, so a confirmation request whose token value matches "nothing yet" (an empty array, which the empty-token patch forgot to block) can confirm an account whose email you do not own. The window is microseconds wide, so a single simultaneous burst misses it: the confirms must be *spread* across the registration's processing time, which is why the staggered release (registration first, confirm groups at 10 ms → 500 ms) landed while the all-at-once spray never did.

## Lessons learned

- A simultaneous single-packet burst is not always the right shape — when the victim operation is *slower* than your requests, stagger the release so some requests land mid-processing instead of all landing before it starts.
- Watch the response codes per request, not just the aggregate: one 200 among fifty 400s was the whole solve.
- Do not assume the admin delete is a POST with CSRF — read the `/admin` page; in this lab (and Lab 4) it is a plain GET link.
- Developer fix: create the user row and its token in a single atomic transaction (or generate the token before inserting the row), and validate the token's type strictly (reject non-string values) instead of relying on an empty-string check.

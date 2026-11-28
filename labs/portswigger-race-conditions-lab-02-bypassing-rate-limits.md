# Lab: Bypassing rate limits via race conditions — SOLVED 29 Nov 01:26 PKT (banner verified)

- **Lab Name:** Bypassing rate limits via race conditions
- **Vulnerability Type:** Race Conditions — rate-limit bypass (login brute-force)
- **Difficulty:** Practitioner
- **Instance:** https://0af200aa04987054802f71d8001a00ae.web-security-academy.net/ (launched 29 Nov 00:30 PKT, RESTARTED 29 Nov 01:07 PKT, RESTARTED again 29 Nov 01:22 PKT — same URL, timer reset to ~15 min)

## Status

**SOLVED 29 Nov 01:26 PKT — banner verified.** The correct password is **`1234`** (candidate #18). Burst 2 of the 3×10 run hit a 302 on `1234`; carlos logged in (302), `GET /admin/delete?username=carlos` returned 302, and a fresh `GET /` showed "Congratulations, you solved the lab!".

## Solution

1. Attacked the fresh (restarted 01:22) instance FIRST with `~/workspace/scripts/ps-race-lab2-10.py` — three 10-password single-packet bursts (one HTTP/2 connection, final byte of each body withheld, all released in one TCP write), fresh session + CSRF per burst, 65 s lockout waits between bursts. NO exploratory bursts beforehand.
2. Burst 1 (passwords 0–9): 6 INVALID, 4 LOCKED (`football`, `monkey`, `letmein`, `shadow` — the lockout kicked in mid-burst after the first failures, then cleared again for the later streams).
3. Burst 2 (passwords 10–19): `1234` returned **302** — the hit. (`mustang`, `123456`, `password`, `12345678`, `qwerty`, `123456789`, `12345`, `111111`, `1234567` all INVALID.)
4. Logged in as `carlos` with `1234`, opened the admin panel, `GET /admin/delete?username=carlos` → 302. Banner verified on a fresh `GET /`.

## What happened on the earlier instances (29 Nov 01:07–01:23 PKT)

- **Script attempts 1–3** (`~/workspace/scripts/ps-race-sp.py` `lab2()`, 30-password single-packet bursts with 65 s lockout waits): no 302 in any burst.
- **Debug 30-burst:** all 30 responses status 200, no 302 — but bodies for streams 14, 15, 18–29 came back EMPTY (likely server-side stream resets), so the correct password's response may have been lost if it sits at index ≥ 14.
- **Second-half burst (passwords 15–29):** all 200, no 302.
- **3×10 bursts** (`~/workspace/scripts/ps-race-lab2-10.py`): burst 1 (passwords 0–9) ALL `LOCKED` — it ran immediately after the previous burst, before the lock cleared. Burst 2 (passwords 10–19) evaluated **9 genuinely INVALID** (mustang, 123456, password, 12345678, qwerty, 123456789, 12345, 1234, 111111) — proving a 10-request burst IS evaluated cleanly inside the race window — then item 10 (`1234567`) returned an unexplained 3600-byte page. Burst 3 (passwords 20–29) ALL returned that same 3600-byte page — the failure state had triggered by then.
- **Untested passwords:** 0–9 (10, never evaluated — burst 1 was locked), `1234567` (1), 20–29 (10). The correct password is almost certainly among these 21.

## Intended solution (official, PortSwigger lab page)

1. The login rate limit blocks an account after 3 failed attempts for ~1 minute, enforced per-username. The counter is incremented after the login is processed, so there is a race window.
2. Candidate passwords (from the lab description, 30):
   `123123, abc123, football, monkey, letmein, shadow, master, 666666, qwertyuiop, 123321, mustang, 123456, password, 12345678, qwerty, 123456789, 12345, 1234, 111111, 1234567, dragon, 1234567890, michael, x654321, superman, 1qaz2wsx, baseball, 7777777, 121212, 000000`
3. Send all 30 `POST /login` attempts (username `carlos`, each candidate password, session CSRF from `GET /login`) as a **single-packet attack**: one HTTP/2 connection, final byte of each body withheld, all released in one TCP write (`~/workspace/scripts/ps_singlepacket.py`). A 302 response identifies the correct password.
4. Log in as `carlos` with that password, open the admin panel and delete the user `carlos` (GET `/admin/delete?username=carlos` — the admin delete in this topic is a GET link, not a POST with CSRF).

## What happened on this instance (29 Nov 01:07–01:23 PKT)

- **Script attempts 1–3** (`~/workspace/scripts/ps-race-sp.py` `lab2()`, 30-password single-packet bursts with 65 s lockout waits): no 302 in any burst.
- **Debug 30-burst:** all 30 responses status 200, no 302 — but bodies for streams 14, 15, 18–29 came back EMPTY (likely server-side stream resets), so the correct password's response may have been lost if it sits at index ≥ 14.
- **Second-half burst (passwords 15–29):** all 200, no 302.
- **3×10 bursts** (`~/workspace/scripts/ps-race-lab2-10.py`): burst 1 (passwords 0–9) ALL `LOCKED` — it ran immediately after the previous burst, before the lock cleared. Burst 2 (passwords 10–19) evaluated **9 genuinely INVALID** (mustang, 123456, password, 12345678, qwerty, 123456789, 12345, 1234, 111111) — proving a 10-request burst IS evaluated cleanly inside the race window — then item 10 (`1234567`) returned an unexplained 3600-byte page. Burst 3 (passwords 20–29) ALL returned that same 3600-byte page — the failure state had triggered by then.
- **Untested passwords:** 0–9 (10, never evaluated — burst 1 was locked), `1234567` (1), 20–29 (10). The correct password is almost certainly among these 21.

## Verified facts (useful for the retry)

- The CSRF token does **not** rotate after a failed login (verified: same token works for repeated sequential failed logins, and the token on the returned page is unchanged).
- The "rate limit" text seen in burst responses is partly a false positive — the lab title in the page header contains the words "rate limits". The REAL lockout marker is the phrase **"too many"** (e.g. "too many login attempts") in the response body.
- A 10-request single-packet burst is evaluated cleanly (9 INVALID in burst 2). The 30-request burst loses responses for later streams (empty bodies).
- The lockout is per-username (`carlos`); a fresh session does not clear it — only time does (~65 s between bursts worked in the script's attempts 2–3, but cumulative failures eventually push the lockout past the timer and the lab fails).

## Retry — SOLVED on the fresh instance (29 Nov 01:22–01:26 PKT)

Instance restarted 01:22 (same URL, timer reset to ~15 min). Attacked FIRST with `ps-race-lab2-10.py`, no exploratory bursts: burst 1 (passwords 0–9) 6 INVALID + 4 LOCKED; burst 2 (passwords 10–19) hit **302 on `1234`**; logged in as carlos, `GET /admin/delete?username=carlos` → 302, banner verified. **Lab 2 SOLVED, password `1234`.**

## Developer fix

Increment the failed-attempt counter atomically *before* processing the login (or lock the counter row), so parallel attempts cannot slip through the race window.

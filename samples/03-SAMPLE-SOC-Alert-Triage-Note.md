# SAMPLE — SOC Alert Triage Note
## API Abuse / Password-Guessing Alert Triage

> Buyer-facing sample adapted from authorised internship lab work: Ezitech SOC Analyst track Task 3, accepted 100/100. Data was **sample/test API logs** (500 entries, 2 Dec 2026, 09:00–11:30); all addresses are sample/test addresses and no real member data was involved. This is not a real client incident.

| Field | Detail |
|---|---|
| Analyst | Arbaz Ahmed Naveed — Cybersecurity Professional |
| Certifications | Fortinet NSE 1 & NSE 2 Certified |
| Alert type | Repeated failed login (401) + booking/API flooding (429) |
| Verdict | **True positive — automated attack pattern, blocked by rate limiting; no successful break-in in log** |

## 1. What happened (simple English)
Three source addresses attacked the login page (password guessing) and booking page (request flooding). Every attacker attempt failed — **50 attempts blocked, 0 successful break-ins**. Normal failed requests (404/500) from regular users were ordinary noise, not attacks.

| Source (sample) | Window | Behaviour | Attempts |
|---|---|---|---|
| 185.220.101.37 | 10:01:02–10:01:48 | Flooded `/api/bookings`, 429 every time | 18 |
| 45.148.10.91 | 09:22, then 11:10 | Password guessing on `/api/login` (401), then flooding (429) | 23 |
| 91.240.118.200 | 10:37:01–10:37:35 | Password guessing on `/api/login` (401) | 9 |

## 2. Triage steps used
1. **Scope the alert:** which endpoint, status codes, source addresses, time window.
2. **Separate attack from noise:** normal users make a few requests over minutes; attackers made 9–18 failed requests inside one minute from one address.
3. **Check success:** any 200 response from attacker addresses? None — no evidence of account access.
4. **Check spread:** other accounts/IPs with same pattern? Contained to 3 sources.
5. **Decide:** true positive, already blocked by 429/401; escalate only if success, spread, or persistence appears.

## 3. Detection rule validated
**Rule:** if one address makes **5+ failed login/booking requests within 60 seconds**, raise an alert (Sigma-style rule from Task 2). Tested on the full sample log: **caught 3/3 attackers (100%), wrongly flagged 0/16 normal users (0% false positives).**

## 4. Recommended actions
- Keep rate limiting + account lockout/MFA on login; alert on the rule above.
- Block/watchlist repeat sources at WAF/firewall; review whether any targeted account needs password reset (only if success indicators appear).
- Add dashboard: failed logins by source, 429 rate, success-after-failures (highest priority signal).
- Retest rule after threshold changes; tune to keep false positives near zero.

## 5. What a buyer receives
One-page triage note like this: verdict first, timeline, evidence table, true/false-positive reasoning, containment already in place, next actions with owner and priority. No raw-log dump without explanation.

## 6. Proof base
SOCSimulator 1,310 XP, rank #25, 27 operations, 9 badges, 91.5% accuracy; TryHackMe Level 54, 128 rooms, Advent of Cyber 24/24; LetsDefend SOC Fundamentals 100%; Ezitech SOC trial Tasks 1–3 accepted 100/100 each (sample-log detection, Sigma rule, triage/false-positive analysis).

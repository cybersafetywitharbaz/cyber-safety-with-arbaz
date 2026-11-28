# Access Control Lab 5 — User ID Controlled by Request Parameter

- **Lab Name:** User ID controlled by request parameter
- **Vulnerability Type:** Broken access control (IDOR)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a4900fa0338045d8129255200f2006d.web-security-academy.net/`

1. Logged in as `wiener:peter` (CSRF token from the login page).
2. `GET /my-account?id=carlos` — the `id` parameter is trusted, so the
   page returns carlos's account instead of wiener's, showing
   "Your API Key is: `<key>`".
3. Submitted the fresh API key via `POST /submitSolution`
   (form-urlencoded `answer=<key>`) → `200 {"correct":true}`.
4. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance, carlos's API key): `OKEF2HZckPJtRyKgyuZr4dqqyyithavt`
- The 27 Nov answer (`ethgh8WRCudKv8f8WNMGHRTvq5HRx6ut`) is a different
  per-instance value and does not transfer.

## Practical Explanation

The account page takes the user ID from a request parameter and never
checks that it belongs to the logged-in user. Changing `id` to `carlos`
hands over another user's account data, including their API key. Fix:
derive the user from the session, never from a client-supplied parameter,
and enforce an authorization check on every data access.

## Lessons Learned

- Any `id=` parameter on an account page is an IDOR candidate: try
  another user's value first.
- API keys and passwords are per-instance in these labs — re-derive on
  every fresh instance; never re-submit a stored value.

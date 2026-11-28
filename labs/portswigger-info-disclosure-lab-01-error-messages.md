# Information Disclosure Lab 1 — Information Disclosure in Error Messages

- **Lab Name:** Information disclosure in error messages
- **Vulnerability Type:** Information disclosure (verbose error messages)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a1200c6043ff3cf810503dd003400b4.web-security-academy.net/`

1. `GET /product?productId=1'` (single quote) triggers a verbose server
   error page (HTTP 500) that names the framework and version:
   `Apache Struts 2 2.3.31`.
2. Submitted the version string via `POST /submitSolution`
   (form-urlencoded `answer=2.3.31`) → `200 {"correct":true}`.
3. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance): `2.3.31`
- The 27 Nov answer was the same value (`2.3.31`) — unlike the other
  stored answers, a framework version string is **not** per-instance.

## Practical Explanation

The application returns a full stack trace / framework error to the user
instead of a generic error page. The error leaks the exact framework
version, which an attacker uses to pick a known vulnerability for that
version. Fix: return generic error pages and log the details server-side.

## Lessons Learned

- A single quote in a parameter is often enough to make a verbose error
  page talk.
- Not every leaked value is per-instance: framework versions stay the
  same across fresh instances, while secrets (keys, passwords, hostnames)
  are regenerated per launch.

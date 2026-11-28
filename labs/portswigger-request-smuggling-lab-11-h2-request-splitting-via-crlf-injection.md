# Lab: HTTP/2 request splitting via CRLF injection

- **Lab Name:** HTTP/2 request splitting via CRLF injection
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0ae5006004f9f55780d4d5b400a50088.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

HTTP/2 request splitting via CRLF injection (official solution), 30 poison rounds on a fresh instance: the desync was confirmed working, the admin's 302 session cookie was captured from the poisoned response queue, then `GET /admin` with that cookie and `/admin/delete?username=carlos`.

## Practical Explanation

Response queue poisoning: the smuggled request shifts the back-end response queue by one, so the admin's login response is delivered to the attacker's fetch — a pure race that needs the admin's login to land on the poisoned back-end connection.

## Lessons Learned

- Raw HTTP/2 frames are required.
- More rounds + varied wait timing beat the pool race.

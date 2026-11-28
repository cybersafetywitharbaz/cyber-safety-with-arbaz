# Lab: Response queue poisoning via H2.TE request smuggling

- **Lab Name:** Response queue poisoning via H2.TE request smuggling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED 28 Nov 2026 (30 poison rounds, no admin 302 captured)
- **Instance:** https://0a7f000a0477cf4680e37128008200ed.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official payload tried 30 rounds (see progress file for the exact payload). No 302 with an admin session cookie was ever captured.

## Practical Explanation

Same queue-poisoning race: the admin's login must land on the poisoned back-end connection. More rounds / different wait timing may be needed.

## Lessons Learned

- Retry on a fresh instance with more rounds (30+) and varied wait timing.
- Confirm the desync first: the poison request itself should make every second request return an unexpected status.

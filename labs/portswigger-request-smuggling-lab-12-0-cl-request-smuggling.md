# Lab: 0.CL request smuggling

- **Lab Name:** 0.CL request smuggling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** NOT SOLVED 28 Nov 2026 (3 rounds of the 0.CL XSS prefix)
- **Instance:** https://0a46009a043224b681c15d0d003d00f4.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

0.CL XSS prefix tried 3 rounds (outer `POST /resources/css/anything` with CL:0, smuggled prefix `GET /post?postId=5` with `User-Agent: a"/><script>alert(1)</script>` and trailing `X-Ignore: X`, no follow-up; victim triggered with search POSTs). Banner never flipped. Earlier wrong attempts (complete delete-carlos / GPOST smuggles with CL:0) also failed — the back-end rejected `Host: localhost` (400) and a missing Host (421), confirming the objective is the XSS, not the admin delete.

## Practical Explanation

The victim's request must land on the same back-end connection as the smuggled prefix to complete it; the connection-pool race and the victim's browsing cadence make this flaky, and the early-response gadget timing may need tuning.

## Lessons Learned

- Retry on a fresh instance with more rounds; try the Turbo Intruder 0cl-exploit.py double-desync approach from the official walkthrough.
- Confirm the User-Agent reflection on /post?postId=5 first.

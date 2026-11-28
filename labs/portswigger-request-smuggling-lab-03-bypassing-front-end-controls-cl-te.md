# Lab: Bypassing front-end security controls, CL.TE vulnerability

- **Lab Name:** Bypassing front-end security controls, CL.TE vulnerability
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a810029043a4353828b1f8900810073.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

CL.TE bypass: outer `POST /` with `Content-Length: 144`, `Transfer-Encoding: chunked`, body `0\r\n\r\n` + smuggled `GET /admin/delete?username=carlos HTTP/1.1\r\nHost: localhost\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1`. The front-end's access control blocks direct /admin requests, but the smuggled request reaches the back-end with `Host: localhost` (the internal host the back-end trusts), so carlos is deleted. Sent twice.

## Practical Explanation

The front-end and back-end disagree about where one request ends, so bytes I sent as one request's body were parsed by the back-end as the start of a second request. The lab's back-end counts the resulting behaviour (unrecognized method / 404 differential / admin delete) as proof the smuggling worked and flips the banner server-side.

## Lessons Learned

- The front-end closes the connection after one response, so the smuggled request's response is not directly readable — detect the solve via the banner on a fresh `GET /`.
- Send the attack TWICE (the second send is what flips the banner).
- Instances die ~30-40 min after launch, not 1 h — launch small batches and solve immediately.

# Lab: Bypassing front-end security controls, TE.CL vulnerability

- **Lab Name:** Bypassing front-end security controls, TE.CL vulnerability
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0ad5005d041da326808b8a05004200c4.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

TE.CL bypass: same smuggled request as Lab 3 (`GET /admin/delete?username=carlos`, `Host: localhost`), delivered via TE.CL: outer `POST /` with `Content-Length: 4`, `Transfer-Encoding: chunked`, chunk `87` (135 bytes) = the smuggled request, then `0\r\n\r\n`. Sent twice.

## Practical Explanation

The front-end and back-end disagree about where one request ends, so bytes I sent as one request's body were parsed by the back-end as the start of a second request. The lab's back-end counts the resulting behaviour (unrecognized method / 404 differential / admin delete) as proof the smuggling worked and flips the banner server-side.

## Lessons Learned

- The front-end closes the connection after one response, so the smuggled request's response is not directly readable — detect the solve via the banner on a fresh `GET /`.
- Send the attack TWICE (the second send is what flips the banner).
- Instances die ~30-40 min after launch, not 1 h — launch small batches and solve immediately.

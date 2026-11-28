# Lab: Basic CL.TE vulnerability

- **Lab Name:** Basic CL.TE vulnerability
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a4e00af04da9c1c81bad9c200df0038.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

Basic CL.TE: outer `POST /` with `Content-Length` covering the body, `Transfer-Encoding: chunked`, body `0\r\n\r\n` + smuggled `GPOST / HTTP/1.1\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1`. The back-end sees the unrecognized method `GPOST` and answers 403 "Unrecognized method GPOST" — the solve signal. Sent twice; banner verified on a fresh `GET /`.

## Practical Explanation

The front-end and back-end disagree about where one request ends, so bytes I sent as one request's body were parsed by the back-end as the start of a second request. The lab's back-end counts the resulting behaviour (unrecognized method / 404 differential / admin delete) as proof the smuggling worked and flips the banner server-side.

## Lessons Learned

- The front-end closes the connection after one response, so the smuggled request's response is not directly readable — detect the solve via the banner on a fresh `GET /`.
- Send the attack TWICE (the second send is what flips the banner).
- Instances die ~30-40 min after launch, not 1 h — launch small batches and solve immediately.

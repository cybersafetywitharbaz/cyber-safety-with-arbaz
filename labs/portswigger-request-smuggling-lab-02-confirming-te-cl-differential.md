# Lab: Confirming a TE.CL vulnerability via differential responses

- **Lab Name:** Confirming a TE.CL vulnerability via differential responses
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a3d00df04ca16958085f8e7001100fd.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

TE.CL differential: outer `POST /` with `Content-Length: 4`, `Transfer-Encoding: chunked`, chunk `5e` (94 bytes) = smuggled `POST /404 HTTP/1.1\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1`, then `0\r\n\r\n`. The front-end reads the chunked body; the back-end reads only the 4-byte chunk-size line as the body and parses the smuggled request as a new request; the next request returns 404 = solved. Sent twice.

## Practical Explanation

The front-end and back-end disagree about where one request ends, so bytes I sent as one request's body were parsed by the back-end as the start of a second request. The lab's back-end counts the resulting behaviour (unrecognized method / 404 differential / admin delete) as proof the smuggling worked and flips the banner server-side.

## Lessons Learned

- The front-end closes the connection after one response, so the smuggled request's response is not directly readable — detect the solve via the banner on a fresh `GET /`.
- Send the attack TWICE (the second send is what flips the banner).
- Instances die ~30-40 min after launch, not 1 h — launch small batches and solve immediately.

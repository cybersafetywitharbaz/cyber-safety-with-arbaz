# Lab: Confirming a CL.TE vulnerability via differential responses

- **Lab Name:** Confirming a CL.TE vulnerability via differential responses
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0ade008c031fec8281e28037002400d7.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

CL.TE differential: outer `POST /` with `Content-Length` covering the body, `Transfer-Encoding: chunked`, body `0\r\n\r\n` + smuggled `GET /404 HTTP/1.1\r\nX-Ignore: X\r\n\r\n`. The back-end reads the chunked body, then parses the smuggled bytes as a new request; the next request returns 404 = differential response = solved. Sent twice. NOTE: the incomplete-prefix variant (smuggled request WITHOUT the trailing CRLF) produced the 404 on the follow-up response but did NOT flip the banner after 4 sends — the complete-request variant (with trailing `\r\n\r\n`) flipped it on the second send.

## Practical Explanation

The front-end and back-end disagree about where one request ends, so bytes I sent as one request's body were parsed by the back-end as the start of a second request. The lab's back-end counts the resulting behaviour (404 differential) as proof the smuggling worked and flips the banner server-side.

## Lessons Learned

- The front-end closes the connection after one response, so the smuggled request's response is not directly readable — detect the solve via the banner on a fresh `GET /`.
- Send the attack TWICE (the second send is what flips the banner).
- For Lab 1, the smuggled request must be COMPLETE (trailing CRLF) — the incomplete-prefix form gives the 404 signal but does not flip the banner.
- Instances die ~30-40 min after launch, not 1 h — launch small batches and solve immediately.

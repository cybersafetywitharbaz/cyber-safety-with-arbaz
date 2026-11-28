# Lab: H2.CL request smuggling

- **Lab Name:** H2.CL request smuggling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED 28 Nov 2026 (6 rounds, victim never redirected)
- **Instance:** https://0a6a0008048391a5816bc55200330099.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official H2.CL payload tried 6 rounds (POST / with CL:0, body `GET /resources` with Host: <exploit-server>, CL:5, `x=1`; exploit file stored at /resources on the exploit server; 11 s wait per round). Banner never flipped.

## Practical Explanation

The smuggled redirect must land on the back-end connection the victim's next request uses; the connection-pool race and the victim's 10 s cycle make this flaky. It is also possible the CL:0 + body combination was not forwarded as expected on this instance.

## Lessons Learned

- Retry on a fresh instance; confirm the desync first with the `SMUGGLED` body.
- Try the intermediate step from the official solution: smuggle with Host: foo first and confirm the next request is redirected to an arbitrary host.

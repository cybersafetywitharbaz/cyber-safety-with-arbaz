# Lab: Basic TE.CL vulnerability

- **Lab Name:** Basic TE.CL vulnerability
- **Vulnerability Type:** Request Smuggling — TE.CL (front-end uses Transfer-Encoding, back-end uses Content-Length)
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0ad6005503644d4982e9560400d700d3.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

The lab app is a blog (posts at `/post?postId=1..10`), not the shop. `/login`, `/my-account` and `/admin` all return 404 from the front-end, so the "delete carlos" objective does not apply here — the basic labs are solved by making the back-end see a smuggled request with an unrecognized method, which the front-end then reports.

Smuggle a request whose method is `GPOST` (an unrecognized method) using a TE.CL desync. The front-end honours `Transfer-Encoding: chunked` and the back-end honours `Content-Length`, so the chunked body is parsed by the back-end as the start of a second request:

```
POST / HTTP/1.1
Host: <lab-host>
Content-Type: application/x-www-form-urlencoded
Content-Length: 4
Transfer-Encoding: chunked

5c
GPOST / HTTP/1.1
Content-Type: application/x-www-form-urlencoded
Content-Length: 15

x=1
0

```

The chunk `5c` is 92 bytes: the smuggled request `GPOST / HTTP/1.1\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1`. The trailing `0\r\n\r\n` ends the chunked body.

Send the request **twice** (two separate connections). The front-end closes the connection after one response, so the smuggled request's response is not directly readable — the solve is detected server-side. The second response is:

```
HTTP/1.1 403 Forbidden
Unrecognized method GPOST
```

That 403 is the solve signal. A fresh `GET /` then shows the "Congratulations, you solved the lab!" banner (verified).

## Practical Explanation

In a TE.CL desync the front-end and back-end disagree about where one request ends. The front-end reads the chunked body (ends at the `0` chunk) and forwards the whole stream; the back-end reads only the 4 bytes the `Content-Length: 4` header promises as the body, then treats the remaining bytes — the `GPOST ...` text — as the start of the next request. That next request has a nonsense method (`GPOST`), so the back-end rejects it with "Unrecognized method GPOST". The lab's back-end counts that rejection as proof the smuggling worked, and marks the lab solved. The trick that makes the detection work is sending the attack twice: the first send plants the smuggled request, the second send's response carries the 403 that proves it.

## Lessons Learned

- The front-end closes the connection after one response (`Connection: close`), so you cannot read the smuggled request's response directly — detect the solve via the banner / the 403 on a follow-up request.
- In TE.CL the chunk size must be exact: `5c` (92) is the byte length of the whole smuggled request including its own `Content-Length: 15` body `x=1`.
- The basic Request Smuggling labs on the blog app have a different objective from the shop labs — there is no `/admin/delete` to reach; the unrecognized-method 403 is the solve.
- Instances expire after ~15 min inactivity or ~1 h since creation, so keep requests flowing and work promptly.

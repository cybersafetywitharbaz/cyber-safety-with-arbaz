# Lab: CL.0 request smuggling

- **Lab Name:** CL.0 request smuggling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a4600a3048ba1eb80b862490053000b.web-security-academy.net
- **Endpoint:** `POST /` (blog app home page)

## Solution

CL.0: the back-end ignores `Content-Length`, so the outer request's body is parsed as a new request. Outer request (official solution):

```
POST /resources/images/blog.svg HTTP/1.1
Host: <lab-host>
Content-Type: application/x-www-form-urlencoded
Content-Length: 50
Connection: keep-alive
(+ session Cookie)

GET /admin/delete?username=carlos HTTP/1.1
Foo: x
```

The smuggled request is an INCOMPLETE prefix — it ends mid-header at `Foo: x` with no trailing CRLF. The follow-up `GET /` (sent on the same connection) completes the `Foo` header line, and the front-end's rewritten headers (including `Host: localhost`) become part of the smuggled request, so the back-end serves /admin and deletes carlos. The static-file path `/resources/images/blog.svg` matters: a plain `POST /` does not desync this lab. Sent twice; banner verified on a fresh `GET /`.

## Practical Explanation

In CL.0 the back-end ignores Content-Length entirely, so after the outer request's headers it immediately treats the body bytes as a new request. Because the smuggled prefix is incomplete, the NEXT request's bytes complete it — and the front-end rewrites that next request's Host to localhost, which is what makes /admin reachable. The earlier delete-carlos and GPOST attempts on plain `POST /` failed because the outer path was wrong and the smuggled request was complete (so no front-end rewriting was applied to it).

## Lessons Learned

- CL.0 smuggles are prefixes, not complete requests: end mid-header (`Foo: x`, no CRLF) and let the next request complete it.
- The outer path matters: use a static-file path under /resources.
- The front-end's Host rewriting (to localhost) is what grants /admin access — a complete smuggled request needs an explicit `Host: localhost`.

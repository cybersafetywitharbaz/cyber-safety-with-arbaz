# Lab: Bypassing access controls via HTTP/2 request tunnelling

- **Lab Name:** Bypassing access controls via HTTP/2 request tunnelling
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Expert
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a4c00530415aa7f81a03e5000a3004e.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

HTTP/2 request tunnelling (official solution). Step 1: CRLF injection via a header NAME (`foo: bar\r\nHost: abc`, value `xyz`) — the error response confirmed the injected host is processed. Step 2: header name `foo: bar\r\nContent-Length: 500\r\n\r\nsearch=x` leaked the front-end's internal headers from the reflected search page (X-FRONTEND-KEY: 6796329086112783..., X-SSL-VERIFIED, X-SSL-CLIENT-CN). Step 3: changed the method to HEAD, :path /login (a short resource), and tunnelled `GET /admin` with `X-SSL-VERIFIED: 1`, `X-SSL-CLIENT-CN: administrator` and the leaked key via the header name — the tunnelled /admin response appeared nested in the HEAD response. Step 4: same tunnel with `GET /admin/delete?username=carlos` deleted carlos.

## Practical Explanation

HTTP/2 header names can also carry CRLF: the front-end writes the name verbatim when downgrading to HTTP/1.1, so a crafted name becomes new headers and even a whole new request ('tunnelling'). The front-end's internal client-authentication headers (X-SSL-VERIFIED, X-SSL-CLIENT-CN, X-FRONTEND-KEY) are trusted by the back-end, so leaking them via the reflected search lets you impersonate a verified administrator.

## Lessons Learned

- Raw HTTP/2 frames are required (the `h2` library rejects CRLF in names).
- Read the nested response via a SHORT resource (:path /login) — the HEAD response's Content-Length limits how much of the tunnelled response you see.
- The delete may succeed even though the response is an error — always check the banner.

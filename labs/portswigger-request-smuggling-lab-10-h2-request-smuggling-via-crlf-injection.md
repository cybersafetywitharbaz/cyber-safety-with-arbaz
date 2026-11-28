# Lab: HTTP/2 request smuggling via CRLF injection

- **Lab Name:** HTTP/2 request smuggling via CRLF injection
- **Vulnerability Type:** Request Smuggling
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED 28 Nov 2026 (4 rounds, no victim session in recent searches)
- **Instance:** https://0a19000904669e8f808ceeb0009f001c.web-security-academy.net/
- **Endpoint:** `POST /` (blog app home page)

## Solution

Official H2 CRLF payload tried 4 rounds (header `foo: bar\r\nTransfer-Encoding: chunked`, body `0\r\n\r\nPOST /` with CL:800 and `search=x`, 16 s wait, home page re-read for the victim's session). No victim session ever appeared in the recent searches.

## Practical Explanation

The victim's request must land on the same back-end connection as the smuggled request to be swallowed into the search value; the 15 s victim cycle and the connection-pool race make this flaky, and the reflected search value may have been delivered to a different request.

## Lessons Learned

- Retry on a fresh instance with more rounds; confirm the desync first (body `0\r\n\r\nSMUGGLED` should make every second request 404).
- Check the search-results response directly as well as the recent-searches list.

# Lab: Discovering vulnerabilities quickly with targeted scanning

- **Lab name:** Discovering vulnerabilities quickly with targeted scanning
- **Vulnerability type:** XXE / XInclude — out-of-band resource load (file disclosure)
- **Difficulty:** Practitioner
- **Topic:** Essential Skills — Using Burp Scanner during manual testing
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0a13005c04772d2d80d1d55600160091.web-security-academy.net/ (launched 29 Nov 01:25–01:32, cloud Env 1)
- **Time limit:** 10 minutes from launch (timer on the lab page)

## Solution

1. The lab goal is to retrieve the contents of `/etc/passwd` within 10 minutes. The suspicious endpoint is the stock check, `POST /product/stock` (same shop app as the XML-encoding lab).
2. Key discovery: this instance's stock check is **form-encoded**, not XML — `stockCheckPayload.js` sets `Content-Type: application/x-www-form-urlencoded` and sends `productId`/`storeId` as form fields. Sending an XML body to `/product/stock` returns `400 "No such product or store"` (even a plain valid XML body), so the XML-body approach does not work here.
3. The server parses the form field values as XML. An XInclude payload in the **`productId`** form field works:
   ```
   POST /product/stock
   productId=<foo xmlns:xi="http://www.w3.org/2001/XInclude"><xi:include parse="text" href="file:///etc/passwd"/></foo>&storeId=1
   ```
4. The server resolves the XInclude, the product lookup fails, and the error message leaks the file:
   ```
   400 "Invalid product ID: root:x:0:0:root:/root:/bin/bash daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin ..."
   ```
   The banner flipped immediately — fresh `GET /` showed **"Congratulations, you solved the lab!"** (verified again with a fresh anonymous session before the instance expired).
5. Dead ends recorded: XInclude/XXE entity payloads sent as an XML body (in `productId`, in `storeId`, as the whole body, as a nested element, as a direct child of `<stockCheck>`) all returned `400 "No such product or store"`; XInclude in the `storeId` form field returned `200` with a stock number and no file contents.

## Practical explanation

The scanner's "out-of-band resource load" finding points at the XML parser, but the *transport* matters: this instance expects form-encoded fields, and the XML parsing happens on the field values. The XInclude directive tells the parser to fetch an external resource (`file:///etc/passwd`) and inline its contents; when the product lookup then fails, the application helpfully echoes the resolved value in its error message. The fix is to disable XInclude/DTD processing in the XML parser (and to never echo untrusted input in error messages).

## Lessons learned

- Always read the client's actual request format first (`stockCheckPayload.js` showed form-encoded, not XML) — the same endpoint behaves differently per lab instance.
- When an XML-body attack fails with a generic 400, try the payload inside the form field values — the server may parse fields as XML even when the body is form-encoded.
- Error messages are a disclosure channel: the file contents arrived inside an "Invalid product ID" error, not a 200 response.
- The 10-minute timer means: attack the likely endpoint first, don't spend the window on a full scan.

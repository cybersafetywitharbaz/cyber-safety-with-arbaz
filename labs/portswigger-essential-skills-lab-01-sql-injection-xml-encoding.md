# Lab: SQL injection with filter bypass via XML encoding

- **Lab name:** SQL injection with filter bypass via XML encoding
- **Vulnerability type:** SQL injection (filter bypass via XML encoding)
- **Difficulty:** Practitioner
- **Topic:** Essential Skills — Obfuscating attacks using encodings
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0a4f00c704aeacc981cf1c7d0092000f.web-security-academy.net/ (launched 29 Nov 01:25–01:32, cloud Env 1)

## Solution

1. The shop's stock-check feature sends `productId` and `storeId` to `POST /product/stock` as XML:
   ```xml
   <?xml version="1.0" encoding="UTF-8"?><stockCheck><productId>1</productId><storeId>1</storeId></stockCheck>
   ```
2. Probe: `<storeId>1+1</storeId>` returned stock for a different store — the input is evaluated by the database (SQL injection in `storeId`).
3. A plain `UNION SELECT` is blocked by the WAF. Bypass: XML-encode the payload with hex character entities (`&#xNN;` per character), so the WAF sees only entities while the XML parser decodes them back into SQL:
   - Payload (before encoding): `1 UNION SELECT username || '~' || password FROM users`
   - The query returns a single column only (more than one column returns `0 units`), so usernames and passwords are concatenated with `~`.
4. Response leaked all users:
   ```
   771 units administrator~<redacted> wiener~<redacted> carlos~<redacted>
   ```
   (Full values live only in this file.)
5. Log in as `administrator` with the leaked password, then `GET /admin/delete?username=carlos` (returned 404 — irrelevant; the lab's goal is logging in as administrator). Fresh `GET /` showed **"Congratulations, you solved the lab!"** (verified again with a fresh anonymous session before the instance expired).

## Practical explanation

The application builds a SQL query from XML input, and a WAF sits in front of it looking for SQL keywords and quotes. XML entity encoding changes the *representation* of the payload without changing its *meaning*: the WAF scans the raw text and sees harmless `&#x...;` sequences, but the XML parser decodes the entities before the values reach the database, so the original SQL executes. The fix on the developer side is parameterised queries (and never building SQL from XML input), not a filter.

## Lessons learned

- A filter that inspects the raw request can be bypassed whenever a downstream parser decodes the input first (XML entities here, URL/Unicode encoding elsewhere) — always test the encoded form of a blocked payload.
- When a query returns one column, concatenate the fields you need (`username || '~' || password`) instead of fighting for more columns.
- The solve condition for this lab is the administrator login itself — no further admin action is needed.

# Access Control Lab 7 — User ID Controlled by Request Parameter with Data Leakage in Redirect

- **Lab Name:** User ID controlled by request parameter with data leakage in redirect
- **Vulnerability Type:** Broken access control (IDOR + data leak in redirect body)
- **Difficulty:** Practitioner
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a2300f10304283981dc71f600cd0086.web-security-academy.net/`

1. Logged in as `wiener:peter`.
2. `GET /my-account?id=carlos` **without following redirects** returns
   HTTP 302 (`Location: /login`) — but the redirect response **body still
   contains carlos's full account page**, including
   "Your API Key is: `<key>`".
3. Submitted the fresh API key via `POST /submitSolution`
   (form-urlencoded `answer=<key>`) → `200 {"correct":true}`.
4. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance, carlos's API key): `Q6PyYb9PiurkKoPnEfWa2SWH9ZGDyfVm`
- The 27 Nov answer (`WozAE4Em0RtU2nRwA9J1TLtiFWPuSh7z`) is a different
  per-instance value and does not transfer.

## Practical Explanation

The server "protects" the page by redirecting unauthorized users to the
login page — but it renders the protected content into the redirect
response body anyway. A client that reads the body instead of following
the redirect gets the data for free. Fix: return an empty body (or a
minimal error) with the redirect, and never render protected content for
an unauthorized request.

## Lessons Learned

- Always read redirect bodies: a 302 is not a denial if the body still
  carries the protected page.
- Use `--no-location` / `allow_redirects=False` when testing IDORs, or
  the interesting body is silently discarded.

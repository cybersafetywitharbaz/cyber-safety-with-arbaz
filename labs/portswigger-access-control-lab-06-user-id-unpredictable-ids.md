# Access Control Lab 6 — User ID Controlled by Request Parameter, with Unpredictable User IDs

- **Lab Name:** User ID controlled by request parameter, with unpredictable user IDs
- **Vulnerability Type:** Broken access control (IDOR with GUID user IDs)
- **Difficulty:** Practitioner
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a42005c0396b3558236154e00020084.web-security-academy.net/`

1. User IDs are GUIDs, so `id=carlos` does not work. The GUID must be
   found first: blog post 6 (`/post?postId=6`) is authored by carlos and
   its author link is `/blogs?userId=8c008714-9d05-4db0-8d53-50c6fc679ff1`.
2. Logged in as `wiener:peter`, then
   `GET /my-account?id=8c008714-9d05-4db0-8d53-50c6fc679ff1` — the page
   returns carlos's account, showing "Your API Key is: `<key>`".
3. Submitted the fresh API key via `POST /submitSolution`
   (form-urlencoded `answer=<key>`) → `200 {"correct":true}`.
4. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance, carlos's API key): `GR6EE0S3imxNkArdGFAQZ5aBOI3R9cK1`
- The 27 Nov answer (`0lw8oQpqDMLdNw9QvMONOv0g8dkSWKS9`) and carlos's GUID
  from that instance are both per-instance values and do not transfer.

## Practical Explanation

Unpredictable (GUID) user IDs slow an attacker down but do not fix the
vulnerability: the GUID is not secret — it leaks through ordinary pages
(the blog author link). The real fix is the same as Lab 5: check the
session's user against the requested ID on the server.

## Lessons Learned

- "Unpredictable" is not "secret": if an ID appears anywhere public
  (author links, comments, post metadata), it can be harvested.
- Re-derive both the GUID and the key on every fresh instance.

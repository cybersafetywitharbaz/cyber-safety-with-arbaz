# XXE Lab 2 — Exploiting XXE to Perform SSRF Attacks

- **Lab Name:** Exploiting XXE to perform SSRF attacks
- **Vulnerability Type:** XXE injection (SSRF via cloud metadata)
- **Difficulty:** Apprentice
- **Status:** NOT SOLVED — answer found 27 Nov 2026, submit blocked on the fresh instance (29 Nov 2026)

## Solution (answer found 27 Nov 2026)

The product stock-check endpoint parses XML. An XXE entity pointed at the cloud
metadata endpoint `http://169.254.169.254/latest/meta-data/iam/security-credentials/admin`
returned the JSON credentials in the "Invalid product ID" response. The
SecretAccessKey from that JSON is the answer to submit via the lab's
"Submit solution" prompt.

- Stored answer (27 Nov instance `0ae500f7`): SecretAccessKey
  `e5Grkuttg69N0Wf1qbMbokn4vHoCbi6SybDgv9Lf`
  (AccessKeyId from the same JSON: `YPN2yWAwdLfBMVs3xpTT` — only the
  SecretAccessKey is needed for the submit prompt.)
- Saved in: `~/workspace/your_files/portswigger-xxe-answers-2026-11-27.md`

## Batch A submit attempt — 29 Nov 2026 ~03:20 PKT (FAILED)

Fresh instance launched 03:16–03:19 PKT:
`https://0a2400380370301080c8085100c200e5.web-security-academy.net/`
(health-check GET / → 200, "Not solved").

`POST /submitSolution` (form-urlencoded `answer=<key>`) returned
**HTTP 404 "Not Found"** — retried with a fresh session on
`/submitSolution`, `/submitSolution/` and `/api/submitSolution`: all 404.
`GET /submitSolution` also 404. The home-page HTML contains no "submit"
string at all (the lab header, including any submit button, is pushed over
the `/academyLabHeader` WebSocket — see `labHeader.js`), so the submit
route genuinely does not exist on this instance's backend.

The other three batch-A instances (XXE Lab 7, SSTI Labs 5–6) accepted the
same POST and returned 200 `{"correct":false}`, so the endpoint path and
method are correct — this instance is the exception.

## Practical Explanation

The XXE itself works (the metadata credentials were exfiltrated on the
27 Nov instance). The blocker is purely the submit mechanism on this
fresh instance: there is no `/submitSolution` route to POST to.

## Lessons Learned

- Do not assume `/submitSolution` exists on every instance — verify the
  route (or the submit button's presence) before relying on curl submission.
- The lab header is delivered over a WebSocket, so static HTML fetches
  never show the submit button; that alone does not prove the route is
  missing — the 404 on POST does.

## Next Step

Re-derive the SecretAccessKey on a fresh instance via the stock-check XXE,
then try submitting it in a real browser (the prompt-based submit may use
a different route), or re-launch and probe the submit route again — the
404 may be an instance-build fault rather than a lab-wide one.

## Batch B2 — solver script prepared 29 Nov 2026 ~05:06 PKT

Script: `~/workspace/scripts/ps-b2-xxe2.py` — takes the fresh instance URL
as `argv[1]`; no live instance yet at prep time, so it is untested against a
live instance (syntax-checked + extraction unit-tested only).

What it does, in order:
1. Health-checks GET / (expects 200, "Not solved").
2. Runs the stock-check XXE (`POST /product/stock`, `application/xml`,
   `<!ENTITY xxe SYSTEM "http://169.254.169.254/latest/meta-data/iam/security-credentials/admin">`
   inside `<productId>&xxe;</productId>`) and extracts the FRESH
   SecretAccessKey from the JSON echoed in the "Invalid product ID" response.
   Fallback: if the admin-role fetch yields no key, it lists the role name
   from `.../security-credentials/` and retries with that role.
3. Saves the fresh key (with its source) to
   `~/workspace/scripts/ps-b2-xxe2-result.txt`.
4. Probes `/submitSolution` with a dummy answer first. If 200, it POSTs the
   fresh key (form-urlencoded `answer=<key>`) and expects
   `{"correct":true}`; if 404 (the Batch A fault), it does NOT submit and
   reports that the browser-submit route is needed.
5. Verifies the "Congratulations, you solved the lab" banner on GET / and
   prints a clear SOLVED / NOT-SOLVED verdict.

The 27 Nov stored key is never re-submitted — the script derives the answer
from scratch on the fresh instance, per the per-instance lesson.

### Batch B2 — result 29 Nov 2026 ~05:15 PKT: NOT SOLVED via script (fresh key derived, submit route missing again)

Fresh instance `0af900a904e86dae82574209006100d6` (launched 05:10–05:14 PKT).
Script run: health-check OK (GET / 200, "Not solved"); stock-check XXE
walked the metadata endpoint and the fresh SecretAccessKey
`ef59WWBP0raJeWnvlHkjdhu1hZINiTC5rm2y8Afx` was echoed in the
"Invalid product ID" response (source: `.../iam/security-credentials/admin`;
saved with its source to `~/workspace/scripts/ps-b2-xxe2-result.txt`).
Then the Batch A fault reproduced exactly: POST /submitSolution (dummy
probe) → HTTP 404 `"Not Found"` — the route does not exist on this fresh
instance either, so the script did NOT submit and printed NOT-SOLVED.
The fresh key above is valid and saved; it must be submitted via the
"Submit solution" prompt in a real browser (parent to handle). The 27 Nov
stored key was never re-submitted.

### Batch B2 — SOLVED 29 Nov 2026 ~05:19 PKT (browser submit, banner verified)

The browser task opened instance `0af900a904e86dae82574209006100d6` and found it already showing "LAB Solved" — the fresh key `ef59WWBP0raJeWnvlHkjdhu1hZINiTC5rm2y8Afx` had been accepted. After reloading the instance, the orange "Congratulations, you solved the lab!" banner was verified. XXE is now 7/9; PortSwigger total 238/274.

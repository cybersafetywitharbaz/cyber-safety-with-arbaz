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

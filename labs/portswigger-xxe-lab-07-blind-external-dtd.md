# XXE Lab 7 — Exploiting Blind XXE to Exfiltrate Data Using a Malicious External DTD

- **Lab Name:** Exploiting blind XXE to exfiltrate data using a malicious external DTD
- **Vulnerability Type:** Blind XXE injection (external DTD exfiltration)
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED — answer found 27 Nov 2026, stored answer REJECTED on the fresh instance (29 Nov 2026)

## Solution (answer found 27 Nov 2026)

A malicious DTD was hosted on the lab's exploit server
(`https://exploit-0a69006e04491237809f7fa3019b003e.exploit-server.net/dtd`)
with the exfil URL pointed back at the exploit server itself instead of
Burp Collaborator. The lab's Java parser fetched the DTD and then requested
`GET /?x=f92539deced2`, visible in the exploit server's access log — the
value is the instance's hostname (`/etc/hostname`). The stock check itself
returned "XML parsing error" and the lab did NOT auto-solve, so the hostname
must be submitted via "Submit solution".

- Stored answer (27 Nov instance `0a42006d`): hostname `f92539deced2`
- Saved in: `~/workspace/your_files/portswigger-xxe-answers-2026-11-27.md`

## Batch A submit attempt — 29 Nov 2026 ~03:20 PKT (REJECTED)

Fresh instance launched 03:16–03:19 PKT:
`https://0a2800590496c65a81d339aa004600a2.web-security-academy.net/`
(exploit server `https://exploit-0a3100710462c6bd81ad385601ea00af.exploit-server.net`,
health-check GET / → 200, "Not solved").

`POST /submitSolution` (form-urlencoded `answer=f92539deced2`) returned
**200 `{"correct":false}`**, and a fresh GET / showed no solve banner.

## Practical Explanation

The hostname is a **per-instance value**: each fresh instance has a
different `/etc/hostname`. The stored hostname was exfiltrated from the
27 Nov instance and does not transfer to a new one. The submit mechanism
itself works fine (the endpoint returned a clean `correct:false`).

## Lessons Learned

- Stored answers that are per-instance values (hostnames, generated
  secrets, per-instance passwords) do NOT survive a re-launch. The
  27 Nov assumption that "the 11 stored answers are still valid values"
  is disproven for fresh instances — at least for this lab.
- The correct fix is to **re-run the exfiltration on the fresh instance**
  (host the DTD on that instance's exploit server, trigger the stock
  check, read the hostname from the access log) and submit the fresh value.

## Next Step

Re-launch fresh, re-run the DTD exfiltration on that instance, submit the
hostname it leaks. Do NOT re-submit the 27 Nov hostname.

**Numbering note:** this lab is progress-file Lab 7, but it is position 5
in the topic's "All labs" list — batch A launched by list position, which
is why the launched instance is the blind-external-DTD lab and not the
image-upload lab (progress-file Lab 5 = All-labs position 8, not launched
in batch A).

## Batch B2 — solver script prepared 29 Nov 2026 ~05:07 PKT

Solver: `~/workspace/scripts/ps-b2-xxe7.py` — run once the coordinator
supplies a fresh instance URL + exploit-server URL:

```
python3 ps-b2-xxe7.py <instance-url> <exploit-server-url>
```

What it does (all against the fresh instance only — the stored 27 Nov
hostname `f92539deced2` is never submitted; it is only kept as a
stale-value warning constant):
1. Health-checks GET / (expects 200, "Not solved").
2. Stores the malicious DTD at `/dtd` on the lab's own exploit server
   via the store form (`formAction=STORE`, head `Content-Type: text/xml`;
   path-field discovery + `urlIsHttps=on` reuse the proven
   `ps-cache-poisoning.store_file` shape). DTD reads
   `file:///etc/hostname` and makes the parser request
   `https://<exploit-server>/?x=<hostname>` — exfil to the exploit
   server itself, NOT Burp Collaborator. Verifies the DTD is served back
   at GET /dtd before triggering.
3. Triggers `POST /product/stock` (`Content-Type: application/xml`) with
   a DOCTYPE referencing the hosted DTD (expected reply "XML parsing
   error"; the lab does not auto-solve).
4. Polls the exploit-server access log (up to 180 s, re-triggering the
   stock check every other poll) for `GET /?x=<hostname>`.
5. Submits the freshly exfiltrated hostname via
   `POST /submitSolution` (`answer=<hostname>`), requires
   `{"correct":true}` AND the "Congratulations, you solved the lab!"
   banner on GET / before printing SOLVED; otherwise NOT-SOLVED with
   exit code 1.

Guardrails: refuses non-`web-security-academy.net` instance hosts and
non-`exploit-server.net` exploit hosts; reuses the existing
`ps-csrf.py` ExploitServer form parser / log fetcher (no hard-coded
form field names). Prepared with no live instance — NOT yet run against
a fresh instance; first live run is the coordinator's follow-up with
the two URLs.

### Batch B2 — result 29 Nov 2026 ~05:15 PKT: SOLVED (banner verified twice)

Fresh instance `0a41005e04ec7a8480f53a0600460020` (launched 05:10–05:14 PKT),
exploit server `exploit-0af400c204887a8e80e33998018b0007`. Script run:
DTD stored at `/dtd` on the exploit server (store-form discovery worked
live — fields `urlIsHttps`, `responseFile`, `responseHead`, `responseBody`),
verified served back at GET /dtd; stock-check XXE returned "XML parsing
error" as expected; exploit-server access log exfiltrated the fresh
hostname `4fb19b7e84ab`; POST /submitSolution → `{"correct":true}` and the
"Congratulations, you solved the lab" banner was present. Banner
re-verified by an independent GET / at ~05:31 PKT. The stored 27 Nov
hostname `f92539deced2` was never submitted.

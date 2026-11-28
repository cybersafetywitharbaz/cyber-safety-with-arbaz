# Lab: Exploiting NoSQL injection to extract data

- **Lab Name:** Exploiting NoSQL injection to extract data
- **Vulnerability Type:** NoSQL injection — JavaScript (`$where`) injection in a user lookup, boolean-based data extraction
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified on a fresh anonymous GET /) — see "SOLVED on retry" below.
- **Instance:** https://0a8a0064039b654180114e1000eb00d4.web-security-academy.net/ (fresh instance launched 29 Nov 02:46; earlier instances 0ac3009a (18:45) and 0ac60059, both expired)
- **Endpoint:** `GET /user/lookup?user=...` (login required, wiener:peter)
- **Administrator password (recovered):** `ettrbsuw` — 8 lowercase characters; recovered char-by-char via the `$where` boolean oracle (see "SOLVED on retry").

## What works (verified)

1. Login is **form-encoded**, not JSON: `POST /login` with
   `username=wiener&password=peter&csrf=<token from the login page>`.
   A JSON login is rejected with HTTP 400 `"Missing parameter 'csrf'"` —
   this lab's endpoint only reads form parameters (Lab 2's JSON login
   does not work here).
2. `GET /user/lookup?user=wiener` (logged in as wiener) returns JSON:
   `{"username": "wiener", "email": "wiener@normal-user.net", "role": "user"}`.
3. The `user` parameter is spliced into a `$where` JavaScript
   expression. A single `'` causes an error; `wiener'+'` is valid.
4. Boolean oracle (when the backend is healthy):
   - False: `administrator' && '1'=='2` →
     `{"message": "Could not find user"}`.
   - True: `administrator' && '1'=='1` → administrator's details.
5. **The `|| 'a'=='b` tail is mandatory.** The app appends a closing `'`
   after the user input, so a payload without the tail is a JavaScript
   syntax error (`{"message": "There was an error getting user details"}`).
   With the tail, the expression parses and evaluates correctly.
6. Password length confirmed by binary search while the backend was
   healthy: `administrator' && this.password.length < N || 'a'=='b`
   gives length **8** (`< 8` false, `< 9` true).

## SOLVED on retry (fresh instance, 29 Nov 2026)

The `$where` backend flips between healthy and broken over minutes. On the fresh instance (0a8a0064, launched 02:46) the first solver run failed the same way (login OK, length re-confirmed 8, first char call errored). A probe a minute later found the backend HEALTHY — `administrator' && this.password[0]=='a' || 'a'=='b` returned a clean FALSE — and the full extraction ran immediately in that window: length re-confirmed 8, then char-by-char `administrator' && this.password[i]=='c' || 'a'=='b` (a-z, then digits if needed) recovered the password in ~2 minutes with no errors. Form-encoded login as administrator with the recovered password succeeded (200), and the home page showed "Congratulations, you solved the lab!" — re-verified with a fresh anonymous `GET /`. Scripts: `/tmp/nosql_probe.py` (health probe), `/tmp/nosql_extract.py` (extraction). Solver `~/workspace/scripts/ps-nosql.py` Lab 3 URL updated to the 0a8a0064 instance.

**Lesson:** when the backend is flaky-but-intermittent, don't just retry the whole run — probe the oracle for a healthy window first, then extract fast inside it.

## Diagnosis — why it was not solved (28 Nov; superseded by the solve above)

The instance's `$where` evaluation is intermittently broken. Identical
payloads flip between working and erroring across sessions with no
change on my side:

- In one session, `this.password[0]=='a' || 'a'=='b` (and `charAt`,
  `slice`, `indexOf`, `startsWith`) returned "Could not find user"
  correctly; minutes later the same payloads returned
  `{"message": "There was an error getting user details"}`.
- At its worst, **any** access to `this` threw — even
  `this.username=='administrator'` and `Object.keys(this).length>2` —
  while a payload that never touches `this`
  (`administrator' && '1'=='1`) still returned the administrator.
- Retries (4× with 2 s sleeps), fresh sessions, and fresh logins did not
  help during a broken stretch; the backend recovered on its own after
  several minutes, then broke again mid-extraction.
- The char-by-char extraction (`this.password[i]=='c'`, ~150 oracle
  calls for an 8-character lowercase password) could never complete:
  the first character call errored persistently through all retries in
  two separate extraction runs (51 s of retries each).

The password itself was never recovered — the earlier "aaaaaaaa" result
was an artefact of treating the error response as "true" (the first
oracle version counted any response without "Could not find user" as
true; the fixed oracle only counts administrator details as true and
raises on the error response).

### Fresh-instance retry (28 Nov ~18:45) — same failure

A genuinely fresh instance was launched (0ac3009a, replacing the expired
0ac60059) and the solver re-run unchanged (`python3
~/workspace/scripts/ps-nosql.py 3`, script's Lab 3 URL updated to the
new instance). Result: wiener login OK, lookup wiener OK, password
length re-confirmed as **8** by binary search — then the very first
char-extraction call failed with
`{"message": "There was an error getting user details"}` and kept
failing through all retries and fresh sessions (the strict oracle
raises `ValueError` after 3 attempts × 3 inner tries). Total run: ~52 s.
**Conclusion: the flaky `$where` is NOT instance-specific — it follows
fresh instances too.** It is a platform/backend fault (likely the
`$where` sandbox choking under load), not a payload or session problem.
No further retry was attempted; retrying again immediately would just
hit the same fault.

## Next step

Retry much later (hours, not minutes) when the backend may be stable —
a fresh instance alone does NOT fix it (proven 18:45: the new instance
broke at the very first char-extraction call). The extraction needs only
~150 oracle calls once the backend holds up: binary-search the length
(already known: 8), then for each position test `a-z0-9` with
`administrator' && this.password[i]=='c' || 'a'=='b`, then log in as
administrator with the recovered password (form-encoded login). The
solver script `~/workspace/scripts/ps-nosql.py` (Lab 3, with the strict
oracle and the mandatory tail; URL now points at the 0ac3009a instance)
is ready to re-run unchanged — update the URL if that instance has
expired by then.

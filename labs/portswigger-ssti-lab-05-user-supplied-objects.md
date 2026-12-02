# SSTI Lab 5 — Server-Side Template Injection with Information Disclosure via User-Supplied Objects

- **Lab Name:** Server-side template injection with information disclosure via user-supplied objects
- **Vulnerability Type:** Server-side template injection (Django)
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED — answer found 27 Nov 2026, stored answer REJECTED on the fresh instance (29 Nov 2026)

## Solution (answer found 27 Nov 2026)

Logged in as content-manager, edited the product description template to
`{{settings.SECRET_KEY}}`, saved, and the product page rendered the
framework's secret key in the Description field.

- Stored answer (27 Nov instance): Django SECRET_KEY
  `68wdiohy4xa9v4kc2qqh8scy5hj6rqgx`
- Saved in: `~/workspace/your_files/portswigger-ssti-answers-2026-11-27.md`

## Batch A submit attempt — 29 Nov 2026 ~03:20 PKT (REJECTED)

Fresh instance launched 03:16–03:19 PKT:
`https://0a78004d03d8080d801be9fd004a00df.web-security-academy.net/`
(health-check GET / → 200, "Not solved").

`POST /submitSolution` (form-urlencoded `answer=68wdiohy4xa9v4kc2qqh8scy5hj6rqgx`)
returned **200 `{"correct":false}`**, and a fresh GET / showed no solve
banner.

## Practical Explanation

The Django SECRET_KEY is a **per-instance value**: each fresh instance is
generated with a different secret. The stored key was read from the
27 Nov instance and does not transfer to a new one. The submit mechanism
itself works fine (the endpoint returned a clean `correct:false`).

## Lessons Learned

- Stored answers that are per-instance generated secrets do NOT survive a
  re-launch. The 27 Nov assumption that "the 11 stored answers are still
  valid values" is disproven for fresh instances — at least for this lab.
- The correct fix is to **re-derive the key on the fresh instance**
  (log in as content-manager, set the template to
  `{{settings.SECRET_KEY}}`, read the rendered Description) and submit the
  fresh value.

## Next Step

Re-launch fresh, re-derive the SECRET_KEY on that instance, submit the
fresh value. Do NOT re-submit the 27 Nov key.

## Batch B2 — solver script prepared 29 Nov 2026 ~05:06 PKT

Script: `~/workspace/scripts/ps-b2-ssti5.py`
Run: `python3 ~/workspace/scripts/ps-b2-ssti5.py <fresh-instance-url>`

What it does, end to end on the fresh instance (no stored key is used):
1. Health-checks GET / (200, "Not solved"; exits SOLVED if the
   "Congratulations" banner is already there).
2. Logs in as `content-manager:C0nt3ntM4n4g3r` (credentials from the Lab 3
   write-up — the Lab 5 write-up never recorded the password, so it was
   recovered from `labs/portswigger-ssti-lab-03-documentation.md`).
3. Opens `/product/template?productId=1`, parses the editor form
   generically (live field names + CSRF token, `action=save`), and saves
   the template `{{settings.SECRET_KEY}}`.
4. Reads the rendered product page and extracts the fresh SECRET_KEY
   from the Description (longest 20–64-char token, HTML-unescaped,
   excluding hidden-input values such as CSRF tokens).
5. Submits the fresh key via POST /submitSolution (`answer=<key>`) and
   checks `{"correct":true}`.
6. Verifies the "Congratulations" banner on GET / and prints a clear
   `RESULT: SOLVED` / `RESULT: NOT SOLVED` verdict (exit 0 / 1).
   Page dumps go to `~/workspace/logs/b2-ssti5-*.html`.

Preparation checks passed: script compiles; form parser and key
extraction tested against synthetic template/product pages (including a
Django-style 50-char key with punctuation and an `&amp;` entity, which
prompted an HTML-unescape fix in the extractor). Not yet run against a
live instance — awaiting the fresh URL.

### Batch B2 — result 29 Nov 2026 ~05:30 PKT: SOLVED (banner verified twice)

Fresh instance `0a1c00740410f2f181729d2f00940002` (launched 05:10–05:14 PKT).
First run FAILED: the template save POST to
`/product/template?productId=1` returned HTTP 404. Diagnosis from the
live editor HTML: the form's submit button is named **`template-action`**
(values `preview` / `save`) — the script only accepted buttons named
`action`/`save`, so no save field was sent and the server 404'd the
bare POST. A probe with `action=save` also 404'd, confirming the field
name was the fault, not the value. Fix: both B2 SSTI scripts now parse
`<button>` tags and send `template-action=save` (preferring the `save`
button when preview/save are both present). Re-run: save POST → HTTP 200
(redirected to `/product?productId=1`); `{{settings.SECRET_KEY}}`
rendered the fresh key `ee6fntjyz5zzya6gtlfqyvpdm4rgoxyc` in the
Description; POST /submitSolution → `{"correct":true}`; banner verified
by the script and again by an independent GET / at ~05:31 PKT. (Correction
to the prep note above: the save field is `template-action=save`, not
`action=save`.) The stored 27 Nov key was never submitted.

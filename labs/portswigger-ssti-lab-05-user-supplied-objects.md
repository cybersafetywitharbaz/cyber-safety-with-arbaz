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

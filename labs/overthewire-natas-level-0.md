# OverTheWire Natas — Level 0

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / information disclosure (HTML source)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas0.natas.labs.overthewire.org/` (HTTP Basic Auth, natas0/natas0)

## Objective

Find the password for the next level (natas1) somewhere on the natas0 page.

## Solution

1. Log in as `natas0` (password `natas0`) and fetch the page:
   ```
   curl -u natas0:natas0 http://natas0.natas.labs.overthewire.org/
   ```
2. The visible page only says "You can find the password for the next level on this page." The answer is in the HTML source — an HTML comment:
   ```
   <!--The password for natas1 is scfWG6qNEIdzqVyfRwEGXyNUfFZkZeQ7 -->
   ```

## Result

Password for natas1: `scfWG6qNEIdzqVyfRwEGXyNUfFZkZeQ7` — verified by logging in as natas1 (HTTP 200).

## Practical Explanation

- **View source is step one:** anything the server sends to the browser is visible to the user, including HTML comments. Comments are not shown on the rendered page, but they are part of the response.
- **Secrets in comments:** developers leave credentials, internal notes and disabled code in comments. If it reaches the browser, it is public.

## Lessons Learned

- Always read the raw response (`curl` or View Source), not just the rendered page.
- The first level of every wargame teaches the habit that solves the rest: look at what the server actually sent.

## Mitigation

- Never put secrets, credentials or internal notes in HTML comments or client-side code.
- Treat everything sent to the browser as public; keep secrets server-side only.

# OverTheWire Natas — Level 4

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / HTTP Referer header check
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas4.natas.labs.overthewire.org/` (password from Level 3)

## Objective

Find the password for natas5. The page refuses access, saying authorised users should only come from `http://natas5.natas.labs.overthewire.org/`.

## Solution

1. Log in as `natas4` (password from Level 3) and fetch the page. It replies:
   ```
   Access disallowed. You are visiting from "" while authorized users should come only from "http://natas5.natas.labs.overthewire.org/"
   ```
2. The check is the HTTP `Referer` header — a header the client fully controls. Send the expected referer with curl:
   ```
   curl -u natas4:<password> -e "http://natas5.natas.labs.overthewire.org/" http://natas4.natas.labs.overthewire.org/
   ```
   Output:
   ```
   Access granted. The password for natas5 is e4z2Noy3oqwPJUWzJH0dseN67Cn1sy2M
   ```

## Result

Password for natas5: `e4z2Noy3oqwPJUWzJH0dseN67Cn1sy2M` — verified by logging in as natas5 (HTTP 200).

## Practical Explanation

- **The Referer header is client-supplied:** any request can claim to come from any page. It is a hint for analytics, never an access control.
- **"Only from this page" is unenforceable:** the server cannot verify where a request really came from; it can only read the header the client chose to send.

## Lessons Learned

- When a page complains about where you came from, set the Referer header (`curl -e`).
- Any header-based check (Referer, User-Agent) is trivially spoofed — treat them as untrusted input.

## Mitigation

- Never use the Referer header (or any client header) for authorisation.
- Protect pages with real server-side sessions and access checks.

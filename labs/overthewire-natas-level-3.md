# OverTheWire Natas — Level 3

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / robots.txt information disclosure
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas3.natas.labs.overthewire.org/` (password from Level 2)

## Objective

Find the password for natas4. The page says "There is nothing on this page" and the source hints that not even Google will find it this time.

## Solution

1. Log in as `natas3` (password from Level 2). The page and its comment give nothing away — the hint points at search engines, which follow `robots.txt`:
   ```
   curl -u natas3:<password> http://natas3.natas.labs.overthewire.org/robots.txt
   ```
   Output:
   ```
   User-agent: *
   Disallow: /s3cr3t/
   ```
2. The disallowed path is meant to be hidden from crawlers — but anyone can request it directly. List it:
   ```
   curl -u natas3:<password> http://natas3.natas.labs.overthewire.org/s3cr3t/
   ```
   Directory listing shows `users.txt`.
3. Read it:
   ```
   curl -u natas3:<password> http://natas3.natas.labs.overthewire.org/s3cr3t/users.txt
   ```
   Output: `natas4:JDrPnuZAKyl6MkiqQGFIddrqpvgOASth`.

## Result

Password for natas4: `JDrPnuZAKyl6MkiqQGFIddrqpvgOASth` — verified by logging in as natas4 (HTTP 200).

## Practical Explanation

- **robots.txt is a map, not a lock:** `Disallow` only asks well-behaved crawlers not to visit a path. It does not block anyone, and it advertises the hidden path to everyone who reads the file.
- **Hidden paths are still public:** a path that is not linked anywhere is still reachable if you know (or guess) its name.

## Lessons Learned

- Always read `/robots.txt` (and `/sitemap.xml`) — they list the site's hidden corners.
- A "secret" directory name is not access control.

## Mitigation

- Never list sensitive paths in robots.txt; use real authentication and authorisation instead.
- Keep sensitive files out of the web root entirely.

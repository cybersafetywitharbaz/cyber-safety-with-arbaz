# OverTheWire Natas — Level 15

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / blind SQL injection (boolean-based exfiltration)
**Difficulty:** Intermediate
**Solved:** 9 December 2026
**Connection:** `http://natas15.natas.labs.overthewire.org/` (password from Level 14)

## Objective

Find the password for natas16. The page only checks whether a username exists — it never prints query results.

## Solution

1. Log in as `natas15` (password from Level 14). The form posts `username`; the server answers only "This user exists." or "This user doesn't exist." The query is injectable:
   ```sql
   SELECT * FROM users WHERE username="<username>"
   ```
2. Turn the boolean answer into an oracle. This payload asks whether the first character of natas16's password has an ASCII code above a value:
   ```
   natas16" AND ASCII(SUBSTRING(password,1,1))>64 -- 
   ```
   "Exists" means true; "doesn't exist" means false.
3. Binary-search each of the 32 character positions over ASCII 48–122 (script `/tmp/natas/blind15.py`, ~6 requests per character, ~190 requests total). The full password was extracted character by character and the final value verified by login.

## Result

Password for natas16: `Xm6XEeRN3zsGjRDqBPmuqAVV65k7e3Gb` — verified by logging in as natas16 (HTTP 200).

## Practical Explanation

- **Blind SQL injection:** when no data is returned, a true/false signal (exists / doesn't exist) is enough. Each request answers one yes/no question, and binary search turns ~62 possibilities per character into ~6 requests.
- **SUBSTRING + ASCII is the ruler:** comparing one character's ASCII code at a time leaks the whole string without ever seeing it printed.

## Lessons Learned

- A "user exists" check is a boolean oracle — treat any true/false difference in a page as an exfiltration channel.
- Binary search beats trying every character: 6 requests per character instead of 62.
- Authentication must actually be sent: the first script run failed with 401 because the auth handler did not apply the credentials; a direct `Authorization: Basic` header fixed it.

## Mitigation

- Use prepared statements / parameterised queries so injection is impossible.
- Return generic responses and avoid user-enumeration oracles; rate-limit and log probing.

# OverTheWire Natas — Level 16

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / command injection with filter bypass via $() and grep oracle
**Difficulty:** Intermediate
**Solved:** 9 December 2026
**Connection:** `http://natas16.natas.labs.overthewire.org/` (password from Level 15)

## Objective

Find the password for natas17. Same word search as Levels 9–10, but now the filter blocks even more: `;`, `|`, `&`, backtick, `'` and `"`.

## Solution

1. Log in as `natas16` (password from Level 15). The source shows the filter and the command:
   ```php
   if (preg_match('/[;|&`\'"]/', $key)) {
       print "Input contains an illegal character!";
   } else {
       passthru("grep -i \"$key\" dictionary.txt");
   }
   ```
   The blocked characters are `; | & \` ' "` — but `$`, `(`, `)` and spaces are NOT blocked, so shell command substitution `$()` still works.
2. The oracle: inject `$(grep ^PREFIX[RANGE] /etc/natas_webpass/natas17)` as the needle. The inner grep runs first:
   - **If the pattern matches** (the next character is in the tested range), the inner grep outputs the natas17 password, which becomes the outer grep's pattern — it finds nothing in dictionary.txt, so the page is nearly empty.
   - **If it does not match**, the inner grep outputs nothing, the outer pattern is empty, and grep prints the **whole dictionary** (461 KB, containing "African").
   So "African" in the response means NO match; its absence means MATCH.
3. Binary-search each of the 32 character positions over `[0-9A-Za-z]` using a regex range (`^[prefix][lo-hi]`), ~6 requests per character (script `/tmp/natas/blind16.py`, ~190 requests, ~10 minutes). Progress was saved after every character so the run could resume after a runtime restart killed the first attempt.
4. Verified test of the oracle before the full run:
   - `$(grep ^ZZZ /etc/natas_webpass/natas17)` → 461,983 bytes, "African" present (no match).
   - `$(grep ^[0-9A-Za-z] /etc/natas_webpass/natas17)` → 1,105 bytes, "African" absent (match).

## Result

Password for natas17: `KLdAM3VZux8o6TbkbhuaG5KtYjI77tfx` — verified by logging in as natas17 (HTTP 200).

## Practical Explanation

- **Blocklists fail when the dangerous feature remains:** the filter blocked command separators but left `$()` — command substitution is just as powerful as `;`.
- **A size difference is an oracle:** even with no visible "yes/no", the difference between an empty result and a 461 KB dictionary dump answers one boolean question per request.
- **Regex ranges make binary search possible:** `^[prefix][A-M]` tests a whole half of the alphabet at once, so each character costs ~6 requests instead of 62.

## Lessons Learned

- When separators are blocked, check what is NOT blocked: `$()`, backticks, newlines, `<`, `>` (redirection) and globbing.
- Test the oracle with a known-true and a known-false case before running a full extraction.
- Save progress incrementally on long extractions — a restart (or a dropped connection) should cost minutes, not the whole run.

## Mitigation

- Never pass user input to a shell. Use language-native search instead of `passthru("grep ...")`.
- Blocklists of metacharacters are not a fix; the shell itself is the vulnerability. If a shell call is unavoidable, use `escapeshellarg()` and an allowlist.

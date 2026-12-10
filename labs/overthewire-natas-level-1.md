# OverTheWire Natas — Level 1

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / client-side restriction bypass
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas1.natas.labs.overthewire.org/` (password from Level 0)

## Objective

Find the password for natas2. The page disables right-click, so the usual "View Source" context menu is blocked.

## Solution

1. Log in as `natas1` (password from Level 0) and fetch the raw page with curl — the browser's right-click block is irrelevant to a direct request:
   ```
   curl -u natas1:<password> http://natas1.natas.labs.overthewire.org/
   ```
2. The HTML source contains the answer in a comment:
   ```
   <!--The password for natas2 is vsDOxoXyq3wckCP1ZmTZ71ngIA606odB -->
   ```

## Result

Password for natas2: `vsDOxoXyq3wckCP1ZmTZ71ngIA606odB` — verified by logging in as natas2 (HTTP 200).

## Practical Explanation

- **Client-side blocks are not security:** disabling right-click (or copy, or inspect) only affects the browser UI. The server still sends the full page, and any HTTP client can read it.
- **The password was again in a comment:** same lesson as Level 0, with a thin UI obstacle added.

## Lessons Learned

- When the browser is restricted, drop to curl — the restriction lives in JavaScript, not on the server.
- Keyboard shortcuts, View Source URLs and raw requests all bypass right-click blocks.

## Mitigation

- Never rely on JavaScript to hide information; anything sent to the client is visible.
- Keep secrets server-side; do not embed them in pages at all.

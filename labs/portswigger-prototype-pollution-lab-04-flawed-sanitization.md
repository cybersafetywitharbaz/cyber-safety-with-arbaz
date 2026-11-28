# Lab 4 — Client-side prototype pollution via flawed sanitization

- **Lab Name:** Client-side prototype pollution via flawed sanitization
- **Vulnerability Type:** Client-side Prototype Pollution → DOM XSS (sanitizer bypass)
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (browser) — crafted URL opened, alert dismissed, "Congratulations, you solved the lab!" banner verified
- **Instance:** https://0ae5000f048f70f0802a037d00df0000.web-security-academy.net/ (re-launched 28 Nov ~17:20 — original 17:00 instance dead: ERR_HTTP2_PROTOCOL_ERROR)

## Solution

The lab page loads `deparamSanitized.js`, which uses `sanitizeKey()` (from
`searchLoggerFiltered.js`) to strip dangerous property keys based on a
blocklist — but the filter is **not applied recursively**: it strips each
blocked key only once.

All direct vectors fail:

```
/?__proto__[foo]=bar
/?__proto__.foo=bar
/?constructor.prototype.foo=bar
```

Bypass — embed the blocked key inside itself so one strip leaves the
dangerous key behind:

```
/?__pro__proto__to__[transport_url]=data:,alert(1);
```

After one sanitization pass, `__pro__proto__to__` becomes `__proto__`, and
the polluted `transport_url` flows into the same `<script src>` gadget as
Lab 2 (`searchLogger.js` appends a script with `config.transport_url` as its
source). `alert(1)` fires and the lab is solved.

Full URL:

```
https://0ae5000f048f70f0802a037d00df0000.web-security-academy.net/?__pro__proto__to__[transport_url]=data:,alert(1);
```

**Solved 28 Nov 2026 ~17:20–17:27 via browser:** the 17:00 instance was dead, so a fresh instance was launched; the same payload was opened in the browser, the alert was dismissed, and the "Congratulations, you solved the lab!" banner was verified on re-observation.

## Why curl cannot solve this lab

This lab's official solution triggers `alert()` in the **attacker's own
browser** — there is no victim bot and no exploit server for this instance.
Verified 28 Nov 2026:

- The instance home page HTML contains no `exploit-server.net` link.
- The lab banner is pushed over the `/academyLabHeader` websocket, but the
  server only ever replies `PONG` to `PING` — it never pushes a banner
  containing an exploit-server link (checked with and without session
  cookies).
- The lab description's own solution is a manual in-browser step, with no
  "deliver to victim" stage.

A browser task that simply navigates to the crafted URL above (and accepts /
dismisses the alert) will solve it; verify with the "Congratulations, you
solved the lab!" banner afterwards.

## Practical Explanation

A blocklist sanitizer that removes a dangerous substring once can be beaten
by nesting the blocked string inside itself (`__pro__proto__to__` →
`__proto__` after one removal). The same trick works for `constructor` →
`constconstructorructor` and `prototype` → `protoprototypetype`. Sanitizers
must either loop until no more matches remain, or (better) reject/allowlist
keys instead of stripping substrings.

## Lessons Learned

- Single-pass string stripping is not a sanitizer — always re-scan after
  each replacement, or use an allowlist.
- Prototype pollution defenses must block `__proto__`, `constructor` and
  `prototype` in every notation, at every nesting level.
- Some Academy labs are self-triggered (attacker's browser) rather than
  victim-triggered; curl alone cannot execute JavaScript, so those need a
  browser.

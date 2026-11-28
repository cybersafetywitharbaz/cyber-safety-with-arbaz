# Lab 2 — DOM XSS via client-side prototype pollution

- **Lab Name:** DOM XSS via client-side prototype pollution
- **Vulnerability Type:** Client-side Prototype Pollution → DOM XSS
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (browser) — crafted URL opened, alert dismissed, "Congratulations, you solved the lab!" banner verified
- **Instance:** https://0a0f0063044c5a4780e8f35a00d00002.web-security-academy.net/ (re-launched 28 Nov ~17:20 — original 17:00 instance dead: ERR_HTTP2_PROTOCOL_ERROR)

## Solution

The lab page loads `searchLogger.js`. It builds a `config` object from the
query string with a `deparam()` parser that merges keys into the object —
including `__proto__` keys, so the query string can pollute `Object.prototype`.

The gadget is `config.transport_url`: if present, its value is used as the
`src` of a dynamically created `<script>` element. No `transport_url` is
defined by default, so polluting it controls the script source.

Payload — load this URL in a real browser:

```
/?__proto__[transport_url]=data:,alert(1);
```

Full URL:

```
https://0a0f0063044c5a4780e8f35a00d00002.web-security-academy.net/?__proto__[transport_url]=data:,alert(1);
```

`alert(1)` fires and the lab is solved.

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

Any code that merges attacker-controlled keys into a plain object without
blocking `__proto__` can pollute `Object.prototype`. Every object created
afterwards inherits the polluted property. Here the polluted `transport_url`
flows into a `<script src>` sink, and a `data:` URL makes the sink execute
arbitrary JavaScript without an external host.

## Lessons Learned

- Never merge untrusted keys into objects with a recursive merge that
  follows `__proto__` — use `Object.create(null)`, a key allowlist, or
  `JSON.parse` with a reviver that drops `__proto__`.
- A `data:` URL is a full XSS primitive wherever attacker input reaches a
  script `src`.
- Some Academy labs are self-triggered (attacker's browser) rather than
  victim-triggered; curl alone cannot execute JavaScript, so those need a
  browser.

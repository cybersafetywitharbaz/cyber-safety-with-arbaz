# Lab 1 — Client-side prototype pollution via browser APIs

- **Lab Name:** Client-side prototype pollution via browser APIs
- **Vulnerability Type:** Client-side Prototype Pollution → DOM XSS
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (browser) — crafted URL opened, alert dismissed, "Congratulations, you solved the lab!" banner verified
- **Instance:** https://0af3005203d7266583911e98008100c3.web-security-academy.net/ (re-launched 28 Nov ~17:20 — original 17:00 instance dead: ERR_HTTP2_PROTOCOL_ERROR)

## Solution

The lab page loads `searchLoggerConfigurable.js`. It builds a `config` object from
the query string with a `deparam()` parser that merges keys into the object —
including `__proto__` keys, so the query string can pollute `Object.prototype`.

The gadget is `config.transport_url`: if present, its value is used as the
`src` of a dynamically created `<script>` element. The code tries to protect
it with:

```js
Object.defineProperty(config, 'transport_url', {configurable: false, writable: false});
```

but the descriptor defines **no `value`**. The property therefore reads its
value through the prototype chain, and polluting `Object.prototype.value`
controls it.

Payload — load this URL in a real browser:

```
/?__proto__[value]=data:,alert(1);
```

Full URL:

```
https://0af3005203d7266583911e98008100c3.web-security-academy.net/?__proto__[value]=data:,alert(1);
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

`Object.defineProperty()` without a `value` in the descriptor does not make a
property "empty and safe" — if the property has no own value, reads fall
through to the prototype. Pollution of `Object.prototype.value` therefore
supplies the missing value. The `data:` URL turns the script `src` sink into
arbitrary JavaScript execution without needing an external host.

## Lessons Learned

- `defineProperty` with `{writable: false, configurable: false}` and no
  `value` is not a protection — always set an explicit value.
- Prototype pollution sources include any query-string parser that merges
  keys recursively (`deparam`, `qs`, jQuery `parseParams`).
- Some Academy labs are self-triggered (attacker's browser) rather than
  victim-triggered; curl alone cannot execute JavaScript, so those need a
  browser.

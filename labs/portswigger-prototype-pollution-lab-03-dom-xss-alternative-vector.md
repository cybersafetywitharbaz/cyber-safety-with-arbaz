# Lab 3 — DOM XSS via an alternative prototype pollution vector

- **Lab Name:** DOM XSS via an alternative prototype pollution vector
- **Vulnerability Type:** Client-side Prototype Pollution → DOM XSS (`eval` sink)
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (browser) — crafted URL opened, alert dismissed, "Congratulations, you solved the lab!" banner verified
- **Instance:** https://0a8a00080328a6fe80da129d003f0012.web-security-academy.net/ (re-launched 28 Nov ~17:20 — original 17:00 instance dead: HTTP 504)

## Solution

The lab page loads `searchLoggerAlternative.js`. It builds a `manager` object
from the query string. The bracket-notation vector is blocked
(`/?__proto__[foo]=bar` does not pollute), but **dot notation works**:

```
/?__proto__.foo=bar
```

The gadget is an `eval()` sink:

```js
let a = manager.sequence || 1;
manager.sequence = a + 1;
eval('if(manager && manager.sequence){ manager.macro(' + manager.sequence + ') }');
```

`manager.sequence` is not defined by default, so polluting it controls the
string passed to `eval()`. Note the code appends `1` to the value, so the
payload must end with an operator to keep the expression valid:

Payload — load this URL in a real browser (on a FRESH instance, see below):

```
/?__proto__.sequence=alert(1)-
```

This evaluates as `manager.macro(alert(1)-1)` — `alert(1)` executes as the
argument is evaluated. `alert(1)` fires and the lab is solved.

**Solved 28 Nov 2026 ~17:20–17:27 via browser:** the 17:00 instance was dead, so a fresh instance was launched; the same payload was opened in the browser, the alert was dismissed, and the "Congratulations, you solved the lab!" banner was verified on re-observation.

## Why curl cannot solve this lab

1. **The instance is dead.** It returned HTTP 504 (Gateway Timeout) on every
   check from 17:02 onwards (HTTP and websocket). It needs a fresh launch
   before any solve attempt.
2. **It is a self-trigger lab.** Like Labs 1, 2 and 4, the official solution
   triggers `alert()` in the **attacker's own browser** — there is no victim
   bot and no exploit server for this instance (no `exploit-server.net` link
   in the instance HTML; the `/academyLabHeader` websocket only ever replies
   `PONG`).

A browser task should re-launch this lab, then navigate to the crafted URL
above (with the NEW instance ID) and accept/dismiss the alert; verify with
the "Congratulations, you solved the lab!" banner afterwards.

## Practical Explanation

Blocking `__proto__` in one syntax is not enough: parsers that accept both
bracket (`__proto__[x]`) and dot (`__proto__.x`) notation must block both.
An `eval()` sink turns any polluted property that flows into it into
arbitrary code execution — and a trailing operator (`-`) defeats naive
string concatenation around the injected value.

## Lessons Learned

- Filters must cover every property-access syntax the parser supports
  (bracket and dot notation, `constructor.prototype`, nested keys).
- Never pass attacker-influenced data to `eval()` — not even indirectly
  through an object property.
- When a value is concatenated with a constant (`a + 1`), an operator at the
  end of the payload (`-`, `,`, `||`) keeps the resulting expression valid.
- Instances die (504/edge outage): if an instance stops responding, re-launch
  before assuming the payload is wrong.

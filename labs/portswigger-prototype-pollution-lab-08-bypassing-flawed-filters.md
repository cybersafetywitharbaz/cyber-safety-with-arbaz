# Lab 8 — Bypassing flawed input filters for server-side prototype pollution

- **Lab Name:** Bypassing flawed input filters for server-side prototype pollution
- **Vulnerability Type:** Server-side Prototype Pollution → Privilege Escalation (filter bypass)
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner-verified)
- **Instance:** https://0ab7003b04d906158039268300a1004d.web-security-academy.net/

## Solution

Log in as `wiener:peter` (JSON body — see Lab 6: form-encoded login 500s).

This lab filters the `__proto__` key, so the Lab 6 payload does nothing:

```json
{"__proto__": {"json spaces": 10}}
```

→ response unchanged. Bypass it with the equivalent `constructor.prototype`
path, which the filter does not block:

```json
{"constructor": {"prototype": {"json spaces": 10}}}
```

The response JSON is now indented with 10 spaces — the polluted
`json spaces` property is inherited by the response serializer, confirming
pollution. Then escalate with the same path:

```json
{"constructor": {"prototype": {"isAdmin": true}}}
```

Response:

```json
{
          "username": "wiener",
          ...
          "isAdmin": true,
          "json spaces": 10
}
```

Refresh `/my-account` — an admin-panel link appears. Go to `/admin` and
delete **carlos**. The "Congratulations, you solved the lab!" banner appears.

## Practical Explanation

`obj["__proto__"]` and `obj["constructor"]["prototype"]` reach the same
object (`Object.prototype`). A filter that blocks only the `__proto__`
spelling leaves the `constructor.prototype` spelling open. The
`json spaces` trick is a clean canary: the JSON serializer reads the
property from the prototype, so the response indentation itself proves
pollution without needing any reflected user data.

## Lessons Learned

- Blocklists on `__proto__` alone are not a fix — `constructor.prototype`
  is the same destination by another name.
- A visible side effect (response indentation) makes a reliable pollution
  oracle even when no property is reflected.
- Always verify a filter bypass with a harmless canary (`json spaces`)
  before sending the real exploit (`isAdmin`).

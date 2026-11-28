# Lab 5 — Client-side prototype pollution in third-party libraries

- **Lab Name:** Client-side prototype pollution in third-party libraries
- **Vulnerability Type:** Client-side Prototype Pollution → DOM XSS (`setTimeout` sink)
- **Difficulty:** Practitioner
- **Status:** SOLVED 29 Nov 2026 (banner verified on a fresh anonymous GET /) — see "SOLVED on retry (fresh instance)" below.
- **Instance:** https://0a1a00bf03a64148819511cd0036001f.web-security-academy.net/ (fresh instance launched 29 Nov 02:46; original instance https://0a6000a9039e8ed4812ab18700d30000.web-security-academy.net/ from 28 Nov)
- **Exploit server:** https://exploit-0a77001603ed41b7815110f8014700c0.exploit-server.net

## Solution

Unlike Labs 1–4, this lab DOES have an exploit server (its link is in the
instance home page HTML). The pollution source is the **URL fragment**: a
third-party library parses `location.hash` and merges it into an object,
including `__proto__` keys.

The gadget is `hitCallback`, which flows into a `setTimeout()` sink. The
official exploit navigates the victim to the lab home with a polluted hash:

```html
<script>
location="https://0a6000a9039e8ed4812ab18700d30000.web-security-academy.net/#__proto__[hitCallback]=alert(document.cookie)";
</script>
```

Note from the published write-up: plain brackets fired the alert in a
self-test but did NOT solve on delivery — the bracketed payload must be
URL-encoded for delivery:

```
https://0a6000a9039e8ed4812ab18700d30000.web-security-academy.net/#%5B__proto__%5D%5BhitCallback%5D=alert(1)
```

## What was tried

1. **Attempt 1 (print()):** exploit stored (200), delivered (200). The
   exploit-server access log confirms the victim visited `/exploit/` at
   12:06:50 UTC — but the lab stayed unsolved after 150 s of polling.
   Payload used: `#%5B__proto__%5D%5BhitCallback%5D=print()`.
2. **Attempt 2 (alert(1)):** exploit re-stored with
   `#%5B__proto__%5D%5BhitCallback%5D=alert(1)`, delivered (200) — but the
   access log shows NO second victim visit and no `/deliver-to-victim`
   entry for the second deliver. The victim only ever visited once.
3. **Attempt 3 (alert(1), same instance):** 28 Nov ~17:31 PKT — exploit
   re-stored with `#%5B__proto__%5D%5BhitCallback%5D=alert(1)`, delivered
   (200). 150 s polling: not solved. Access-log check after the run: NO
   new victim visit — the log still shows only the single `(Victim)` GET
   at 12:06:50 UTC (attempt 1). The deliver itself returned 200 with a
   `/deliver-to-victim` 302 in the log, but the victim never came back.

## SOLVED on retry (fresh instance, 29 Nov 2026)

The official payload was used **verbatim** as the FIRST deliver on the genuinely fresh instance — plain brackets, `alert(document.cookie)`, parens `%28`/`%29`:

```html
<script>
location="https://0a1a00bf03a64148819511cd0036001f.web-security-academy.net/#__proto__[hitCallback]=alert%28document.cookie%29"
</script>
```

Stored raw (200), delivered (200), **banner flipped after ~10 s** and re-verified with a fresh anonymous `GET /` ("Congratulations, you solved the lab!"). Script: `/tmp/pp5_retry.py`.

**Correction to the earlier diagnosis:** the "brackets must be URL-encoded" claim (from a published write-up) was WRONG — plain brackets were never actually tested on delivery (attempts 1–3 all used encoded brackets). The official solution verbatim works on the first deliver. The earlier failures were: attempt 1 used `print()` (not the detection trigger) and attempts 2–3 never brought the victim back because the victim visits only once per exploit server.

## Diagnosis (28 Nov attempts — superseded by the solve above)

Two open questions, either of which could explain the failure:

- **Detection:** the victim bot's solve detection may key on `alert()`,
  not `print()` (the DOM labs use `print()`, but this lab's official
  solution uses `alert()`). Attempt 1 used `print()` — the victim visited
  but nothing was detected.
- **Delivery:** the second deliver (with the `alert(1)` payload) never
  brought the victim back — only one victim visit exists in the log. The
  victim bot may visit only once per exploit server, or the second deliver
  silently failed to trigger it.

Next step (DEFERRED): a GENUINELY fresh instance is needed — the browser
re-launch on 28 Nov ~17:20 returned this same instance/exploit server, so
"first deliver" was never achievable here. Attempt 3 (28 Nov ~17:31, same
instance, alert(1)) also failed: store + deliver 200, but the access log
shows no new victim visit — the victim appears to visit only once per
exploit server. On a fresh instance, deliver the `alert(1)` (URL-encoded
brackets) payload as the FIRST deliver and watch the access log for the
victim visit + the banner.

## Practical Explanation

Third-party libraries that parse the URL fragment (or query string) into
objects are a classic prototype pollution source. Any gadget property that
reaches a sink — here `hitCallback` into `setTimeout()` — turns pollution
into code execution. The fragment (`#...`) never leaves the browser, so the
attack must be delivered by navigating the victim to the crafted URL.

## Lessons Learned

- Hash-fragment parsers are pollution sources too — not just query strings.
- `setTimeout(string)` is an `eval()`-equivalent sink; any polluted
  property flowing into it is RCE in the page.
- When a delivered exploit fails, check the exploit-server access log
  first: it tells you whether the victim visited at all, which separates
  delivery failures from payload failures.

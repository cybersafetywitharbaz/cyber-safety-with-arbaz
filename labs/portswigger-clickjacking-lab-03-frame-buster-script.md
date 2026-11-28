# PortSwigger Lab — Clickjacking With a Frame Buster Script

**Lab:** Clickjacking with a frame buster script
**Category:** Clickjacking
**Difficulty:** APPRENTICE
**Lab page:** https://portswigger.net/web-security/clickjacking/lab-frame-buster-script
**Instance:** https://0a17006003eea8e28394329700fc0010.web-security-academy.net/
**Solved:** 28 November 2026 — the victim's (carlos's) email was changed to `pwned@web-security-academy.net`; verified "Congratulations, you solved the lab!" banner on the instance home page.

## Vulnerability Type
Clickjacking (UI redressing) with a frame-buster bypass — the account page tries to defend itself with a frame-buster script (`if (top != self) { document.body.innerHTML = '...'; }` on DOMContentLoaded), but the attacker frames it with an iframe `sandbox` attribute that blocks scripts, so the frame buster never runs.

## Objective
Frame the account page (email prefilled to `pwned@web-security-academy.net` via the `?email=` URL parameter) and fool the victim into clicking the "Update email" button via a "Click me" decoy.

## Solution
1. Logged in as `wiener:peter` and confirmed `/my-account?email=pwned@web-security-academy.net` prefills the email input, and that the page carries an inline frame-buster script that replaces the page body when framed.
2. Stored this exploit HTML on the lab's exploit server (exploit-0ae6000f0388a8a983bc318f01390072):
   `<style>iframe { position:relative; width:500px; height:700px; opacity:0.0001; z-index:2; } div { position:absolute; z-index:1; }</style><div style="top:490px; left:55px;">Click me</div><iframe src="https://<instance>/my-account?email=pwned@web-security-academy.net" sandbox="allow-forms"></iframe>`
   The `sandbox="allow-forms"` attribute lets the form submit but blocks scripts (no `allow-scripts`, no `allow-top-navigation`), so the frame-buster script cannot execute and the page stays framed. The victim's own session supplies the CSRF token when the real "Update email" button is clicked.
3. Clicked "Deliver exploit to victim". The victim bot visited the exploit page, clicked the decoy, and the email was changed. The home page banner confirmed the lab solved.
4. Decoy placement took five tries — (425,55), (375,55), (460,55) and (340,55) all missed; (490,55) hit the "Update email" button. The button sits lower on the page than the layout first suggested.

## Practical Explanation
A frame-buster script is JavaScript, so it only works if the framed page is allowed to run scripts. The HTML `sandbox` attribute lets the attacker choose exactly which capabilities the framed page gets: `allow-forms` alone permits form submission while keeping scripts disabled, which silently defeats the buster. The reliable fix is not a script but a header the attacker cannot switch off: `X-Frame-Options: DENY` (or `SAMEORIGIN`), or `Content-Security-Policy: frame-ancestors 'none'`.

## Lessons Learned
- Frame-buster scripts are a weak defence: any attacker can frame the page in a sandboxed iframe that blocks scripts.
- `sandbox="allow-forms"` is the classic bypass — it keeps the one capability the attack needs (form submission) and drops the one the defence needs (script execution).
- Decoy positioning is trial and error: the "Update email" button on this page is at about y=490, not y=375–425 as first guessed — a miss of 50 px is enough to fail.
- Always verify with the "Congratulations, you solved the lab!" banner, not just with the request succeeding.

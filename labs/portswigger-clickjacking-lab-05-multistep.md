# PortSwigger Lab — Multistep Clickjacking

**Lab:** Multistep clickjacking
**Category:** Clickjacking
**Difficulty:** PRACTITIONER
**Lab page:** https://portswigger.net/web-security/clickjacking/lab-multistep
**Instance:** https://0aa900570349d6c881748e4f00d10076.web-security-academy.net/
**Solved:** 28 November 2026 — the victim's (carlos's) account was deleted through the two-step confirmation flow; verified "Congratulations, you solved the lab!" banner on the instance home page.

## Vulnerability Type
Multistep clickjacking (UI redressing across a confirmation dialog) — the account page can be framed, and deleting an account takes two clicks: the "Delete account" button, then a "Yes" button on a confirmation page. Both pages can be framed, so one attacker page with two decoys ("Click me first" / "Click me next") can trick the victim into performing both steps.

## Objective
Trick the victim into clicking the delete-account button and then the confirmation dialog, deleting their own account.

## Solution
1. Logged in as `wiener:peter` and mapped the flow: `POST /my-account/delete` (with the session CSRF token) loads an "Are you sure?" confirmation page with a form containing a hidden `csrf` field, a hidden `confirmed=true` field, a "No, take me back" link and a "Yes" submit button. A second POST with `confirmed=true` deletes the account. The victim's own session supplies the CSRF token at both steps.
2. Stored this exploit HTML on the lab's exploit server (exploit-0aa800730337d6bb81388da1016700b4):
   `<style>iframe { position:relative; width:500px; height:700px; opacity:0.0001; z-index:2; } div { position:absolute; z-index:1; }</style>` plus a transparent iframe of `/my-account` and **ten** decoys: five "Click me first" at `left:55px` with tops 500, 520, 540, 560, 580 (over the Delete button), followed by five "Click me next" at `left:165px` with tops 250, 270, 290, 310, 330 (over the confirmation page's "Yes" button).
   The near-transparent iframe sits over the decoys, so the victim's clicks land on the real buttons underneath.
3. Clicked "Deliver exploit to victim". The victim bot visited the exploit page, clicked the "Click me first" decoys — one landed on the real Delete button and the iframe navigated to the confirmation page — then clicked the "Click me next" decoys — one landed on the real "Yes" button and the account was deleted. The home page banner confirmed the lab solved.
4. Six single-pair guesses had failed (first click always at (550,55); second clicks at (280,170), (270,165), (300,175), (260,180), (290,160) and similar) — the first click itself was missing because this lab's shorter page title makes its banner shorter, so its Delete button sits higher than the (550,55) position that solved Lab 1. The sweep fixed both unknowns at once: the first-click row (500–580) covers the Delete button, and the second-click row (250–330) covers the "Yes" button.

## Practical Explanation
A confirmation dialog is a speed bump, not a defence, when both pages can be framed: the attacker just adds a second decoy for the second click, and the victim's own clicks carry the victim's own CSRF tokens through both steps. The fix is frame protection (`X-Frame-Options: DENY` or `Content-Security-Policy: frame-ancestors 'none'`) on every page in the flow, including the confirmation page; for destructive actions, also require the user to re-enter their password.

## Lessons Learned
- Confirmation dialogs do not stop clickjacking — if the confirmation page can be framed too, the attacker simply frames both steps.
- The same button can sit at a different height on different labs: the banner height depends on the page title's wrapping, so a position that solved one lab can miss by 30 px on another. A sweep of decoys covers that shift.
- The victim bot clicks every matching decoy in DOM order, so the first-step decoys must come before the second-step decoys in the HTML — the bot clicks them in the order they appear.
- Always verify with the "Congratulations, you solved the lab!" banner, not just with the request succeeding.

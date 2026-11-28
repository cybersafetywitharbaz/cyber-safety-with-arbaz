# PortSwigger Lab — Clickjacking With Form Input Data Prefilled From a URL Parameter

**Lab:** Clickjacking with form input data prefilled from a URL parameter
**Category:** Clickjacking
**Difficulty:** APPRENTICE
**Lab page:** https://portswigger.net/web-security/clickjacking/lab-form-input-data-prefilled-from-url-parameter
**Instance:** https://0a87009104b7a99a8133759600990032.web-security-academy.net/
**Solved:** 28 November 2026 — the victim's (carlos's) email was changed to the attacker's address; verified "Congratulations, you solved the lab!" banner on the instance home page.

## Vulnerability Type
Clickjacking (UI redressing) with URL-parameter prefill — the account page can be framed by another site, and the email-change form accepts its initial value from a URL parameter (`/my-account?email=...`), so an attacker page can prefill the victim's own email field with an attacker-controlled address and then trick the victim into clicking the real "Update email" button underneath a decoy.

## Objective
Trick the victim into updating their email address to `pwned@web-security-academy.net` by framing the account page under "Click me" decoys.

## Solution
1. Logged in as `wiener:peter` and confirmed `/my-account` has a change-email form (`POST /my-account/change-email`, button "Update email"). Loading `/my-account?email=pwned@web-security-academy.net` prefills the email input with that address (verified in the raw HTML — the input's `value` attribute contains the supplied address).
2. Stored this exploit HTML on the lab's exploit server (exploit-0ad900a604cda95e81bc743101900057):
   `<style>iframe { position:relative; width:500px; height:700px; opacity:0.0001; z-index:2; } div { position:absolute; z-index:1; }</style>` plus a transparent iframe of `/my-account?email=pwned@web-security-academy.net` and **six** "Click me" decoys at `left:55px` with tops 480, 500, 520, 540, 560, 580.
   The near-transparent iframe sits over the decoys, so the victim's clicks land on the real "Update email" button underneath.
3. Clicked "Deliver exploit to victim". The victim bot visited the exploit page and clicked the decoys; one click landed on the real button and the email was changed. The home page banner confirmed the lab solved.
4. Single-position guesses had failed at (340,55), (375,55), (425,55), (460,55), (490,55), (550,55) and (570,55) — the button's true position fell between the guesses. The sweep worked because the victim bot clicks **every** matching decoy in DOM order, so a row of decoys spaced 20 px apart guarantees one lands on the button. (The identical page in Lab 3 solved at a single decoy position of (490,55); Lab 2's button sits at a slightly different height because its longer page title wraps differently in the banner.)

## Practical Explanation
Framing a page is only half of clickjacking — the attacker also needs the framed form to contain attacker-chosen data. Here the application hands that over for free: it trusts a URL parameter to prefill a sensitive field. The victim's own click then submits their own session's CSRF token with the attacker's email, so the change is fully authenticated. The fix is frame protection (`X-Frame-Options: DENY` or `Content-Security-Policy: frame-ancestors 'none'`) plus never prefilling sensitive fields from URL parameters; an email change should also require the user to re-enter their password or confirm via a link sent to the new address.

## Lessons Learned
- A URL parameter that prefills a form field is attacker-controlled input — treat it like any other untrusted input.
- The click lands at the centre of the decoy element, so a single decoy has to match the button's position within ~20 px; when the exact position is unknown, a sweep of decoys at small spacing is far more reliable than guessing one position at a time.
- The victim bot clicks every "Click me" element it finds, in DOM order — multiple decoys in one exploit page are all clicked.
- Always verify with the "Congratulations, you solved the lab!" banner, not just with the request succeeding.

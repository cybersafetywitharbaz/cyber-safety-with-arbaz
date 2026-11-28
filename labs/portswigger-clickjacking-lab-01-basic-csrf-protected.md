# PortSwigger Lab — Basic Clickjacking With CSRF Token Protection

**Lab:** Basic clickjacking with CSRF token protection
**Category:** Clickjacking
**Difficulty:** APPRENTICE
**Lab page:** https://portswigger.net/web-security/clickjacking/lab-basic-csrf-protected
**Instance:** https://0a970063039da2d6832f82d00093003a.web-security-academy.net/
**Solved:** 28 November 2026 — the victim's (carlos's) account was deleted; verified "Congratulations, you solved the lab!" banner on the instance home page.

## Vulnerability Type
Clickjacking (UI redressing) — the account page can be framed by another site, and the delete-account form has no frame protection, so an attacker page can overlay a decoy on top of the real "Delete account" button and trick the victim into clicking it. The CSRF token does not help here: the victim's own browser submits the form from their own session, token included.

## Objective
Trick the victim into deleting their own account by framing the account page under a "Click me" decoy.

## Solution
1. Logged in as `wiener:peter` and confirmed `/my-account` has a delete form (`POST /my-account/delete`, button "Delete account") protected only by the session CSRF token — which the victim's own browser supplies when the real button is clicked.
2. Stored this exploit HTML on the lab's exploit server (exploit-0a9300090321a2a383dd81d1013500be):
   `<style>iframe { position:relative; width:500px; height:700px; opacity:0.0001; z-index:2; } div { position:absolute; z-index:1; }</style><div style="top:550px; left:55px;">Click me</div><iframe src="https://<instance>/my-account"></iframe>`
   The near-transparent iframe sits over the decoy text, so the victim's click on "Click me" lands on the real "Delete account" button underneath.
3. Clicked "Deliver exploit to victim". The victim bot visited the exploit page, clicked the decoy, and the account was deleted. The home page banner confirmed the lab solved.
4. First attempt with the decoy at (500,55) missed the button; moving it to (550,55) hit it — the delete button sits lower on the page than first estimated.

## Practical Explanation
A CSRF token only proves the request came from the victim's browser — it cannot tell whether the victim meant to click. Clickjacking bypasses that entirely by making the victim click the real button while thinking they clicked something else. The fix is frame protection: an `X-Frame-Options: DENY` (or `SAMEORIGIN`) header, or a `Content-Security-Policy: frame-ancestors 'none'` header, so the page cannot be framed at all.

## Lessons Learned
- Clickjacking defeats CSRF tokens because the request is genuinely made by the victim, in their own session.
- The decoy must sit exactly over the target button: the click lands at the centre of the decoy element, so the decoy's (top, left) has to match the button's position inside the iframe — a miss of 50 px is enough to fail.
- Always verify with the "Congratulations, you solved the lab!" banner, not just with the request succeeding.

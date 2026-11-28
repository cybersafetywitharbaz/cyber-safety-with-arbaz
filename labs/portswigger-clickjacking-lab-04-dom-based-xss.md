# PortSwigger Lab — Exploiting Clickjacking Vulnerability to Trigger DOM-Based XSS

**Lab:** Exploiting clickjacking vulnerability to trigger DOM-based XSS
**Category:** Clickjacking
**Difficulty:** PRACTITIONER
**Lab page:** https://portswigger.net/web-security/clickjacking/lab-clickjacking-vulnerability-dom-based-xss
**Instance:** https://0a25006d045290c380f21cf700e5009c.web-security-academy.net/
**Solved:** 28 November 2026 — the victim's browser called `print()` after submitting the feedback form; verified "Congratulations, you solved the lab!" banner on the instance home page.

## Vulnerability Type
Clickjacking chained with DOM-based XSS — the feedback page can be framed by another site, all of its fields accept values from URL parameters, and the form's submit handler writes the `name` field into the page with `innerHTML`, so a prefilled `<img src=x onerror=print()>` payload executes when the victim is tricked into submitting the form.

## Objective
Frame the feedback form with a DOM-XSS payload prefilled via a URL parameter, and trick the victim into submitting it so that `print()` is called.

## Solution
1. Recon of the live instance: there is no login (`/login` is 404). The feedback form lives at `/feedback` with fields `name`, `email`, `subject`, `message` and a "Submit feedback" button; **all four fields prefill from URL parameters** (verified — the supplied values appear in each input's `value` attribute).
2. The DOM-XSS sink is `/resources/js/submitFeedback.js`: on submit it calls `displayFeedbackMessage(name)`, which writes `"Thank you for submitting feedback, " + name + "!"` into `#feedbackResult` via `innerHTML`. The payload is HTML-encoded inside the input's `value` attribute (`&lt;img...&gt;`), but the DOM `value` is decoded, so the submitted value is the raw `<img src=x onerror=print()>` and `print()` fires when the message is displayed.
3. Stored this exploit HTML on the lab's exploit server (exploit-0a9e003c047690b3805b1b42019b0068):
   `<style>iframe { position:relative; width:500px; height:1100px; opacity:0.0001; z-index:2; } div { position:absolute; z-index:1; }</style>` plus a transparent iframe of `/feedback?name=%3Cimg%20src%3Dx%20onerror%3Dprint%28%29%3E&email=a@b.com&subject=test&message=test` and **eleven** "Click me" decoys at `left:55px` with tops 600, 640, 680, 720, 760, 800, 840, 880, 920, 960, 1000.
   The near-transparent iframe sits over the decoys, so the victim's clicks land on the real "Submit feedback" button underneath.
4. Clicked "Deliver exploit to victim". The victim bot visited the exploit page and clicked the decoys; one click landed on the real submit button, the form submitted with the prefilled payload, `print()` fired, and the home page banner confirmed the lab solved.
5. Single-position guesses had failed at (640,55), (680,55), (730,55), (780,55) and (820,55) — the long feedback form (a 12-row message textarea) puts the submit button far down the page, and CSS arithmetic alone could not pin it within 20 px. The sweep worked because the victim bot clicks every matching decoy, so decoys spaced 20 px apart from 600 to 1000 guarantee a hit. (One stored exploit briefly read back HTML-escaped from the exploit server, but re-storing the identical body returned raw HTML — the escaping was transient, not caused by the payload content; tests with the payload alone, with `alert(1)` instead of `print()`, and with a standalone `<img onerror>` all stored raw.)

## Practical Explanation
This lab chains two weaknesses: a form that trusts URL parameters to prefill its fields, and a submit handler that inserts user input into the page with `innerHTML` instead of `textContent`. Either weakness alone is bad; together, an attacker needs only one click from the victim to get script execution in the victim's session. Clickjacking supplies that click by framing the form under a decoy. The fixes: frame protection (`X-Frame-Options: DENY` / `frame-ancestors 'none'`), never use `innerHTML` with user data (use `textContent` or proper encoding), and do not prefill form fields from URL parameters.

## Lessons Learned
- `innerHTML` with user-controlled data is an XSS sink even when the data first passes through an HTML-encoded attribute — the DOM decodes the attribute value before the script reads it.
- When a target button sits far down a long page, do not trust CSS arithmetic to find it: a sweep of decoys at 20 px spacing covers the uncertainty.
- A single odd reading from a server (here, one HTML-escaped exploit read-back) is not proof of a filter — re-test the identical input before redesigning the exploit around it.
- Always verify with the "Congratulations, you solved the lab!" banner, not just with the request succeeding.

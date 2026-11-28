# DOM XSS using web messages

- **Lab Name:** DOM XSS using web messages
- **Vulnerability Type:** DOM-based Cross-Site Scripting (XSS) via `postMessage`
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified, ~10 s after delivery)
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 1)

## Solution

The lab home page listens for `postMessage` events and writes the message
data straight into the page with `innerHTML`:

```js
window.addEventListener('message', function(e) {
    document.getElementById('ads').innerHTML = e.data;
});
```

There is no origin check and no sanitisation, so any page that can frame
the lab page can inject arbitrary HTML. The exploit, stored on the lab's
own exploit server and delivered to the victim, frames the lab page and
posts an image tag whose error handler calls `print()`:

```html
<iframe src="https://<lab-id>.web-security-academy.net/"
    onload="this.contentWindow.postMessage('<img src=x onerror=print()>','*')"></iframe>
```

The victim's browser loads the exploit page, the iframe loads the lab
page, the message is posted, `e.data` is written into `#ads`, the broken
image fires `onerror`, and `print()` is called. The lab banner
"Congratulations, you solved the lab!" appeared on the home page.

## Practical Explanation

`postMessage` is a legitimate way for pages to talk to each other, but a
listener that trusts every message and drops the data into the DOM with
`innerHTML` is an XSS sink. The fix is to check `event.origin` against an
allow-list and to treat message data as text (or sanitise it) instead of
inserting it as HTML. Any `innerHTML` assignment fed by data the attacker
controls — URL, message, storage, cookie — is the same bug in a different
coat.

## Lessons Learned

- `innerHTML = e.data` with no origin check is a textbook DOM XSS sink.
- The victim only needs to visit the exploit page; the iframe +
  `postMessage` does the rest — no click is required.
- `onerror` on a broken `<img>` is a reliable way to execute JavaScript
  from injected HTML when `<script>` tags are not an option.

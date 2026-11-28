# DOM XSS using web messages and a JavaScript URL

- **Lab Name:** DOM XSS using web messages and a JavaScript URL
- **Vulnerability Type:** DOM-based Cross-Site Scripting (XSS) via `postMessage` + `javascript:` URL
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified, ~10 s after delivery)
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 2)

## Solution

The lab home page listens for `postMessage` events and uses the message
as a URL, redirecting the page to it — but only if the string contains
`http:` or `https:`:

```js
window.addEventListener('message', function(e) {
    var url = e.data;
    if (url.indexOf('http:') > -1 || url.indexOf('https:') > -1) {
        location.href = url;
    }
}, false);
```

The check is a substring test, not a scheme test. A `javascript:` URL
that merely *contains* the string `http:` passes it. The exploit, stored
on the lab's exploit server and delivered to the victim, frames the lab
page and posts such a URL:

```html
<iframe src="https://<lab-id>.web-security-academy.net/"
    onload="this.contentWindow.postMessage('javascript:print();//http:','*')"></iframe>
```

`location.href` is set to `javascript:print();//http:`, the `//http:`
part is only a JavaScript comment, and `print()` executes in the lab
page. The lab banner appeared on the home page.

## Practical Explanation

A substring check (`indexOf('http:')`) does not prove a URL uses the
HTTP(S) scheme — `javascript:print();//http:` contains `http:` yet runs
code. Safe handling means parsing the URL and checking its actual scheme
(`new URL(url).protocol === 'https:'`), or better, never assigning
attacker-controlled strings to `location.href`. A `javascript:` URL in
`location.href` is code execution in the page's origin.

## Lessons Learned

- Substring validation is not scheme validation; always parse the URL.
- `javascript:` URLs are dangerous anywhere a URL string is accepted
  (`href`, `location`, iframe `src`).
- The same iframe + `postMessage` delivery pattern works for every lab
  in this topic that listens for messages.

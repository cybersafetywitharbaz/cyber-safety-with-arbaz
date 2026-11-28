# DOM-based cookie manipulation

- **Lab Name:** DOM-based cookie manipulation
- **Vulnerability Type:** DOM-based cookie manipulation / stored XSS via cookie reflection
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified, ~10 s after delivery, on the second attempt)
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 5)

## Solution

Every product page runs this script, which stores the page's full URL as
a cookie:

```js
document.cookie = 'lastViewedProduct=' + window.location + '; SameSite=None; Secure'
```

The home page reflects the `lastViewedProduct` cookie value back into
the page. So a URL that contains a script becomes a stored payload the
next time the victim loads the home page. The official exploit, stored
on the lab's exploit server and delivered to the victim, loads a poisoned
product URL in an iframe and then navigates the iframe to the home page:

```html
<iframe src="https://<lab-id>.web-security-academy.net/product?productId=1&'><script>print()</script>"
    onload="if(!window.x)this.src='https://<lab-id>.web-security-academy.net/';window.x=1;">
```

1. The iframe first loads the product page with the poisoned URL; the
   product script saves the whole URL (including
   `<script>print()</script>`) as the `lastViewedProduct` cookie.
2. The `onload` handler fires and navigates the iframe to the lab home
   page (`window.x` stops it looping).
3. The home page reflects the poisoned cookie value into the DOM and the
   `<script>print()</script>` executes. The lab banner appeared.

## Practical Explanation

A cookie whose value is attacker-controlled input is a stored-XSS vector
whenever that value is later written into a page without encoding. Here
the chain is: URL → `document.cookie` → home page reflection. The fix
is to never put raw user input into a cookie that gets reflected, and to
HTML-encode cookie values (and every other reflected value) when
rendering them. `SameSite=None; Secure` does not help — it only controls
when the cookie is *sent*, not what is stored in it.

## Lessons Learned

- Cookies are not just session tokens; any cookie value that is later
  reflected into a page is a sink.
- The `&'>` in the poisoned URL breaks out of the attribute the home
  page renders the cookie value into — always check how a reflected
  value is embedded before choosing the breakout.
- **Bug that cost one attempt:** the first exploit used a doubled slash
  (`//product`) because the base URL already ended in `/`, so the iframe
  loaded a "Not Found" page and no cookie was set. Normalising the base
  URL (strip the trailing `/`) fixed it.

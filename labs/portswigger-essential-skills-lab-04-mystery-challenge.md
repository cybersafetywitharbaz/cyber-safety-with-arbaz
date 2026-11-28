# Lab: Mystery lab challenge (instance 2 — SOLVED)

- **Lab name:** Mystery lab challenge
- **Vulnerability type:** Cross-site scripting — DOM XSS via reflected search term in a JavaScript string (reflected XSS)
- **Difficulty:** Hidden by design (Mystery lab)
- **Topic:** Essential Skills — Identifying unknown vulnerabilities
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0a72005304f7b134809a175900290000.web-security-academy.net/ (launched 29 Nov 01:25–01:32, cloud Env 1; blog app, 5 posts, no accounts, no exploit server shown)

## Solution

1. Recon: blog app with a search form (`GET /?search=...`) and a comment form (name / email / website / comment). `postId` is strictly validated (`400 "Invalid blog post ID"` for anything non-numeric). Comments are HTML-encoded on output — no stored XSS via comment body, name, or website (`"` is encoded as `&quot;` in the author-link href).
2. The search term is reflected in **two** places:
   - the `<h1>` heading — HTML-encoded (safe);
   - a `<script>` block — reflected **raw** inside a JavaScript string:
     ```html
     <script>
       var searchTerms = '<SEARCH TERM>';
       document.write('<img src="/resources/images/tracker.gif?searchTerms='+encodeURIComponent(searchTerms)+'">');
     </script>
     ```
3. Breakout: the server escapes a lone `'` as `\'`, so a plain `';alert(1);//` does not break out. But `<` and `>` are NOT encoded in the script block, so a `</script>` tag closes the script element:
   ```
   GET /?search=</script><img src=x onerror=alert(1)>
   ```
   renders as `var searchTerms = '</script><img src=x onerror=alert(1)>';` — the browser closes the script at `</script>` and the `<img onerror>` executes.
4. Delivery: the instance has no exploit server, so the victim was reached through the blog itself — a comment was posted on post 1 with the author's **website** set to the malicious search URL. When the victim viewed the post and followed the author link, the XSS fired in their browser. Banner flipped — fresh `GET /` showed **"Congratulations, you solved the lab!"** (verified ~02:06, before the instance expired).
5. Dead ends: `/?search=<img src=x onerror=alert(1)>` alone does not execute (inside the JS string it is just text); `/?search=';alert(1);//` is neutralised by the `\'` escaping; the first website-link comment used the plain `<img>` payload and did not solve the lab — only the `</script>` breakout version worked.

## Practical explanation

The same user input was encoded in one output context (HTML) but not in another (JavaScript). The JS string context is dangerous because the browser parses `</script>` at the HTML level *before* the JavaScript engine ever sees the string — no amount of JS-string escaping helps once the tag is closed. The fix is to encode for the output context actually used (and, for values placed in script, to use `JSON.stringify`-style encoding plus a strict Content-Security-Policy).

## Lessons learned

- Always check EVERY reflection of an input, not just the first — the H1 was safe, the script block was not.
- When a quote is escaped (`\'`), look for a context escape instead: `</script>` breaks out of the script element regardless of JS escaping.
- With no exploit server, the blog's own comment author-link is a delivery channel: the victim follows the link you plant.

# DOM-based open redirection

- **Lab Name:** DOM-based open redirection
- **Vulnerability Type:** DOM-based open redirection
- **Difficulty:** Apprentice
- **Status:** NOT SOLVED (28 Nov 2026) — blocked at the delivery step; see Diagnosis
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 4)

## Vulnerability

The blog post page has a "Back to Blog" link that reads the `url` query
parameter out of the page URL with a regex and navigates to it:

```html
<a href='#' onclick='returnUrl = /url=(https?:\/\/.+)/.exec(location); location.href = returnUrl ? returnUrl[1] : "/"'>Back to Blog</a>
```

The official solution is to deliver this URL to the victim:

```
https://<lab-id>.web-security-academy.net/post?postId=4&url=https://<exploit-server-id>.exploit-server.net/
```

When the victim clicks "Back to Blog", they are redirected to the exploit
server and the lab is solved.

## What was done

The redirect exploit was stored on the lab's exploit server (verified
stored raw, containing the `post?postId=4` target):

```html
<script>document.location = "https://<lab-id>.web-security-academy.net/post?postId=4&url=https://<exploit-server-id>.exploit-server.net/";</script>
```

## Diagnosis — why it is not solved

This instance's exploit server has **no "Deliver exploit to victim"
function at all**. Verified on 28 Nov 2026:

- The exploit server root page contains zero mentions of "deliver" and
  only three buttons: Store, View exploit, Access log (the other labs'
  exploit servers show all four, including Deliver).
- Re-storing the raw exploit and reloading did not make the button appear.
- Loading the exploit server with the lab's own session cookie did not
  make it appear either.
- A direct POST with `formAction=DELIVER_TO_VICTIM` was ignored (HTTP
  200, exploit server page returned, no victim entry in the access log).
- The exploit-server access log contains no `(Victim)` entry at all — the
  victim was never delivered the exploit.

So the victim was never sent to the crafted post URL and never clicked
"Back to Blog". The payload itself is correct and stored; only the
delivery is missing.

## Retry on fresh instance (29 Nov 2026 — also FAILED)

- **Fresh instance:** https://0ad000a8041965a0808b03eb00c9007f.web-security-academy.net/ — exploit server https://exploit-0a62006604f7659a80e002fb0122000e.exploit-server.net.
- **Still no "Deliver exploit to victim" button** — verified in the live browser AND by curl on the fresh exploit server: its HTML contains zero "deliver"/"victim" references; the single form has only STORE / VIEW_EXPLOIT / ACCESS_LOG buttons. A direct POST with `formAction=DELIVER_TO_VICTIM` returned **400** (rejected). The redirect exploit was stored raw (200) but there is no way to send it to the victim.
- **Fallback attempted (comment links):** comments containing a link to the crafted post URL (`/post?postId=4&url=https://exploit-.../`) were posted on posts 4, 1, 2, 3, 5 (POST 200 each) — but **none of them was stored visibly** ("comment visible in /post/comment: False" for all five; the blog filter evidently strips links/URLs). 150 s of polling the banner and the exploit-server log showed no victim visit and no solve. Script: `/tmp/dom4_comment.py`.
- **Conclusion:** the lab is not solvable from here without a victim-delivery path — the exploit server on every instance lacks the Deliver function, the direct POST is rejected, and comment links are filtered out. **Do not retry until a delivery path exists (e.g. a fresh instance whose exploit server shows the Deliver button).** Totals stay at 227/274.

Re-launch Lab 4 from the browser so a fresh exploit server (with a
working Deliver button) is provisioned, then store the same redirect
exploit and deliver it to the victim. Alternatively deliver the crafted
URL to the victim from the browser's "Deliver exploit to victim" button.

## SOLVED 2 Dec 2026 — "View exploit" IS the delivery path

- **Fresh instance:** https://0a3200bb03fbccd08032b3e3008f0044.web-security-academy.net/ — exploit server https://exploit-0acc00c70306cc638067b29c01ba0084.exploit-server.net/exploit.
- **Stored payload:** `<script>location='https://0a3200bb03fbccd08032b3e3008f0044.web-security-academy.net/post?postId=4&url=https://exploit-0acc00c70306cc638067b29c01ba0084.exploit-server.net/'</script>`
- **What worked:** the exploit server STILL shows no "Deliver exploit to victim" button (only Store / View exploit / Access log) — but clicking **"View exploit"** visited the crafted URL `post?postId=4&url=https://<exploit-server>/`, the "Back to Blog" link redirected to the exploit server, and the lab flipped to **"LAB Solved"** (banner verified on the lab home page).
- **Lesson:** the 28 Nov conclusion ("no delivery path exists") was wrong. On labs whose exploit server lacks a Deliver button, **View exploit itself performs the victim visit** — the exploit page load IS the delivery. Do not wait for a Deliver button on this lab family.
- **Totals after this solve: PortSwigger 239/274, DOM-based 6/7** (only Lab 6 remains).

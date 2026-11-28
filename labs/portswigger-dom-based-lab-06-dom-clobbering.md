# Exploiting DOM clobbering to enable XSS

- **Lab Name:** Exploiting DOM clobbering to enable XSS
- **Vulnerability Type:** DOM clobbering → DOM-based XSS
- **Difficulty:** Practitioner
- **Status:** NOT SOLVED (28 Nov 2026) — payload posted and verified, victim never visited; see Diagnosis
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 6)

## Vulnerability

The blog post page loads comments with
`loadCommentsWithDomClobbering.js`, which builds each comment's avatar
image from a global that falls back to a default object:

```js
let defaultAvatar = window.defaultAvatar || {avatar: '/resources/images/avatarDefault.svg'}
let avatarImgHTML = '<img class="avatar" src="' + (comment.avatar ? escapeHTML(comment.avatar) : defaultAvatar.avatar) + '">';
divImgContainer.innerHTML = avatarImgHTML
```

`window.defaultAvatar` can be clobbered with HTML elements, and the
`avatar` property can be clobbered with an anchor's `href`. The official
solution posts two comments:

1. A comment containing the clobbering anchors:
   ```html
   <a id=defaultAvatar><a id=defaultAvatar name=avatar href="cid:&quot;onerror=print()//">
   ```
   Two anchors with the same `id` group into a DOM collection that
   clobbers `window.defaultAvatar`; the second anchor's `name=avatar`
   clobbers the `avatar` property with its `href`. DOMPurify allows the
   `cid:` protocol, which does not URL-encode the double quote, so the
   injected `&quot;` is decoded at runtime.
2. A second comment with any random text.

On the next page load, the avatar image for the second comment is built
as `<img class="avatar" src="cid:"onerror=print()//">` — the quote
breaks out of `src`, `onerror=print()` fires when the image fails to
load, and `print()` is called.

## What was done

Both comments were posted to postId 10 and verified stored in the
correct order in `/post/comment?postId=10` (the anchors comment, then
the random-text comment). The payload is intact in the stored JSON.

## Diagnosis — why it is not solved

The victim bot never loaded the blog post page, so the clobbered avatar
was never rendered and `print()` never fired. Verified on 28 Nov 2026:

- The lab instance page shows **no exploit server link at all** (no
  "Go to exploit server" button; the instance HTML contains no
  `exploit-server` reference), so there is no "Deliver to victim" path
  from curl.
- Polling the home page for the solved banner for 180 s after posting
  the comments, and re-checking later, showed NOT SOLVED.
- The instance itself is healthy (HTTP 200) and the comments are still
  stored.

The payload and the comments are correct; only the victim delivery is
missing.

## Retry on fresh instance (29 Nov 2026 — also FAILED)

- **Fresh instance:** https://0a6500f8043f1a938288ec49004e00c1.web-security-academy.net/ (launched 02:46). Instance HTML still contains **no exploit-server reference** (verified by curl).
- **Both official comments posted and verified stored on ALL 10 posts** (postId 1–10: anchors comment, then "Great post, thanks!" — each POST 200, visible in `/post/comment`). Script: `/tmp/dom6_retry2.py`. (An earlier run of the same script failed on a double-slash bug — `base + "/post/comment"` with a trailing `/` — which 404'd every comment; the re-run with the trailing slash stripped posted all 20 comments correctly.)
- **150 s of banner polling: NOT SOLVED.** The victim never loaded any of the 10 post pages, so the clobbered avatar never rendered and `print()` never fired. Final independent home-page check also NOT SOLVED.
- **Conclusion:** the payload and the comments are correct and now cover every post, but the victim bot does not load blog post pages on its own in this lab — there is no delivery path without an exploit server, and this lab has none. **Do not retry by re-posting comments; the lab needs the victim to visit a post page, which only a deliver mechanism (or a much longer victim cycle) would provide.** Totals stay at 227/274.

## Next step (superseded — see retry above)

Find this lab instance's exploit server URL (re-launch from the browser
and read the "Go to exploit server" link, or check the Academy launch
response) and deliver the blog post URL
`https://<lab-id>.web-security-academy.net/post?postId=10` to the victim.
The two comments are already in place, so delivery alone should solve it.

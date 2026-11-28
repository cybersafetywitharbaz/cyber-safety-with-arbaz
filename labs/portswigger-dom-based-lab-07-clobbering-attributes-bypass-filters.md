# Clobbering DOM attributes to bypass HTML filters

- **Lab Name:** Clobbering DOM attributes to bypass HTML filters
- **Vulnerability Type:** DOM clobbering / mutation XSS (mXSS) via HTML filter bypass
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified, ~10 s after delivery, on the second attempt)
- **Solver:** `~/workspace/scripts/ps-dom.py` (Lab 7)

## Solution

Blog comments are rendered by `loadCommentsWithHtmlJanitor.js`, which
sanitises comment HTML with the HTMLJanitor library. The library's
filter configuration only allows a few tags and attributes
(`form` may keep `id`; `input` may keep `name`, `type`, `value`). The
filter itself uses an `attributes` property to decide what to keep — and
that property can be clobbered.

The comment posted to the blog (postId 10) was PortSwigger's official
payload:

```html
<form id=x tabindex=0 onfocus=print()><input id=attributes>
```

The `<input id=attributes>` element clobbers the filter's `attributes`
property (its `length` becomes undefined), so the filter stops stripping
attributes and the form's `onfocus=print()` survives sanitisation. The
exploit, stored on the lab's exploit server and delivered to the victim,
frames the poisoned blog post and, after a 500 ms delay (so the comments
finish loading), appends the `#x` fragment:

```html
<iframe src="https://<lab-id>.web-security-academy.net/post?postId=10"
    onload="setTimeout(()=>this.src=this.src+'#x',500)">
```

The fragment makes the browser focus the element with `id="x"` — the
injected form — and its `onfocus` handler calls `print()`. The lab
banner appeared on the home page.

## Practical Explanation

HTML sanitiser libraries are only as strong as their own code: if the
filter reads a property (like `attributes`) that page content can
clobber through the DOM, the filter can be switched off from inside the
content it is meant to clean. DOM clobbering turns a "safe" allow-list
into a bypass. The defence is to avoid `id`/`name` collisions with
JavaScript globals, to use `Object.hasOwn` / null-prototype objects for
internal state, and to treat sanitiser output as untrusted until the
library itself is proven robust against clobbering.

## Lessons Learned

- A filter that relies on a DOM-clobberable property can be disabled by
  the very content it filters — clobbering is a filter bypass, not just
  an XSS primitive.
- Fragment navigation (`#x`) can trigger `focus` on an element, which
  fires `onfocus` handlers without any click.
- **Bug that cost one attempt:** the first comment POST went to a
  doubled-slash URL (`//post/comment`, 404) because the base URL already
  ended in `/`. Normalising the base URL fixed the comment flow.

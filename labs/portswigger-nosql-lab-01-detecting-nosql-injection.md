# Lab: Detecting NoSQL injection

- **Lab Name:** Detecting NoSQL injection
- **Vulnerability Type:** NoSQL injection — JavaScript (`$where`) injection in a product category filter
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a5c00610471757b8136114300fe004e.web-security-academy.net/
- **Endpoint:** `GET /filter?category=...`

## Solution

1. The shop's category filter lives at `/filter?category=<name>` (note: the
   home page `/?category=` ignores the parameter — the filter endpoint is
   `/filter`). A normal `Gifts` filter returns 3 products.
2. Submitting a single quote `'` in the category parameter causes a
   JavaScript syntax error (HTTP 500) — the input reaches a `$where`
   JavaScript expression unsanitized.
3. A valid JavaScript payload causes no error: `Gifts'+'`.
4. Boolean conditions change the response:
   - False: `Gifts' && 0 && 'x` → no products.
   - True: `Gifts' && 1 && 'x` → the Gifts products.
5. An always-true condition returns every product in the catalogue:

   ```
   GET /filter?category=Gifts'||1||'
   ```

   The response contains all 20 products, including unreleased ones
   (e.g. "Cheshire Cat Grin", "The Alternative Christmas Tree",
   "Eye Projectors") that the plain `Gifts` filter never shows.
   The home page then shows "Congratulations, you solved the lab!" —
   banner verified.

## Practical Explanation

The filter builds a MongoDB `$where` JavaScript expression from the
category parameter, e.g. `this.category == '<input>'`. Because the input
is spliced into JavaScript source without escaping, a quote breaks out of
the string literal and the rest of the input runs as code. `||1||` makes
the condition true for every document, so MongoDB returns the whole
collection — including products flagged as unreleased that the UI
normally hides. The same pattern (break out, then inject a boolean) is
the standard way to confirm any injection, SQL or NoSQL.

## Lessons Learned

- A syntax error on a single quote is the classic injection tell — it
  means user input is reaching an interpreter unescaped.
- Always test true/false boolean conditions before trying to extract
  data: they prove the injection is real and give you an oracle.
- Know the real endpoint: the home page ignored `?category=` entirely;
  the filter link (`/filter?category=...`) was the vulnerable parameter.

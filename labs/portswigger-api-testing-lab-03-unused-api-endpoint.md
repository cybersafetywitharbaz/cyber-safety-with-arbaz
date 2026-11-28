# Lab: Finding and exploiting an unused API endpoint

- **Lab Name:** Finding and exploiting an unused API endpoint
- **Vulnerability Type:** API Testing — unused API endpoint with missing authorization (PATCH price)
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a7e007e047924f68089620e006300bb.web-security-academy.net/
- **Endpoint:** `PATCH /api/products/{id}/price` (found via `/resources/js/api/productPrice.js`)

## Solution

1. Open any product page. The page loads `/resources/js/api/productPrice.js`, which fetches the price with `GET /api/products/{productId}/price`.
2. `OPTIONS /api/products/1/price` shows the allowed methods are `GET` and `PATCH` — the API supports updating a price, even though the UI never does.
3. Log in as `wiener:peter` (a `PATCH` without a session returns `Unauthorized`).
4. Update the price of the Lightweight "l33t" Leather Jacket (product 1) to $0:
   ```
   PATCH /api/products/1/price
   Content-Type: application/json
   {"price": 0}
   ```
   Response: `200 {"price":"$0.00"}`. The `Content-Type: application/json` header is required, and the body must contain a `price` parameter (an empty `{}` errors on the missing parameter).
5. Reload the product page — the jacket now costs $0.00. Add it to the basket (`POST /cart`, `productId=1`, `quantity=1`) and place the order (`POST /cart/checkout` with the cart's csrf token) — banner verified.

## Practical Explanation

The product page only ever *reads* a price, but the API endpoint behind it also *writes* one, and nothing checks whether the caller is allowed to change prices. Any logged-in user can set any product's price to $0 and buy it. The vulnerability is invisible in the UI — it only shows up when you read the JavaScript and probe the endpoint's allowed methods.

## Lessons Learned

- Read the site's own JavaScript: it names the real API surface (`/api/products/{id}/price`), including methods the UI never uses.
- `OPTIONS` is a cheap way to enumerate what an endpoint allows — if `PATCH` appears next to `GET`, test it.
- Price (like any money value) must be validated server-side against the database at checkout; the client must never be able to set it.
- Unused endpoints should be removed or locked down — an endpoint that exists is an endpoint that will be found.

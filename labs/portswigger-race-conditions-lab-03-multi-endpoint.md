# Lab: Multi-endpoint race conditions — SOLVED 29 Nov 2026 (banner verified)

- **Lab Name:** Multi-endpoint race conditions
- **Vulnerability Type:** Race Conditions — multi-endpoint (checkout validation vs cart update)
- **Difficulty:** Practitioner
- **Instance:** https://0aef0091047e308880145384000d008e.web-security-academy.net/ (launched 29 Nov 00:30 PKT, cloud Env 1)

## Solution

1. Log in as `wiener:peter` (store credit $50.00).
2. Buy a gift card first (productId=2, $10.00): add to cart, `POST /cart/checkout` with the fresh cart CSRF — this studies the purchase flow.
3. Add ONE more gift card to the cart (cart now contains only the $10 gift card, which is within the $50 credit).
4. Race two endpoints in a **single-packet attack** (`~/workspace/scripts/ps_singlepacket.py`, one HTTP/2 connection, final bytes released together):
   - `POST /cart` — `productId=1` (Lightweight "l33t" Leather Jacket, $1337.00)
   - `POST /cart/checkout` — fresh cart CSRF
   The checkout validates the order (cart = $10 gift card, affordable) and confirms it, while the add-to-cart request lands *before* confirmation — so the jacket is added to the order after the funds check has already passed.
5. First attempt: checkout returned 200 and the jacket was purchased — banner "Congratulations, you solved the lab!" verified on a fresh `GET /`.

## Practical Explanation

This is a *multi-endpoint* race: two different endpoints touch the same shared state (the cart/order). The checkout endpoint checks "can the user afford the cart?" and then confirms the order, but the cart can still be modified in between by a concurrent request to the add-to-cart endpoint. The race window is the gap between validation and confirmation. Connection warming (`GET /` first) and the single-packet release keep the two requests aligned closely enough for the add to land inside the window.

## Lessons Learned

- The CSRF token rotates after login — the checkout POST needs the token from the *cart page* (`GET /cart`), fetched immediately before the race (not inside the race, which would delay the checkout).
- Item removal from the cart is `POST /cart` with `productId` + `quantity=-1` + `redir=CART` (quantity=0 does not work).
- The gift card (productId=2) is the cheap item that makes the cart affordable at validation time.
- Developer fix: re-validate the cart contents and the user's balance *at confirmation time* inside one atomic transaction, or lock the cart while an order is being processed.

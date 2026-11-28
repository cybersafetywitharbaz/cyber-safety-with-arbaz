# Lab: Limit overrun race conditions — SOLVED 29 Nov 2026 (banner verified)

- **Lab Name:** Limit overrun race conditions
- **Vulnerability Type:** Race Conditions — limit overrun (discount code applied multiple times)
- **Difficulty:** Apprentice
- **Instance:** https://0a1e000c0328f4b48193c0cf0075008c.web-security-academy.net/ (launched 29 Nov 00:30 PKT, cloud Env 1)

## Solution

1. Log in as `wiener:peter`. Store credit is $50.00. The shop offers 20% off with discount code `PROMO20` (shown on the home page).
2. Add the Lightweight "l33t" Leather Jacket (productId=1, $1337.00) to the cart.
3. The cart page (`GET /cart`) gives the current CSRF token. The coupon endpoint is `POST /cart/coupon` (`csrf` + `coupon=PROMO20`). A single sequential apply works once; further applies are rejected with "Coupon already applied" — the check happens before the database is updated, so there is a race window.
4. Plain parallel `requests` threads did NOT work: all 20 requests returned 200 but the total only dropped to $1069.60 (1337 × 0.8 = one application). The requests were staggered enough for the first one to finish the DB update before the others were checked.
5. **Single-packet attack (the fix):** using the raw HTTP/2 client in `~/workspace/scripts/ps_h2raw.py` (`H2Conn`), open ONE HTTP/2 connection and send 20 `POST /cart/coupon` streams with the final byte of each body withheld, then release all final bytes in a single TCP write (`~/workspace/scripts/ps_singlepacket.py` — `single_packet()`). The server then starts processing all 20 at (nearly) the same instant. First gated burst: 17 applications landed (total $30.09). After removing coupons (`POST /cart/coupon/remove`, `csrf` + `coupon=PROMO20`) and re-bursting, a burst landed 20 applications (total $15.40).
6. With the total ($15.40) below the $50.00 store credit, `POST /cart/checkout` (fresh cart CSRF) purchases the jacket — banner "Congratulations, you solved the lab!" verified on a fresh `GET /`.

## Practical Explanation

A limit-overrun race exploits the gap between a security check ("has this code been used already?") and the state update that records the use. If many requests arrive at the same instant, they all pass the check before any of them updates the record, so the one-time discount is applied many times. The key is *synchronisation*: ordinary parallel threads still arrive staggered (connection setup, TLS, scheduling jitter), so the first request closes the window before the rest arrive. The single-packet attack removes the jitter by holding back the last byte of every request on one HTTP/2 connection and releasing them together.

## Lessons Learned

- The CSRF token rotates after login — coupon/checkout POSTs need the token from the *cart page*, not the login page (stale token → 400 "Invalid CSRF token").
- Coupon removal is `POST /cart/coupon/remove` (`csrf` + `coupon=PROMO20`); item removal is `POST /cart` with `quantity=-1`.
- Each PROMO20 application multiplies the total by 0.8 (total = 1337 × 0.8^n); 15 applications are needed to get below $50 credit. The number that lands per burst varies (3, 11, 17, 20 observed) — remove and re-burst until the total is low enough.
- Developer fix: make the coupon check-and-update atomic (database transaction / row lock), or validate the discount again at checkout time.

# Lab: Bypassing GraphQL brute force protections

- **Lab Name:** Bypassing GraphQL brute force protections
- **Vulnerability Type:** GraphQL API — rate-limit bypass with aliases (brute force)
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0aee00c203fe2e2881e9e38d009500d0.web-security-academy.net/
- **Endpoint:** `POST /graphql/v1`

## Solution

1. Login is a GraphQL mutation:
   `mutation login($input: LoginInput!) { login(input: $input) { token success } }`.
   The endpoint rate-limits login attempts — after a few requests it returns a
   rate-limit error.
2. The limiter counts HTTP requests, not operations. GraphQL aliases let one
   HTTP request carry many login operations, so all 100 passwords from the
   lab's published authentication password list were tried in a single
   request:

   ```graphql
   mutation {
     bruteforce0:login(input:{password: "123456", username: "carlos"}) { token success }
     bruteforce1:login(input:{password: "password", username: "carlos"}) { token success }
     ...
     bruteforce99:login(input:{password: "moscow", username: "carlos"}) { token success }
   }
   ```

   Response: alias `bruteforce69` returned `success: true` — carlos's
   password is `pass`.
3. Log in as carlos with the login mutation, set the returned token as the
   `session` cookie, and load the home page — "Congratulations, you solved
   the lab!" banner verified.

## Practical Explanation

Rate limiting that counts requests instead of operations is useless against
GraphQL: one request can contain an arbitrary number of aliased mutations.
The fix is to count operations (or failed logins per account) and to lock the
account after N failures regardless of how they are batched.

## Lessons Learned

- **Cookie pitfall (cost a full debug round):** setting the `session` cookie
  three times (host cookie + `.web-security-academy.net` + empty domain) made
  the login succeed but the solved-banner check fail, even though
  `/my-account` showed carlos logged in. Setting exactly ONE host cookie
  (`domain=<instance host>`, like a browser's `document.cookie`) fixed it
  immediately. Always clear the jar and set a single host cookie after a
  GraphQL login.
- Aliases are the standard GraphQL brute-force bypass: build the batch
  request with a script (100 aliases here), parse the response for the one
  `success: true`.
- The password list is the lab's published authentication list (100 common
  passwords); the winning one was `pass` (index 69).

# Lab: Exploiting an API endpoint using documentation

- **Lab Name:** Exploiting an API endpoint using documentation
- **Vulnerability Type:** API Testing — undocumented/over-permissive API endpoint (broken access control via API docs)
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0a75002d036138b682a579d000b500f1.web-security-academy.net/
- **Endpoint:** `DELETE /api/user/{username}` (documented in `GET /api/openapi.json`)

## Solution

1. The shop's API is documented at `GET /api/openapi.json` (OpenAPI 3.0, "We Love To Shop API"). The spec lists `GET /user/{user.username}`, `PATCH /user/{user.username}` and `DELETE /user/{user.username}`.
2. Log in as `wiener:peter` (form login, `POST /login` with the page's csrf token).
3. Call the documented delete endpoint directly:
   ```
   DELETE /api/user/carlos
   ```
   Response: `200 {"status":"User deleted"}` — "Congratulations, you solved the lab!" banner verified.

## Practical Explanation

The front end only ever uses `PATCH /api/user/wiener` (update your own email), but the API itself exposes a `DELETE /user/{username}` operation to any authenticated user, and the documentation tells you exactly how to call it. Nothing in the API checks whether the caller is allowed to delete *other* users — the UI simply never shows the button. An attacker who reads the docs gets a one-request account-deletion primitive.

## Lessons Learned

- API documentation is an attacker's map: every documented endpoint must be authorization-checked server-side, even ones the UI never calls.
- "The button doesn't exist in the UI" is not access control. If an endpoint exists, someone will find it (docs, JS, OpenAPI spec, guessing).
- Destructive operations (DELETE) need the strictest checks: only admins should delete users, and only their own account (or an admin flow) should be deletable.

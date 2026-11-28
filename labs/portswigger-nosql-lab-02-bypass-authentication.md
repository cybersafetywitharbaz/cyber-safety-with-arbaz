# Lab: Exploiting NoSQL operator injection to bypass authentication

- **Lab Name:** Exploiting NoSQL operator injection to bypass authentication
- **Vulnerability Type:** NoSQL injection — MongoDB operator injection in a JSON login
- **Difficulty:** Apprentice
- **Status:** SOLVED 28 Nov 2026 (banner verified)
- **Instance:** https://0afb007a03e87552803b1c41003f0031.web-security-academy.net/
- **Endpoint:** `POST /login` (`Content-Type: application/json`)

## Solution

1. The login form submits JSON (`/resources/js/login.js` `jsonSubmit`):
   `POST /login` with body `{"username": "...", "password": "..."}`.
   The server passes the parsed JSON straight into a MongoDB query, so
   JSON values can be operator objects instead of strings.
2. Test the operators (all via the JSON login):
   - Username `{"$ne": ""}` → logs in (any user matches).
   - Username `{"$regex": "wien.*"}` → logs in as wiener.
   - Username `{"$ne": ""}` + password `{"$ne": ""}` → the query
     returns more than one user (unexpected number of records).
3. Combine them to log in as the administrator:

   ```json
   POST /login
   {"username": {"$regex": "admin.*"}, "password": {"$ne": ""}}
   ```

   The query matches the administrator (username starts with "admin")
   with any non-empty password. The session is now the administrator's
   and the home page shows "Congratulations, you solved the lab!" —
   banner verified.

## Practical Explanation

MongoDB queries are JSON documents, so if an application builds its
login query from client-supplied JSON without type-checking, an attacker
can replace a string value with an operator object. `$ne: ""` means
"not equal to empty string", which is true for every stored password,
and `$regex` lets the attacker pick which account to match. The
application never verifies the actual password — it only checks that
exactly one user matched, and the operator injection makes the query
match the victim account. The fix is to enforce string types (and
validate/sanitize) for every field that reaches a query, and to verify
passwords with a proper hash comparison instead of a query match.

## Lessons Learned

- Whenever a login sends JSON, test whether values can be objects:
  `{"$ne": ""}` is the fastest NoSQL-auth-bypass probe.
- `$regex` turns a blind match into a targeted one — you can select any
  account whose name you can guess a prefix of.
- The same operator injection works anywhere user JSON reaches a query
  (search, filters, lookups), not just logins.

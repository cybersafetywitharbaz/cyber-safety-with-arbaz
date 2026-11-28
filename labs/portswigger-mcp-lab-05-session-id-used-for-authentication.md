# Lab 5 — MCP session ID used for authentication

- **Lab Name:** MCP session ID used for authentication
- **Topic:** MCP Server Vulnerabilities
- **Vulnerability Type:** Broken Authentication (predictable session ID as credential)
- **Difficulty:** Practitioner
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0aba002004b2c61581ef2f5b008d0096.web-security-academy.net/
- **Lab page:** https://portswigger.net/web-security/mcp/lab-mcp-session-id-used-for-authentication

## Solution

1. Log in as `wiener:peter` and copy the API key from the **My account** page.
2. Send an `initialize` request to `/mcp` with `Authorization: Bearer <api-key>`. The response includes an `Mcp-Session-Id` header with a **small number** — our session ID was `728244`.
3. Send a `tools/call` for `get_account_details` with the `Mcp-Session-Id` header, then remove the `Authorization` header and send it again — the request still succeeds, so the server identifies you by session ID alone.
4. Brute-force session IDs counting down from our own (`728244` → `1`), calling `get_account_details` with only the `Mcp-Session-Id` header each time. The administrator's session was found almost immediately: session ID `728242` returned `{"username": "administrator", "email": ""}`.
5. With the administrator's session ID, send `tools/list` — the list now includes `delete_user`.
6. Call the tool with the administrator's session ID (no `Authorization` header):
   `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"delete_user","arguments":{"username":"carlos"}}}`
7. Response: `Deleted carlos` — banner: "Congratulations, you solved the lab!"

## Practical Explanation

The MCP session ID is meant to be a transport-level correlation value, but this server uses it as the *authentication* credential: any request carrying a valid session ID is treated as that user, with no API key needed. Worse, session IDs are small sequential numbers, so neighbouring sessions (other logged-in users, including the administrator) can be enumerated in a handful of requests — the admin's session was only 2 below ours.

## Lessons Learned

- A session identifier must never double as an authentication token — transport correlation and identity are separate concerns.
- Sequential/predictable session IDs are enumerable; session IDs must be long, random, and unguessable.
- When a server accepts two auth mechanisms, test each in isolation (here: session ID alone, without the API key).
- The `Mcp-Session-Id` header is returned by `initialize` — always capture response headers, not just the body.

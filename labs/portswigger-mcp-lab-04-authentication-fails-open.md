# Lab 4 — MCP server authentication fails open

- **Lab Name:** MCP server authentication fails open
- **Topic:** MCP Server Vulnerabilities
- **Vulnerability Type:** Authentication Bypass (fail-open token validation)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0a26002603d75578823360e9001b00ae.web-security-academy.net/
- **Lab page:** https://portswigger.net/web-security/mcp/lab-mcp-server-authentication-fails-open

## Solution

1. Send a `tools/list` request to `/mcp` without an `Authorization` header — the server responds `401 Unauthorized` (auth is enforced when no token is present).
2. Log in as `wiener:peter` and copy the API key from the **My account** page.
3. Send an `initialize` request with `Authorization: Bearer <api-key>`. The server's `instructions` say OAuth access tokens issued for a partner API are also accepted.
4. Send `tools/list` with the API key — the list has no user-management tools.
5. Replace the API key with an arbitrary value, e.g. `Authorization: Bearer NOT-A-REAL-TOKEN`, and send `tools/list` again — the request **succeeds**, and the list now includes `list_users` and `delete_user`.
6. Using the same arbitrary token, call the tool:
   `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"delete_user","arguments":{"username":"carlos"}}}`
7. Response: `Deleted carlos` — banner: "Congratulations, you solved the lab!"

## Practical Explanation

The server accepts two token types: its own API keys and partner OAuth tokens. When a token is not a known API key, the server assumes it must be a partner OAuth token — but instead of rejecting the request when it cannot validate that token, it carries on as a privileged service account. So any random string becomes a privileged token. This is a classic fail-open: the "unknown token" branch grants access instead of denying it.

## Lessons Learned

- Always test the "unknown/invalid token" branch, not just "no token" — a 401 for missing auth does not prove invalid tokens are rejected.
- Fail-open logic is dangerous: any authentication path that cannot verify a credential must deny by default.
- When a server accepts multiple token types, probe each type's validation separately.

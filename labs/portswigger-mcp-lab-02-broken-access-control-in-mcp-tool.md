# Lab 2 — Broken access control in an MCP server tool

- **Lab Name:** Broken access control in an MCP server tool
- **Topic:** MCP Server Vulnerabilities
- **Vulnerability Type:** Broken Access Control (IDOR via trusted tool argument)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0ad1000203f0f23e822fde1f003f0043.web-security-academy.net/
- **Lab page:** https://portswigger.net/web-security/mcp/lab-broken-access-control-in-an-mcp-tool

## Solution

The shop exposes an MCP server at `POST /mcp`. Users authenticate to it with the API key shown on their account page.

1. Log in as `wiener:peter` and copy the API key from the **My account** page.
2. Send an `initialize` request to `/mcp` with `Authorization: Bearer <api-key>`.
3. Send `tools/list` — the `update_email` tool accepts an optional `username` argument as well as the new `email`.
4. Call `get_account_details` to confirm the API key authenticates you as `wiener`.
5. Call the tool with another user's name:
   `{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"update_email","arguments":{"email":"attacker@exploit.net","username":"carlos"}}}`
6. Response: `Email updated for carlos` — banner: "Congratulations, you solved the lab!"

## Practical Explanation

The `update_email` tool trusts the `username` argument to decide which account it acts on, instead of using the identity from the authentication token. A normal client would only ever send its own username (or omit it), but the server never checks that the supplied username matches the authenticated user — so any authenticated user can change anyone else's email. This is the same IDOR pattern as a web API that takes a `user_id` parameter without verifying ownership.

## Lessons Learned

- Read each tool's input schema carefully, including optional arguments a normal client would never need to send — a `username`/`user_id` argument on a "change my own data" tool is a broken-access-control smell.
- Authentication (who you are) is not authorization (what you may do) — the API key proved identity, but nothing checked that wiener may act on carlos.

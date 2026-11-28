# Lab 3 — MCP server hides tools without restricting them

- **Lab Name:** MCP server hides tools without restricting them
- **Topic:** MCP Server Vulnerabilities
- **Vulnerability Type:** Broken Access Control (hidden tools callable directly)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)
- **Instance:** https://0ae3005603c1604f82b1150700320055.web-security-academy.net/
- **Lab page:** https://portswigger.net/web-security/mcp/lab-mcp-server-hides-tools-without-restricting-them

## Solution

1. Log in as `wiener:peter` and copy the API key from the **My account** page.
2. Send an `initialize` request to `/mcp` with `Authorization: Bearer <api-key>`. The server's `instructions` say staff accounts can manage customers with `list_users` and `delete_user`.
3. Send `tools/list` — neither `list_users` nor `delete_user` appears in the list (the server filters them out for non-staff users).
4. Call the hidden tool directly anyway:
   `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"delete_user","arguments":{"username":"carlos"}}}`
5. Response: `Deleted carlos` — banner: "Congratulations, you solved the lab!"

## Practical Explanation

The server only filtered the tool *list* — it never checked the caller's role when a tool was actually invoked. Hiding a tool from `tools/list` is cosmetic security: the tool name was disclosed in the server's own `instructions`, and MCP `tools/call` accepts any name. The fix is to enforce authorization on every tool call, not just on the listing.

## Lessons Learned

- "Not listed" does not mean "not callable" — always try calling a hidden/disclosed tool name directly.
- The `initialize` response's `instructions` field can leak privileged tool names and capabilities.
- Security by obscurity fails the moment the hidden name appears anywhere (docs, instructions, error messages, client code).

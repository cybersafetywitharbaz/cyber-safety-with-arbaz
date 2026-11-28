# Lab 7 — Detecting server-side prototype pollution without polluted property reflection

- **Lab Name:** Detecting server-side prototype pollution without polluted property reflection
- **Vulnerability Type:** Server-side Prototype Pollution (detection via error response)
- **Difficulty:** Practitioner
- **Status:** SOLVED 28 Nov 2026 (banner-verified)
- **Instance:** https://0af200c50434d90b85adbda200c400f2.web-security-academy.net/

## Solution

Log in as `wiener:peter` (JSON body — see Lab 6: form-encoded login 500s).

Unlike Lab 6, the change-address response does **not** reflect injected
properties, so pollution cannot be confirmed from the normal response.
Detect it through the **error response** instead:

1. Break the JSON syntax of a `POST /my-account/change-address` request
   (e.g. delete the comma before `"sessionId"`). The server returns a 500
   error object whose `status` is `400` by default:

   ```json
   {"error":{"expose":true,"statusCode":400,"status":400,
    "body":"{...broken JSON...}","type":"entity.parse.failed"}}
   ```

2. Pollute the prototype with a distinct `status` (must be 400–599):

   ```json
   {"address_line_1":"Wiener HQ","address_line_2":"One Wiener Way",
    "city":"Wienerville","postcode":"BU1 1RP","country":"UK",
    "sessionId":"<sessionId>",
    "__proto__":{"status":450}}
   ```

3. Break the JSON syntax again the same way. This time the error object
   reports the polluted value:

   ```json
   {"error":{"expose":true,"statusCode":450,"status":450,...}}
   ```

   The `status`/`statusCode` in the error match the injected 450 — the
   prototype is polluted, and the lab is solved (banner verified).

## Notes

- The error object nests the status under an `"error"` key
  (`error.status`, `error.statusCode`) — a checker that reads top-level
  `status` finds nothing.
- Server-side pollution persists in the Node process: in our run the
  *baseline* error already showed 450, because an earlier run had polluted
  the same server process. Always compare against a fresh baseline, or
  restart the lab server if the baseline looks contaminated.

## Practical Explanation

Even when an application never reflects polluted properties in normal
responses, the prototype is still shared by every object the server builds
— including error objects. Polluting a property that an error handler reads
(`status`) turns the error response into an oracle: the injected value
appearing in the error proves pollution.

## Lessons Learned

- No reflection ≠ not vulnerable. Error paths, logs and default values are
  all places a polluted property can surface.
- Pick a *distinctive* canary value (450, not 400) so a polluted response
  is unambiguous.
- Pollution is process-global and persistent — a contaminated baseline
  means an earlier request already polluted the server.

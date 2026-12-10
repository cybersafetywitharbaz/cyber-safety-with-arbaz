# OverTheWire Natas — Level 8

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / reversible encoding (not encryption)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas8.natas.labs.overthewire.org/` (password from Level 7)

## Objective

Find the password for natas9. The page has a form asking for a "secret", and the source shows how the secret is encoded.

## Solution

1. Log in as `natas8` (password from Level 7). View the source (`index-source.html`). The check is:
   ```php
   $encodedSecret = "3d3d516343746d4d6d6c315669563362";
   function encodeSecret($secret) {
       return bin2hex(strrev(base64_encode($secret)));
   }
   if (encodeSecret($_POST['secret']) == $encodedSecret) {
       print "Access granted. The password for natas9 is ...";
   }
   ```
2. The encoding is fully reversible — it is encoding, not encryption. Reverse it: hex-decode, reverse the string, base64-decode:
   ```python
   import base64, binascii
   enc = '3d3d516343746d4d6d6c315669563362'
   secret = base64.b64decode(binascii.unhexlify(enc)[::-1]).decode()
   ```
   The secret is `oubWYf2kBq`.
3. Submit it:
   ```
   curl -u natas8:<password> -d "secret=oubWYf2kBq&submit=1" http://natas8.natas.labs.overthewire.org/
   ```
   Output:
   ```
   Access granted. The password for natas9 is UdxmI27dTaXmnd1rxKQTfws6jihTdcQ9
   ```

## Result

Password for natas9: `UdxmI27dTaXmnd1rxKQTfws6jihTdcQ9` — verified by logging in as natas9 (HTTP 200).

## Practical Explanation

- **Encoding is not encryption:** base64, hex and string reversal are all trivially reversible. Anyone who sees the encoded value and the encoding steps can recover the original.
- **The source gave away the algorithm:** with the code visible, decoding is mechanical — apply each step backwards.

## Lessons Learned

- When a check compares encoded values, decode the stored value instead of guessing the input.
- Read the encoding function carefully: `bin2hex(strrev(base64_encode(x)))` reverses to `base64_decode(strrev(hex2bin(x)))`.

## Mitigation

- Never store secrets in reversible encodings; store salted hashes and compare hashes.
- Do not expose the verification logic or the encoded secret to the client.

# OverTheWire Natas — Level 11

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / XOR-encrypted cookie, known-plaintext attack
**Difficulty:** Intermediate
**Solved:** 9 December 2026
**Connection:** `http://natas11.natas.labs.overthewire.org/` (password from Level 10)

## Objective

Find the password for natas12. The page lets you set a background colour; the state is stored in a cookie "protected with XOR encryption".

## Solution

1. Log in as `natas11` (password from Level 10). The server sets a `data` cookie holding XOR-encrypted, base64-encoded JSON. From the source (`index-source.html`):
   ```php
   $defaultdata = array("showpassword"=>"no", "bgcolor"=>"#ffffff");
   function xor_encrypt($in) {
       $key = '<censored>';
       $outText = '';
       for ($i = 0; $i < strlen($text); $i++) {
           $outText .= $text[$i] ^ $key[$i % strlen($key)];
       }
       return $outText;
   }
   // loadData: base64_decode cookie -> xor_encrypt -> json_decode
   // if showpassword == "yes", the natas12 password is printed
   ```
2. Known-plaintext attack: the default JSON is known (`{"showpassword":"no","bgcolor":"#ffffff"}`, 41 bytes) and the cookie is its XOR encryption, so XORing the two reveals the repeating key. The key is `kBSw` (4 bytes).
   - Note: the first cookie captured from the headers was garbled (URL-encoded, and an earlier copy decoded to the wrong length); capturing the `Set-Cookie` header exactly and URL-decoding it before base64-decoding gives the clean 41-byte value and the correct key.
3. Forge a new cookie with `showpassword` set to `yes`:
   ```python
   import base64
   key = b'kBSw'
   plain = b'{"showpassword":"yes","bgcolor":"#ffffff"}'
   enc = bytes(b ^ key[i % 4] for i, b in enumerate(plain))
   cookie = base64.b64encode(enc).decode()
   ```
4. Send the forged cookie:
   ```
   curl -u natas11:<password> -b "data=<cookie>" http://natas11.natas.labs.overthewire.org/
   ```
   Output:
   ```
   The password for natas12 is EAGkE8uzFTxeoTT2mMst9Xy7PX6guEng
   ```

## Result

Password for natas12: `EAGkE8uzFTxeoTT2mMst9Xy7PX6guEng` — verified by logging in as natas12 (HTTP 200).

## Practical Explanation

- **XOR with a repeating short key is broken:** if the attacker knows (or can guess) any plaintext, the key falls out by XORing ciphertext with plaintext. Here the default cookie value is public knowledge from the source.
- **Encryption without integrity is malleable:** the server decrypts and trusts whatever the cookie says, so a forged cookie with `showpassword: yes` is accepted.

## Lessons Learned

- A known-plaintext attack needs exact bytes: capture the cookie precisely (watch for URL-encoding) and verify the decoded length matches the assumed plaintext.
- When a derived key does not repeat cleanly, the captured ciphertext or the assumed plaintext is wrong — re-capture before assuming a longer key.

## Mitigation

- Do not roll your own XOR "encryption". Use authenticated encryption (e.g. AES-GCM) with a server-side secret.
- Never trust client-supplied state for authorisation decisions; keep session data server-side.
- Always add integrity (HMAC) to cookies so tampering is detected.

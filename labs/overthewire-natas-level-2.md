# OverTheWire Natas — Level 2

**Platform:** OverTheWire Natas (free web wargame — no account, no payment)
**Lab type:** Web security / directory listing and exposed files
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `http://natas2.natas.labs.overthewire.org/` (password from Level 1)

## Objective

Find the password for natas3. The page shows only a single image and no text.

## Solution

1. Log in as `natas2` (password from Level 1) and fetch the page. The only content is an image:
   ```
   <img src="files/pixel.png">
   ```
2. The image lives in a `files/` directory. Request the directory itself — directory listing is enabled:
   ```
   curl -u natas2:<password> http://natas2.natas.labs.overthewire.org/files/
   ```
   The listing shows `pixel.png` and `users.txt`.
3. Read `users.txt`:
   ```
   curl -u natas2:<password> http://natas2.natas.labs.overthewire.org/files/users.txt
   ```
   It lists several username:password pairs, including `natas3:K30JrSRHzjxq3paUQuwozY4MNvmNFyhI`.

## Result

Password for natas3: `K30JrSRHzjxq3paUQuwozY4MNvmNFyhI` — verified by logging in as natas3 (HTTP 200).

## Practical Explanation

- **Directory listing leaks files:** when a web server lists a directory's contents, every file in it becomes public, including files never linked from any page.
- **The image was a pointer:** the `files/` path in the image URL revealed the directory; the listing did the rest.

## Lessons Learned

- Follow every path in the page source — an image URL can reveal a whole directory.
- Always try requesting a directory directly; an enabled listing is a free inventory of the site.

## Mitigation

- Disable directory listing on the web server (`Options -Indexes` in Apache).
- Do not store sensitive files (user lists, backups, credentials) inside the web root.

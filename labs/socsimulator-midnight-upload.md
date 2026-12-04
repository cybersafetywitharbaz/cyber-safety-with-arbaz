# SOCSimulator Lab: Midnight Upload

- **Lab Name:** Midnight Upload
- **Platform:** SOCSimulator (free tier, real-machine lab)
- **Difficulty:** Intermediate
- **Status:** SOLVED 4 Dec 2026 — 10/10 tasks, 100% done, +50 XP, "Case closed"
- **Account:** arbazchuahan (Google sign-in, Free plan)
- **Incident:** HF-IR-0412, host hf-web-01 (10.10.15.223), track.halvorsen-freight.example

## Scenario

Late-night intrusion into the Halvorsen Freight web server hf-web-01. An external attacker got in over SSH, dropped a webshell, weakened the SSH configuration, created a backdoor admin account, and exfiltrated files — while a scheduled cleanup job kept phoning home. The investigation had to trace the full chain: entry, webshell, persistence, exfiltration, and the last way back in.

## Solution

**1. Open the case — auto-complete on opening**

**2. Entry — external SSH password login for `deploy`, 2026-12-01T02:14:09, from 203.0.113.47**

The attacker logged in with a password (not a key) from an external IP. This was the initial access — everything after it follows from this login.

**3. Failed attempts before entry — 37**

37 failed password attempts preceded the successful login: a password-guessing attack that eventually found the right password for `deploy`.

**4. Webshell — /var/www/html/uploads/pod-HF-88412.php**

After the SSH login, the attacker planted a PHP webshell in the uploads directory — a persistent web backdoor reachable over HTTP.

**5. How the shell was written — POST at 02:18:03 from 127.0.0.1**

The webshell file was written by a POST request that came from localhost (127.0.0.1) — the attacker used the compromised host itself to place the shell, a few minutes after the SSH login.

**6. SSH weakened — /etc/ssh/sshd_config.d/40-hf.conf set PasswordAuthentication yes**

The attacker changed the SSH configuration to allow password authentication, making sure password logins would keep working for the backdoor account.

**7. Backdoor admin — `svc-backup`, authorized_keys created 02:21:47**

A new admin account `svc-backup` was created with its own SSH key (`authorized_keys` timestamped 02:21:47) — a second, quieter way back in that does not need a password at all.

**8. Where does it call home — 203.0.113.86:4444**

The scheduled job `/etc/cron.d/php-sess-gc` runs `/usr/local/sbin/php-sessionclean` every 30 minutes. Reading that script on the machine (local files only) revealed a base64 value, `MjAzLjAuMTEzLjg20jQ0NDQ=`, which decodes to **203.0.113.86:4444** — the attacker's callback address. The script and the `/tmp/.X11-unix/.kworker` binary it references were NOT run, and no live outbound connection was made from the machine. The site confirmed the finding.

Note: this step was attempted twice on 2 Dec and declined (the outbound-address step could not be completed then). It was solved on 4 Dec by reading the local script only — no execution, no outbound traffic.

**9. What left — 51 signature PNGs exfiltrated**

51 signature PNG files were exfiltrated, including one 200 response of 120,460 bytes at 02:21:12.

**10. Last way back in — /home/svc-backup/.ssh/authorized_keys**

Even if the webshell is deleted and the password changed, the `svc-backup` SSH key remains — that key file is the attacker's last way back into the server. It must be removed and the account disabled.

## Confirmed findings (lab ne verify kiye)

1. Open the case — auto-complete on opening
2. Entry — external SSH password login for `deploy`, 2026-12-01T02:14:09, from 203.0.113.47
3. Failed password attempts — 37
4. Webshell — /var/www/html/uploads/pod-HF-88412.php
5. Shell written — POST 02:18:03 from 127.0.0.1
6. SSH config — /etc/ssh/sshd_config.d/40-hf.conf, PasswordAuthentication yes
7. Backdoor admin — `svc-backup`, authorized_keys 02:21:47
8. Calls home — 203.0.113.86:4444 (base64 in php-sessionclean, decoded locally)
9. Exfiltrated — 51 signature PNGs (120,460-byte 200 response at 02:21:12)
10. Last way back in — /home/svc-backup/.ssh/authorized_keys

Final page: "100% done, 10 of 10 tasks", "Case closed". Total XP after completion: **510, LVL03 Gatekeeper** (leaderboard #91 overall, #7 this week).

## Practical Explanation

- **Password guessing still works when password auth is on:** 37 failed attempts then a success for `deploy` — rate limiting and key-only SSH would have stopped this at the door.
- **One login becomes three persistences:** webshell (HTTP), PasswordAuthentication yes (SSH password), and a `svc-backup` SSH key (key-based). Removing only the webshell leaves two ways back in — incident response must enumerate ALL persistence, not just the first one found.
- **Cron is a persistence mechanism too:** a cleanup job running every 30 minutes was the callback channel. Scheduled tasks deserve the same scrutiny as user accounts — check what they run and where they connect.
- **Base64 is not encryption:** the callback address was sitting in the script as a base64 string. Decoding it locally (without running the script) gave the answer safely — never execute a suspicious script to learn what it does; read it first.
- **Localhost in the logs is a red flag, not a clean bill:** the webshell POST came from 127.0.0.1 — that means the attacker was already on the box. A local-origin request to a public upload path is attacker activity, not an internal user.

## Lessons Learned

- Trace the full chain in order — entry (SSH login) → foothold (webshell) → persistence (config + backdoor account + cron) → exfiltration (51 PNGs) → last way back in (authorized_keys). Each step's timestamp (02:14 → 02:18 → 02:21) tells the story.
- When a step is blocked, change the method, not the goal: the outbound address was found by reading the local cron script instead of tracing a live connection.
- Always check `/etc/ssh/sshd_config.d/` and `~/.ssh/authorized_keys` for every account after an SSH compromise — the backdoor account is the one the attacker counts on surviving the cleanup.
- All 5 free SOCSimulator labs are now complete (510 XP, LVL03 Gatekeeper). Next free batch: 8 Dec 2026 (2 free operations: MSSQL Brute Force, PrintNightmare).

# TryHackMe Advent of Cyber 2026 - Day 16: Footprints in the Snow

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Footprints in the Snow
- Room URL: https://tryhackme.com/room/loganalysis-aoc2026-84rlodr7fx
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-16 (Asia/Karachi)
- Topic: Log Analysis (Easy, 60 min) - "Help McSkidy trace an SSH brute-force attack through Linux authentication logs."
- Result: Room complete - 100%, 8/8 questions answered and marked Correct, 16 of 24 Advent rooms completed, Advent of Cyber Tickets 16/44, Platinum League 2,070 points (3rd), Capability Score Level 49, 15 day streak shown at time of checking (streak figure had not yet incremented in the UI). Points earned for this room alone were not shown separately, so no figure is claimed for that.
- Lab machines used (free): Free AttackBox (IP 10.49.185.18, split-screen) and free lab machine aoc2026-day16 (Target IP 10.49.128.10, hostname cort-srv). SSH login given in the room: analyst / Analyst123! (ssh analyst@10.49.128.10). No flag in this room.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Incident Detection
- Question: "I have started the machine and am ready for the next tasks!"
- Answer: No answer needed
- Status: Correct Answer (verified in room)

### Task 2: Starting From the Basics

Question 1: What UID number do you see after running the id command on the compromised host?
Answer: 1002
Status: Correct Answer (verified in room)
Note: `id` returned uid=1002(analyst) gid=1002(analyst) groups=1002(analyst),4(adm),27(sudo).

### Task 3: Threat Actor's Side

Question 1: Which tool is commonly used to brute force SSH passwords by trying many combinations?
Answer: hydra
Status: Correct Answer (verified in room)
Note: The room's illustrative example was `hydra -l it-backup -P wordlist.txt ssh://10.81.116.39` - an example, not lab data.

### Task 4: Ready to Detect

Investigation file: /var/log/auth.log.1 on the compromised host.

Question 1: Was the server actually under a brute-force attack? (Answer Format: Yea/Nay)
Answer: Yea
Status: Correct Answer (verified in room)
Note: `grep -c Failed /var/log/auth.log.1` returned 1200 - 1,200 "Failed password" lines.

Question 2: Which IP address was used for the brute-force attack?
Answer: 192.168.130.54
Status: Correct Answer (verified in room)
Note: `grep -c 192.168.130.54 /var/log/auth.log.1` returned 2248 lines from the attacker IP.

Question 3: Which users were targeted by the brute-force attack? List them in alphabetical order.
Answer: it-admin, it-backup, it-support
Status: Correct Answer (verified in room)
Note: Line counts in the log: it-admin 648, it-backup 657, it-support 603 (counts include the paired "Invalid user" lines for the two non-existent accounts).

Question 4: Which of the user accounts actually exists on the system?
Answer: it-support
Status: Correct Answer (verified in room)
Note: `id it-support` returned uid=1001(it-support); `id it-admin` and `id it-backup` both returned "no such user".

Question 5: When was the active user's password first cracked during the brute-force attack? (Answer Format: YYYY-MM-DD HH:MM:SS)
Answer: 2026-07-28 10:27:29
Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan after the Day 16 unlock (9:00 PM PKT). Day 16, "Footprints in the Snow" (Log Analysis), was available. Joined the room, started the free lab machine aoc2026-day16 (10.49.128.10) and the free AttackBox, then SSHed in with the room credentials:

```
ssh analyst@10.49.128.10
```

Task 2: ran `id` on the compromised host (cort-srv):

```
uid=1002(analyst) gid=1002(analyst) groups=1002(analyst),4(adm),27(sudo)
```

So the analyst UID is 1002. The adm group membership is what lets this account read the authentication logs.

Task 3 covered the attacker's side: Hydra is the classic tool for SSH password brute-forcing, trying username/password combinations from a wordlist until one succeeds.

Task 4 was the detection work in /var/log/auth.log.1:

```
grep -c Failed /var/log/auth.log.1
1200

grep Failed /var/log/auth.log.1 | head -3
2026-07-28T10:24:36.798886+00:00 cort-srv sshd[2036]: Failed password for invalid user it-admin from 192.168.130.54 port 49902 ssh2
2026-07-28T10:24:36.837897+00:00 cort-srv sshd[2038]: Failed password for invalid user it-admin from 192.168.130.54 port 49910 ssh2
2026-07-28T10:24:36.841178+00:00 cort-srv sshd[2037]: Failed password for invalid user it-admin from 192.168.130.54 port 49903 ssh2

grep -c 192.168.130.54 /var/log/auth.log.1
2248

id it-support
uid=1001(it-support) gid=1001(it-support) groups=1001(it-support)

id it-admin
id: 'it-admin': no such user

id it-backup
id: 'it-backup': no such user

grep Accepted /var/log/auth.log.1
2026-07-28T10:27:29.630578+00:00 cort-srv sshd[2036]: Accepted password for it-support from 192.168.130.54 port 50260 ssh2
2026-07-28T10:34:00.742491+00:00 cort-srv sshd[2355]: Accepted password for it-support from 192.168.130.54 port 50600 ssh2
```

Timeline reconstructed from the log: a Hydra-style SSH brute force from 192.168.130.54 started 2026-07-28 10:24:36 UTC against it-admin, it-backup and it-support, with 1,200 failed attempts. Only it-support actually exists on the system (uid 1001); the other two were invalid users. The it-support password was first cracked at 2026-07-28 10:27:29 UTC (source port 50260), with a second successful login at 10:34:00 UTC (port 50600). After the final answer the room showed 100% complete, 8/8 correct, and the Advent page showed 16/24 rooms completed.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: 1002
- Task 3 Q1: hydra
- Task 4 Q1: Yea
- Task 4 Q2: 192.168.130.54
- Task 4 Q3: it-admin, it-backup, it-support
- Task 4 Q4: it-support
- Task 4 Q5: 2026-07-28 10:27:29

## Lessons learned
- Linux authentication logs (/var/log/auth.log) are the first place to look for SSH attacks: "Failed password", "Invalid user" and "Accepted password" lines tell the whole story.
- Volume is the brute-force signal: 1,200 failed logins from one IP (192.168.130.54, 2,248 log lines) in minutes is not a user mistyping a password.
- Attackers guess usernames too: two of the three targeted accounts (it-admin, it-backup) did not even exist - "invalid user" lines reveal that, and `id <user>` confirms which accounts are real.
- The critical moment in the log is the first "Accepted password" from the attacker IP - that timestamp (2026-07-28 10:27:29 UTC) marks when the account was compromised, and a second accepted login minutes later shows the attacker returning.
- SOC detection basics: alert on repeated SSH failures from a single source, successful login after many failures, and logins for invalid users; defences include key-only SSH, fail2ban/rate limiting, MFA and strong passwords.

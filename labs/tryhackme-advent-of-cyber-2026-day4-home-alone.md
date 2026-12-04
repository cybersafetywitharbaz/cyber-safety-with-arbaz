# TryHackMe Advent of Cyber 2026 - Day 4: /home Alone

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: /home Alone
- Room URL: https://tryhackme.com/room/linuxcli-aoc2026-h0bct7wopg
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-04 (Asia/Karachi)
- Result: Room complete - Completed tasks: 3, Points earned: 8, Streak: 3, 4 of 24 rooms completed, Silver League 272 points
- Flag: THM{m3rry_chr1stm4s_mcsk1dy}

## Tasks and questions

### Task 1: Introduction
- No question. Marked as complete.

### Task 2: /home Alone - Linux CLI
Question: What is the secret revealed in the script file?
Answer: THM{m3rry_chr1stm4s_mcsk1dy}
Status: Correct Answer (verified in room)

### Task 3: Epilogue
- No question. Marked as complete.

## Walkthrough

Started the free lab machine in the room (no AttackBox, no payment). Logged in as mcskidy on ECTO1-WEB.

Commands executed in the VM terminal:

```
pwd
# /home/mcskidy

ls
# notes.txt

whoami
# mcskidy

hostname
# ECTO1-WEB

uptime -p
# up 396 days, 22 hours, 24 minutes (at time of check)

cat notes.txt
# McSkidy's notes: ECTO-1 site is in /var/www/ecto1
# scripts: call-ecto1.sh, quotes.txt
# if ECTO-1 is down, check apache2 / systemctl status

lsb_release -a
# Distributor ID: Ubuntu
# Description: Ubuntu 24.04.2 LTS
# Release: 24.04
# Codename: noble

free -h
# Mem: total 3.8Gi, used 1.1Gi, free 162Mi, shared 20Mi, buff/cache 2.9Gi, available 2.7Gi
# Swap: 0B

df -h
# /dev/sda1 31G 8.0G 21G 28% /
# tmpfs 392M 1.6M 390M 1% /run
# tmpfs 2.0G 0 2.0G 0% /dev/shm
# tmpfs 5.0M 0 5.0M 0% /run/lock
# efivarfs 256K 4.6K 251K 2% /sys/firmware/efi/efivars
# /dev/sda15 105M 6.1M 99M 6% /boot/efi
# tmpfs 392M 96K 392M 1% /run/user/1000

systemctl status
# State: running, Jobs: 0 queued, Failed: 0 units
# Since Sat 2025-11-08 02:15:16 UTC; 12 months 26 days ago
# systemd 255.2-2ubuntu8.14, Tainted: unmerged-bin
# Services included apache2.service, chrony, cron, dbus, getty, irqbalance, multipathd, polkit, rsyslog, systemd-journald
# (exited pager with q)

cd /var/www/
ls
# html

cd ecto1
ls
# call-ecto1.sh
# quotes.txt

cat call-ecto1.sh
# Bash CGI chatbot script. CLI mode prompts:
# ECTO1 - type a message (Ctrl+C to quit):
# Its reply function checks input (lowercased) against:
# (secret|code|password|christmas|xmas|santa|holiday|winter)

grep -i secret call-ecto1.sh
# Revealed the keyword-matching line above, confirming a trigger word would reveal the secret.

bash call-ecto1.sh
# ECTO1 - type a message (Ctrl+C to quit):
secret
# Secret code: THM{m3rry_chr1stm4s_mcsk1dy}
```

Submitted THM{m3rry_chr1stm4s_mcsk1dy} in Task 2 and it was accepted as Correct Answer. Marked Task 1 and Task 3 complete. Room congratulations page confirmed completion.

## Flag
THM{m3rry_chr1stm4s_mcsk1dy}

# TryHackMe — Advent of Cyber 2026, Day 1: "Who's Home?" (User Accounts)

- **Room:** https://tryhackme.com/room/useraccounts-aoc2026-cynuneio91
- **Status:** 100% complete, 10/10 questions correct — solved 2 Dec 2026
- **Difficulty:** Easy (Beginner, Windows fundamentals)

## What the room taught

Windows user-account fundamentals: an operating system sits between hardware and
applications, local users and groups control access, the **Administrators** group
has full control, and **Event Viewer** logs security events — Event ID **4720** =
a user account was created, **4624** = a successful logon (Logon Type 10 =
remote logon).

## How it was solved

The Wareville Workstation (ElfOS static site) listed these local users:
Administrator, betti_user (Betti Dangs), buzz, Guest (disabled), holly,
McSkidy_Admin, svc_backup, vihari. The Administrators group held:
Administrator, betti_user, McSkidy_Admin, vihari.

Event Viewer, filtered by 4720 (account creation):
- vihari created buzz on 30/11
- Administrator created betti_user on 29/11 23:47
- vihari created holly on 18/11

Event Viewer, filtered by 4624 (successful logon) for the night window
30 Nov 18:00 – 1 Dec 08:00:
- betti_user — remote logon 01/12 03:12
- svc_backup — service logon 01/12 02:00
- vihari — remote logon 30/11 22:15

The Notice Board and Mail gave everyone else an alibi: Buzz is the new intern
(first week), backups run nightly at 2am (explains svc_backup), the built-in
Administrator is emergencies-only yet logged in 29/11 23:41/23:52 around
betti_user's creation, Holly is off until 2 Jan, and Vihari (Employee of the
Month) will log in remotely over the holidays (explains vihari).

betti_user had no alibi, was newly created by Administrator, was in the
Administrators group, and logged in remotely at 03:12 — the imposter.
Disabling betti_user (Local Users and Groups → betti_user → "Account is
disabled") gave the flag.

## Answers

- What tells the hardware what to do? — **operating system**
- Group with full control — **Administrators**
- Tool showing a record of events — **Event Viewer**
- Event ID for a successful login — **4624**
- Employee of the Month — **Vihari**
- New intern — **Buzz**
- Flag — **THM{b3tt1_d4ngs_l0ck3d_0ut}**

## Lesson learned

Audit Windows accounts, groups and Event Viewer (4720/4624) logs to expose
rogue admin accounts and disable them.

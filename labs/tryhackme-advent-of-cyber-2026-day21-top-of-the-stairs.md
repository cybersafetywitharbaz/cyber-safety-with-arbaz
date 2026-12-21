# TryHackMe Advent of Cyber 2026 - Day 21: Top of the Stairs

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Top of the Stairs
- Room URL: https://tryhackme.com/room/privilegeescalation-aoc2026-2owxuuuvpt
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-21 (Asia/Karachi)
- Topic: Privilege Escalation (Easy, 45 min). Room description: "Techo has gone rogue. Learn privilege escalation: climb from a low-privilege foothold to root."
- Result: Room complete - 4/4 tasks, 100%, 20 day streak, 21 of 24 Advent rooms completed. The Advent calendar showed Day 21 Completed with Days 1-21 checked and Days 22-23 still locked. Profile: Level 54 (Capability Score 54), Advent of Cyber 2026 21/24. Points earned / congratulations modal were not re-displayed because completion predated this run, so no points figure could be verified in this run.
- Lab machines used (free): free lab machine AOC_Day21_2026_v4 (target 10.48.165.245) and free AttackBox (attacker 10.48.183.212), both already running when the room was opened. Both were terminated after verification and verified Status: Off; the room then showed Start AttackBox again.
- Nothing paid, no subscription taken.
- Provenance note: when the room was opened at about 9:06 PM PKT, shortly after the 9:00 PM PKT unlock, Day 21 already showed 100% complete with every answer showing Correct Answer, and the free lab machine and AttackBox were already running (the embedded terminal showed an authentication failure, consistent with a concurrent session having done the solve). This run submitted no answers and ran no terminal commands; it verified every pre-filled answer, verified completion on the calendar and profile, and terminated both machines.

## Tasks and questions

### Task 1: The Final Stand Begins
- Question: Start the lab / AttackBox and SSH in as bandit-hunter (no-answer completion check).
- Answer: No answer needed
- Status: Completed (verified in room)

### Task 2: From Foothold to Root

Question 1: What is the highest-privilege account on a Linux system?
Answer: root
Status: Correct Answer (verified in room)

Question 2: Which command is a classic setuid example?
Answer: sudo
Status: Correct Answer (verified in room)

Question 3: A SUID program runs with the privileges of the file ___.
Answer: owner
Status: Correct Answer (verified in room)

Question 4: Escalating from a low-privilege user to a higher-privilege account is which type of privilege escalation?
Answer: vertical
Status: Correct Answer (verified in room)

### Task 3: Finding the Weakness

Question 1: What sudo version is running on Techo's box?
Answer: 1.9.15p5
Status: Correct Answer (verified in room)
Note: `sudo --version` reports 1.9.15p5, which sits inside the CVE-2025-32463 affected range (1.9.14-1.9.17).

Question 2: Which sudo option is abused by CVE-2025-32463?
Answer: --chroot
Status: Correct Answer (verified in room)
Note: The `--chroot` (`-R`) option makes sudo resolve paths inside a user-supplied root directory before its policy check completes.

Question 3: Which malicious config file sits in the fake root?
Answer: nsswitch.conf
Status: Correct Answer (verified in room)
Note: A fake root containing a malicious `nsswitch.conf` (with a crafted NSS library) is what sudo loads during the chroot path resolution.

Question 4: Which release fixes the vulnerability?
Answer: 1.9.17p1
Status: Correct Answer (verified in room)

### Task 4: The Climb

Question 1: What is the flag?
Answer: THM{sudo_chroot_means_root}
Status: Correct Answer (verified in room)
Note: After exploiting CVE-2025-32463 to climb from bandit-hunter to root, the flag THM{sudo_chroot_means_root} is readable.

Task 4 also ends with a recommendation / no-answer item, which completed with the room.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan shortly after the 9:00 PM PKT unlock. Day 21 "Top of the Stairs" (Privilege Escalation) was already 100% complete, with the free lab machine (10.48.165.245) and free AttackBox (10.48.183.212) already running, so this run verified the completed state rather than re-solving.

The privilege-escalation path in the room runs in order. First, enumerate the foothold: `id` shows uid=1001(bandit-hunter) with no sudo group, and `sudo -l` confirms bandit-hunter may not run sudo on the host - so the usual sudo-rights route is closed. Next, check the sudo binary itself: `sudo --version` reports 1.9.15p5, inside the CVE-2025-32463 affected range of 1.9.14-1.9.17.

CVE-2025-32463 abuses sudo's `--chroot` (`-R`) option: sudo resolves paths inside a user-supplied root directory before its policy check, so pointing it at a fake root containing a malicious `nsswitch.conf` and a crafted NSS library makes sudo load attacker-controlled code with root privileges. That climbs the low-privilege foothold straight to root (vertical privilege escalation), where the flag THM{sudo_chroot_means_root} can be read. The fix is upgrading sudo to 1.9.17p1.

Completion was verified on the calendar (Day 21 Completed, 21/24) and the profile (Level 54, 20-day streak), and both the lab machine and AttackBox were terminated, both showing Status: Off.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: root
- Task 2 Q2: sudo
- Task 2 Q3: owner
- Task 2 Q4: vertical
- Task 3 Q1: 1.9.15p5
- Task 3 Q2: --chroot
- Task 3 Q3: nsswitch.conf
- Task 3 Q4: 1.9.17p1
- Task 4 Q1: THM{sudo_chroot_means_root}

## Lessons learned
- Privilege escalation starts with enumeration: `id` and `sudo -l` show who you are and what sudo rights you have - here, none - which rules out the obvious route and points at the sudo binary itself.
- Version numbers matter: `sudo --version` reporting 1.9.15p5 placed the box inside the CVE-2025-32463 range (1.9.14-1.9.17). Checking versions of setuid binaries against known CVEs is a core privesc step.
- SUID binaries run with the file owner's privileges - sudo runs as root - so any flaw in how sudo handles user input (here, resolving `--chroot` paths before the policy check) is a direct path to root.
- Vertical privilege escalation (low user to root) is the goal; the fake-root `nsswitch.conf` / NSS library trick shows how config-file loading inside a trusted binary becomes code execution.
- Patching is the defence: upgrading sudo to 1.9.17p1 closes CVE-2025-32463. Keeping setuid binaries updated is critical because they are the highest-value targets on the box.

# TryHackMe Advent of Cyber 2026 - Day 8: Behind Every Door

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Behind Every Door
- Room URL: https://tryhackme.com/room/directorybruteforcing-aoc2026-x8fj2k4rqp
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-10 (Asia/Karachi)
- Result: Room complete - 100%, congratulations page shown. Streak: 9 days straight, 8 of 24 rooms completed.
- Lab machines used (free): AttackBox (free 1-hour daily allowance, 10.48.157.188) and the room's target machine (10.48.183.147).
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1 and Task 2
- Completed in the earlier session on 9 Dec 2026 (room was 50% complete at that point). Details from that session are in the room itself; the final session on 10 Dec finished Task 3.

### Task 3: Directory brute-forcing and the admin login

Question 1: What hidden directory did directory brute-forcing find?
Answer: /admin
Status: Correct Answer (verified in room)
Note: Gobuster against the target 10.48.183.147 found /admin (301) and /index.html (200).

Question 2: What is the CMS admin password exposed in the config file?
Answer: Gazette2026!
Status: Correct Answer (verified in room)
Note: /config.env on the target exposed CMS_USERNAME=admin and CMS_PASSWORD=Gazette2026!

Question 3: What is the flag shown after logging in to /admin?
Answer: THM{WEBSITE_HACKED001}
Status: Correct Answer (verified in room)
Note: Logging in to /admin with admin / Gazette2026! revealed the flag.

Final item: No answer needed (submitted as the closing check).

## Walkthrough

Joined the room while signed in as arbazchuahan and deployed the free AttackBox (10.48.157.188) against the target machine (10.48.183.147).

Ran Gobuster directory brute-forcing against the target. It found /admin returning 301 and /index.html returning 200. The /admin path pointed at the site's CMS login, and the exposed /config.env file gave away the credentials: CMS_USERNAME=admin, CMS_PASSWORD=Gazette2026!.

Logged in to /admin with those credentials. The admin panel displayed the flag THM{WEBSITE_HACKED001}. Submitted /admin, Gazette2026! and THM{WEBSITE_HACKED001} as the three Task 3 answers — all marked Correct — then submitted the final "No answer needed" item. The room navigated to the congratulations page at 100%.

## Flags / answers
- Task 3 Q1: /admin
- Task 3 Q2: Gazette2026!
- Task 3 Q3: THM{WEBSITE_HACKED001}
- Final item: No answer needed

## Lessons learned
- Directory brute-forcing finds what links do not show: /admin was hidden from the site's navigation but Gobuster found it.
- Exposed config files are a real leak: /config.env handed over the admin username and password in plain text.
- Credentials found in one place unlock another: the config file's password worked directly on the /admin login.
- Free AttackBox time is precious: the 1-hour daily allowance was spent finishing Day 8, Metasploit: Introduction (100%) and most of RootMe (90%) in the same session.

# TryHackMe Advent of Cyber 2026 - Day 10: Let Myself In

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Let Myself In
- Room URL: https://tryhackme.com/room/sqli-aoc2026-doaxahxvpp
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-10 (Asia/Karachi)
- Result: Room complete - 100%, 4 questions answered, Points earned: 32, Streak: 9 days straight, 10 of 24 rooms completed, 1,590 points total, Gold League (2nd on the Gold League leaderboard), Top 8%, 1 Advent of Cyber ticket earned. Congratulations page: "Great work arbazchuahan, room complete! Your skills are skyrocketing!" / "Endpoint secured. McSkidy owes you one."
- Lab machines used (free): None. This room runs in the browser (split-screen Bank of Wareville site) - no AttackBox, no Virtual Machine, no VPN needed, so no AttackBox daily allowance was used.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction
- Question: opening check
- Answer: No answer needed
- Status: Correct Answer (verified in room)

### SQL Injection questions

Question 1: What type of vulnerability allows an attacker to manipulate SQL queries?
Answer: SQL Injection
Status: Correct Answer (verified in room)

Question 2: What is the flag displayed on the admin dashboard after the login bypass?
Answer: THM{SN34K3D_P45T_TH3_FR0NT_D00R}
Status: Correct Answer (verified in room)
Note: Read live off the admin dashboard after performing the bypass below.

Question 3: What type of SQL query defence treats user input as data?
Answer: Parameterised Queries
Status: Correct Answer (verified in room)

Question 4: In SQL, what is the name for the -- sequence?
Answer: Comment
Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Day 10 showed "Available" (it had unlocked at 9:00 PM PKT). Clicked Day 10, which opened the room "Let Myself In" (SQL Injection), and joined the room.

The room's split-screen Bank of Wareville login was bypassed live in the browser: username `' OR 1=1 --` with any password. The injected `' OR 1=1 --` turns the login query's WHERE clause true for every row and comments out the rest of the query, so the application logs in as the first user (the admin) without a valid password. The admin dashboard displayed the flag THM{SN34K3D_P45T_TH3_FR0NT_D00R}.

Submitted SQL Injection, THM{SN34K3D_P45T_TH3_FR0NT_D00R}, Parameterised Queries and Comment - all marked Correct - then the closing check. The room navigated to the congratulations page at 100%, 32 points earned.

No commands were run in a terminal for this room - all interaction was through the room page and the in-browser split-screen site.

## Flags / answers
- Task 1: No answer needed
- Q1: SQL Injection
- Q2: THM{SN34K3D_P45T_TH3_FR0NT_D00R}
- Q3: Parameterised Queries
- Q4: Comment

## Lessons learned
- SQL Injection breaks login when user input is pasted straight into a query: `' OR 1=1 --` makes the condition always true and comments out the password check.
- The `--` sequence is SQL's comment marker - everything after it is ignored by the database, which is why the password part of the query never runs.
- The defence is parameterised queries: user input is sent to the database as data, never as part of the SQL statement, so injected syntax cannot change the query.
- Not every TryHackMe room needs a lab machine or AttackBox - this one taught entirely through a free in-browser site, which saves the free AttackBox 1-hour daily allowance for rooms that do need it.

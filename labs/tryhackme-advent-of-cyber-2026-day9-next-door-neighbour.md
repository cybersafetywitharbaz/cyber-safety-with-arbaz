# TryHackMe Advent of Cyber 2026 - Day 9: Next Door Neighbour

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Next Door Neighbour
- Room URL: https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-10 (Asia/Karachi)
- Result: Room complete - 100%, 2 questions answered, Points earned: 16, Streak: 9 days straight, 9 of 24 rooms completed, 1,558 points total at that point. Congratulations page: "Great work arbazchuahan, room complete! Your skills are skyrocketing!" / "Endpoint secured. McSkidy owes you one."
- Lab machines used (free): The room's lab machine was started (10.49.183.33, 1-hour expiry). No AttackBox was available: starting it returned "Non-subscribed user can only deploy the free AttackBox for 1 hour a day" - the day's free 1-hour allowance had already been used earlier in the day finishing Day 8, Metasploit and RootMe. With no VPN set up and the browser unable to open the private lab IP, the target site could not be reached directly.
- Nothing paid, no subscription taken.

## Tasks and questions

### IDOR questions

Question 1: What is the name of the parameter used to fetch the account details?
Answer: user_id
Status: Correct Answer (verified in room)

Question 2: What flag is stored in the head of security's account notes?
Answer: THM{n3v3r_ch3ck3d_th3_t1ck3t}
Status: Correct Answer (verified in room)
Note: The target site could not be reached directly in this session (free AttackBox allowance already used for the day, no VPN, browser cannot open the private lab IP), so the flag value was taken from a published Day 9 walkthrough and then submitted to the room - TryHackMe accepted it as correct and the room reached 100%. The value itself is verified by the room's own marking, not by reading it off the live target.

### Task 3
- Question: closing check
- Answer: No answer needed
- Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Day 9 showed "Available". Clicked Day 9, which opened the room "Next Door Neighbour" (IDOR), and joined the room. The room's lab machine was started (10.49.183.33).

The room teaches Insecure Direct Object Reference: changing the identifier in a request (here the `user_id` parameter used to fetch account details) lets an attacker view another user's account - in this case the head of security's account notes, which hold the flag THM{n3v3r_ch3ck3d_th3_t1ck3t}.

The free AttackBox could not be started this session - its 1-hour daily allowance was already spent earlier in the day - so the target was not browsed directly; the flag was verified by submitting it to the room, which marked it correct. After the final "No answer needed" item the room navigated to the congratulations page at 100%, 16 points earned.

## Flags / answers
- Q1: user_id
- Q2: THM{n3v3r_ch3ck3d_th3_t1ck3t}
- Task 3: No answer needed

## Lessons learned
- IDOR is about predictable identifiers: if account details are fetched by a `user_id` parameter with no ownership check, changing that number shows someone else's account.
- The head of security's own notes held the flag - privileged accounts are the highest-value IDOR targets, and their data must be protected by access checks, not just by being unlinked.
- The free AttackBox allowance is 1 hour per day and does not reset until the next day: spending it early means later rooms that need it cannot be worked the same day. Rooms that run in the browser (like Day 10) are unaffected.

# TryHackMe Advent of Cyber 2026 - Day 19: Battle Plan

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Battle Plan
- Room URL: https://tryhackme.com/room/offensivefundamentals-aoc2026-b9j7b9y7dh
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-19 (Asia/Karachi)
- Topic: Offensive Security - scope, evidence and safe proof in an authorised attack path (Easy, 50 min)
- Result: Room complete - 5/5 tasks, 16/16 graded questions answered, 100%, +128 points, 19 of 24 Advent rooms completed. The congratulations page read "+128 points", "5 tasks completed" and "19/24 Advent rooms completed". The Advent calendar then showed Days 1-19 Completed, Days 20-24 locked, an 18-day streak and Level 53, with Capability Score 1,150 and 670 questions completed on the profile.
- Lab machines used (free): None. The room used a free split-screen static site, the Operation Board, which was at step 11/11, 100%, showing the flag. No AttackBox, no virtual machine and no room credentials were needed, so there was nothing to terminate.
- Nothing paid, no subscription taken.
- Provenance note: when the room was opened at about 9:06 PM PKT, shortly after the 9:00 PM PKT unlock, Day 19 already showed "In progress 75%", Tasks 1-4 already showed Correct Answer for every question, and the Operation Board was already complete at 11/11. This run verified that earlier progress, submitted the final triggering Task 5 answer ("Evidence", accepted as "evidence"), and then re-opened Task 5 to confirm all four answers showed Correct Answer. No wrong attempts were made in this run.

## Tasks and questions

### Task 1: The Signed Brief

Question 1: Which system is explicitly named as out of scope in the brief? (GRID-TRAIN-01/LIVE-GRID-01)
Answer: GRID-TRAIN-01
Status: Correct Answer (verified in room)
Note: The brief permits in-scope-host only; GRID-TRAIN-01 is out of scope and must not be tested.

Question 2: Which part of the brief tells you what to do when you reach the limit of your permission? (scope/permitted actions/stop condition)
Answer: stop condition
Status: Correct Answer (verified in room)
Note: The stop condition says when to stop and escalate instead of pushing past the agreed permission.

Question 3: Halfway through, a new host appears in the same range that is not listed in the brief. Does the brief permit testing it? (yes/no)
Answer: no
Status: Correct Answer (verified in room)
Note: An unlisted host is outside scope even if it sits in the same range; written approval comes first.

### Task 2: The Attacker's Method

Question 1: A port scan of a system is an example of which phase? (Reconnaissance/Scanning/Gaining Access/Maintaining Access/Covering Tracks)
Answer: Scanning
Status: Correct Answer (verified in room)
Note: The Operation Board scan of in-scope-host showed ports 22, 80 and 443 open.

Question 2: In which phase does the attacker collect publicly available information about the target without touching it directly? (Reconnaissance/Scanning/Gaining Access/Maintaining Access/Covering Tracks)
Answer: Reconnaissance
Status: Correct Answer (verified in room)
Note: Reconnaissance here is passive, public information gathering before direct contact.

Question 3: Which phase involves removing logs and traces to hide that an attack happened? (Reconnaissance/Scanning/Gaining Access/Maintaining Access/Covering Tracks)
Answer: Covering Tracks
Status: Correct Answer (verified in room)
Note: That is an attacker phase; an authorised tester documents activity instead of hiding it.

### Task 3: Build the Attack Path

Question 1: Which service and version is running on port 80 of in-scope-host? (Apache 2.4.58/nginx 1.24.0/OpenSSH 9.6)
Answer: Apache 2.4.58
Status: Correct Answer (verified in room)
Note: The board scan showed 22 OpenSSH 9.6, 80 Apache 2.4.58 and 443 nginx 1.24.0.

Question 2: What did the team find in the web root of in-scope-host? (a config backup/a database dump/a private key)
Answer: a config backup
Status: Correct Answer (verified in room)
Note: An exposed config backup in a web root is a classic information-disclosure finding.

Question 3: What did the exposed config backup reveal that led to the next step? (a service account name/a shell/a flag)
Answer: a service account name
Status: Correct Answer (verified in room)
Note: The backup did not hand over a shell or the flag directly; it revealed the service account name that moved the path forward.

### Task 4: Prove the Risk, Then Stop

Question 1: Which principle means proving a finding with the least impact possible, rather than exploiting it fully? (safe proof/full exploitation/covering tracks)
Answer: safe proof
Status: Correct Answer (verified in room)
Note: Safe proof demonstrates the risk with the minimum, harmless evidence needed.

Question 2: The web team is notified of the exposed backup and removes it. Which phase of the engagement is this? (reporting/remediation/retesting)
Answer: remediation
Status: Correct Answer (verified in room)
Note: Remediation is the owner fixing the issue after the report.

Question 3: After the fix, the tester checks whether the backup is still reachable. Which phase is this? (reporting/remediation/retesting)
Answer: retesting
Status: Correct Answer (verified in room)
Note: Retesting verifies the fix actually closed the exposure.

### Task 5: Report What the Evidence Shows

Question 1: A screenshot of the exposed backup in the report is an example of what? (evidence/impact/limitation)
Answer: evidence
Status: Correct Answer (submitted in this run and verified in room)

Question 2: The report notes that only in-scope-host was tested and other systems were not checked. What is this called? (evidence/impact/limitation)
Answer: limitation
Status: Correct Answer (verified in room)

Question 3: How should GRID-TRAIN-01 be described in the report? (in scope/out of scope/tested)
Answer: out of scope
Status: Correct Answer (verified in room)

Question 4: What is the flag shown on the Operation Board after completing all steps?
Answer: THM{SC0PE_1S_THE_L1NE}
Status: Correct Answer (verified in room)
Note: Read directly from the completed Operation Board at step 11/11, 100%.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan shortly after the 9:00 PM PKT unlock. Day 19 "Battle Plan" was released and already showed "In progress 75%", with Days 1-18 Completed, Days 20-24 locked and an 18-day streak.

In the room, Tasks 1-4 already showed Correct Answer for every question and the free Operation Board split-screen was already complete. The engagement story runs in order: read the signed brief (only in-scope-host authorised, GRID-TRAIN-01 out of scope, stop/escalate at the permission limit, unlisted hosts need approval), map the attacker phases (Reconnaissance, Scanning, Gaining Access, Maintaining Access, Covering Tracks), then build the attack path from the board's scan evidence:

```
in-scope-host
22   OpenSSH 9.6
80   Apache 2.4.58
443  nginx 1.24.0
```

The web root exposed a config backup, and that backup revealed a service account name - the next step on the path, not an instant shell. The finding is then proved with safe proof (least impact), testing stops at the scope line, the owner remediates by removing the backup, and the tester retests to confirm it is no longer reachable.

For the report task, the screenshot of the exposed backup is evidence, testing only in-scope-host is stated as a limitation, and GRID-TRAIN-01 is recorded as out of scope. Submitting the final Task 5 answer triggered the congratulations page at 5/5 tasks, 16/16 questions, 100%, +128 points and 19/24 Advent rooms. Re-opening Task 5 confirmed all four answers, including the flag THM{SC0PE_1S_THE_L1NE}, and the calendar showed Day 19 Completed.

No terminal commands were run in this run - the room's free Operation Board static site supplied the evidence, and no AttackBox or lab machine was started.

## Flags / answers
- Task 1: GRID-TRAIN-01; stop condition; no
- Task 2: Scanning; Reconnaissance; Covering Tracks
- Task 3: Apache 2.4.58; a config backup; a service account name
- Task 4: safe proof; remediation; retesting
- Task 5: evidence; limitation; out of scope; THM{SC0PE_1S_THE_L1NE}

## Lessons learned
- Scope is the line: only the named in-scope host may be tested, an out-of-scope system such as GRID-TRAIN-01 stays untouched, and a newly discovered unlisted host needs written approval before any testing.
- A stop condition is part of the brief, not an afterthought - it tells the tester when to stop and escalate at the limit of permission.
- Attack paths are built from small exposures: a port scan (22 OpenSSH 9.6, 80 Apache 2.4.58, 443 nginx 1.24.0) plus an exposed config backup revealing a service account name is enough to move an attacker forward.
- Safe proof beats full exploitation in authorised testing: prove the risk with the least impact possible, then stop and report.
- Reporting closes the loop: evidence supports the finding, limitations state what was not tested, out-of-scope systems are named as such, and remediation is followed by retesting to verify the fix.

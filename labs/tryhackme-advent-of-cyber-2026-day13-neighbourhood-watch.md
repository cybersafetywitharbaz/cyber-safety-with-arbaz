# TryHackMe Advent of Cyber 2026 - Day 13: Neighbourhood Watch

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Neighbourhood Watch
- Room URL: https://tryhackme.com/room/socfundamentals-aoc2026-ta70kvk9k1
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-13 (Asia/Karachi)
- Topic: SOC Fundamentals (Easy, 35 min) - "Wareville has gone dark, but McSkidy's SOC is still online. Read the records, separate expected activity from what needs attention, and leave a clear hand-off."
- Result: Room complete - 100%, 15/15 questions answered, all Correct on the first attempt, 5 tasks completed, Points earned: 120, Streak: 12 days, 13 of 24 rooms completed, 1 Advent of Cyber Ticket earned, Gold League rank 2 with 1,870 points total. Congratulations page: "Room complete!" / "You completed Neighbourhood Watch." / "Your streak survived the blackout." Advent page verified after completion: Days 1-13 all Completed; Day 14 "The Pickpocket" (Malware Awareness) locked until Mon 14 Dec 2026 9:00 PM PKT (4pm GMT).
- Lab machines used (free): None. This room ran entirely through the free split-screen "Wareville Watch" site (View Site) - no lab machine, no AttackBox and no VPN were needed, so the free AttackBox daily allowance was untouched and there was nothing to terminate.
- Flag obtained live in the room from the Wareville Watch hand-off - no walkthrough was consulted.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: The Night Watch Begins

Question 1: What is the source of the activity?
Answer: SCHOOL-LAPTOP-03
Status: Correct Answer (verified in room, first submission)
Note: In-site Checkpoint 1 "Read the record" showed 04:12 SCHOOL-LAPTOP-03 -> school.wareville.local, "Activity recorded". Feedback: "Correct. The source is the device that sent the activity."

Question 2: What is the destination of the activity?
Answer: school.wareville.local
Status: Correct Answer (verified in room, first submission)
Note: Feedback: "Correct. The destination is where the activity was sent."

### Task 2: Follow the Logs

Question 1: What system brings logs together so analysts can search them?
Answer: SIEM
Status: Correct Answer (verified in room, first submission)

Question 2: Logs recorded on a device itself are which kind of log source?
Answer: host
Status: Correct Answer (verified in room, first submission)
Note: Host sources (recorded on the device itself) vs network sources (recorded by network devices).

Question 3: What turns matching events into alerts?
Answer: detection rules
Status: Correct Answer (verified in room, first submission)

Question 4: What is one timestamped record of activity called?
Answer: log
Status: Correct Answer (verified in room, first submission)

### Task 3: Context Changes the Story

Question 1: A single recorded activity is called an ____.
Answer: event
Status: Correct Answer (verified in room, first submission)

Question 2: Which context showed the overnight backup was expected?
Answer: maintenance schedule
Status: Correct Answer (verified in room, first submission)
Note: The 02:15 backup matched the maintenance schedule, so it was expected activity, not an incident.

Question 3: Does the failed login prove that the employee's account was compromised?
Answer: No
Status: Correct Answer (verified in room, first submission)
Note: A failed login is a lead to check, not proof of compromise.

In-site Checkpoint 3 "Open alert queue" then showed three alerts: 02:15 "Backup completed" (Low, expected), 04:12 "New device seen" (Medium), and 08:14 "Heartbeat stopped" (Critical, GRID-TRAIN-01). The backup alert was closed as "Expected activity" - "Alert closed. Expected activity does not need escalation." - then "Investigate the blackout".

### Task 4: The Alert That Matters

Question 1: Which source IP did GRID-TRAIN-01 contact?
Answer: 10.10.24.19
Status: Correct Answer (verified in room, first submission)

Question 2: What happened one minute after the third connection?
Answer: heartbeat stopped
Status: Correct Answer (verified in room, first submission)

Question 3: What did the SOC do with the alert after reviewing the evidence?
Answer: Escalate for investigation
Status: Correct Answer (verified in room, first submission)
Note: Checkpoint 4 timeline for GRID-TRAIN-01: connections at 08:07, 08:10 and 08:13 to the unapproved destination 10.10.24.19 ("Destination not on approved list"), then 08:14 "Heartbeat stopped / Controller stopped sending its heartbeat". The 08:13 connection and 08:14 heartbeat records were pinned as evidence ("Evidence pinned 2/2"), then "Escalate for investigation" - "Alert escalated. You kept the facts, the context and the uncertainty together."

### Task 5: Leave a Clear Hand-Off

Question 1: If a signal still needs checking, it is still a ____.
Answer: lead
Status: Correct Answer (verified in room, first submission)

Question 2: Does the evidence prove the HopHop van caused the blackout?
Answer: No
Status: Correct Answer (verified in room, first submission)
Note: The records show contact with an unapproved destination plus heartbeat loss - that is evidence to investigate, not proof of causation or of a culprit.

Question 3: What flag did Wareville Watch reveal?
Answer: THM{EV1DENCE_B4_CL41MS}
Status: Correct Answer (verified in room, first submission)
Note: Checkpoint 5 hand-off form - Device: GRID-TRAIN-01; What happened: "It contacted an unapproved destination three times before its heartbeat stopped"; Next step: "Escalate for further investigation". On submit, the site revealed the flag with "Hand-off complete. You recorded what the evidence showed and left the rest for investigation."

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Days 1-12 showed Completed and Day 13 "Neighbourhood Watch" (SOC Fundamentals) was available with "Start room" (it had unlocked at 9:00 PM PKT); Day 14 was still locked. Joined the room and opened the free split-screen "Wareville Watch" site via View Site, clicked "Begin patrol", and worked the checkpoints in order alongside the room tasks. Room progress rose 13% -> 40% -> 53% -> 60% -> 80% -> congratulations, with no wrong answers submitted.

Checkpoint 1 taught reading a single record: source (the device that sent the activity, SCHOOL-LAPTOP-03) vs destination (where it was sent, school.wareville.local). Task 2 covered the SOC pipeline vocabulary: a log is one timestamped record of activity, a single recorded activity is an event, logs are collected into a SIEM so analysts can search them, host sources record on the device itself, and detection rules turn matching events into alerts.

Checkpoint 2/Task 3 was about context: the 02:15 overnight backup looked odd by time alone, but the maintenance schedule showed it was expected activity. Likewise, a failed login does not prove an account was compromised - it is a lead that still needs checking.

Checkpoint 3 opened the alert queue. Triage meant separating severity and context: the Low "Backup completed" alert was closed as expected activity, while the Critical 08:14 "Heartbeat stopped" alert for GRID-TRAIN-01 was the one that mattered. Checkpoint 4 built its timeline: three connections (08:07, 08:10, 08:13) to 10.10.24.19, a destination not on the approved list, then the heartbeat stopped at 08:14, one minute after the third connection. Pinning the last connection and the heartbeat loss as evidence and escalating for investigation was the correct SOC action - the evidence justified escalation, but it did not prove who caused the blackout.

Checkpoint 5 was the hand-off: record the device, what the evidence showed, and the next step, without claiming more than the records support. Submitting that hand-off revealed the flag THM{EV1DENCE_B4_CL41MS} - "evidence before claims" is the whole lesson of the room.

No commands were run in a terminal for this room - all interaction was through the room page and the in-browser Wareville Watch split-screen site.

## Flags / answers
- Task 1 Q1: SCHOOL-LAPTOP-03
- Task 1 Q2: school.wareville.local
- Task 2 Q1: SIEM
- Task 2 Q2: host
- Task 2 Q3: detection rules
- Task 2 Q4: log
- Task 3 Q1: event
- Task 3 Q2: maintenance schedule
- Task 3 Q3: No
- Task 4 Q1: 10.10.24.19
- Task 4 Q2: heartbeat stopped
- Task 4 Q3: Escalate for investigation
- Task 5 Q1: lead
- Task 5 Q2: No
- Task 5 Q3: THM{EV1DENCE_B4_CL41MS}

## Lessons learned
- SOC vocabulary is precise: a log is one timestamped record, an event is a single recorded activity, a SIEM brings logs together for searching, and detection rules turn matching events into alerts. Mixing these up makes hand-offs unclear.
- Source vs destination is the first read on any record: the source sent the activity (SCHOOL-LAPTOP-03), the destination received it (school.wareville.local).
- Context decides whether activity is expected: the 02:15 backup was only "expected" because the maintenance schedule said so. Time of day alone is not evidence.
- A lead is not a conclusion: a failed login does not prove compromise, and three connections to an unapproved IP plus a stopped heartbeat do not prove who caused a blackout. Escalate with the facts, the context and the uncertainty kept together.
- Triage is mostly closing the right alerts: expected activity (the backup) gets closed without escalation so attention stays on the Critical alert (GRID-TRAIN-01 heartbeat stopped).
- A good hand-off records what the evidence showed and the next step - device, observed behaviour, escalation - and leaves unproven claims for investigation. Evidence before claims.

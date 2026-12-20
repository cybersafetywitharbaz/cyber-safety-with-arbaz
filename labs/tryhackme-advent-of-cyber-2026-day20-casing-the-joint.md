# TryHackMe Advent of Cyber 2026 - Day 20: Casing the Joint

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Casing the Joint
- Room URL: https://tryhackme.com/room/nmap-aoc2026-qd4d569xun
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-20 (Asia/Karachi)
- Topic: Enumeration - Nmap (Easy, 60 min). Room description: "Use nmap to scan the server, follow the clues, and knock your way to the flag."
- Result: Room complete - 2/2 tasks, 6/6 graded questions answered, 100%, 48 points earned, 19 day streak, 20 of 24 Advent rooms completed. The congratulations page read "You've completed 20 of 24 rooms" and the Advent calendar then showed Day 20 Completed with Days 21-24 still locked. Profile: Level 54 (Capability Score 54, 21% to Level 55).
- Lab machines used (free): free lab machine (target 10.49.178.239) and free AttackBox (attacker 10.49.149.166), both already running when the room was opened. Both were terminated after completion - "Lab machine terminated successfully", and AttackBox and lab machine both then showed Status: Off.
- Nothing paid, no subscription taken.
- Provenance note: when the room was opened at about 9:06 PM PKT, shortly after the 9:00 PM PKT unlock, Day 20 already showed "In progress 75%", Task 1 and the first five graded answers in Task 2 already showed Correct Answer, and the free lab machine and AttackBox were already running. The AttackBox repeatedly showed "Session taken over" from another window/session; when reclaimed, its terminal already displayed the completed knock sequence and the `nc` banner containing the final flag. This run verified that earlier progress, submitted the final flag THM{f0und_th3_w4y_1n} (accepted as Correct Answer, no wrong attempts in this run), verified completion on the congratulations page and the calendar, and terminated both machines.

## Tasks and questions

### Task 1: Introduction
- Question: "Let's get started. Deploy the machine and continue."
- Answer: No answer needed
- Status: Correct Answer (verified in room)

### Task 2: A Knock Before Christmas

Question 1: How many TCP ports are open on the target machine?
Answer: 4
Status: Correct Answer (verified in room)
Note: A full TCP service scan (`nmap -Pn -n -sV -p- <MACHINE_IP>`) showed four open TCP ports: 22/tcp ssh (OpenSSH 9.6p1 Ubuntu 3ubuntu13.5), 80/tcp http (nginx 1.24.0 (Ubuntu)), 3000/tcp http (Node.js (Express)) and 8080/tcp http (nginx 1.24.0 (Ubuntu)).

Question 2: What version string does the service on port 3000 report?
Answer: 1.6.1
Status: Correct Answer (verified in room)
Note: Banner-grabbing port 3000 with `nc -v <MACHINE_IP> 3000` and sending `GET / HTTP/1.1` with a `Host:` header returned the header `X-Powered-By: GridManager/1.6.1`, so the version string is 1.6.1.

Question 3: What flag do you find on port 3000?
Answer: THM{b4nd1t_c0mms_l3ak3d}
Status: Correct Answer (verified in room)
Note: Fetching the port-3000 service (`curl http://<MACHINE_IP>:3000/`) returned this flag.

Question 4: What is the correct knock sequence, in order, separated by commas?
Answer: 24,12,2026
Status: Correct Answer (verified in room)
Note: A UDP scan of SNMP (`nmap -Pn -n -sU -p 161 <MACHINE_IP>`, showing `161/udp open snmp`) followed by `snmpwalk -v2c -c public <MACHINE_IP>` disclosed the knock sequence 24,12,2026 in the SNMP values.

Question 5: After knocking, which TCP port opens up?
Answer: 1225
Status: Correct Answer (verified in room)
Note: Knocking each port in order (`for p in 24 12 2026; do nmap -Pn -n -p $p <MACHINE_IP>; done` - each knock port itself reports closed, as expected) and re-scanning reveals the previously gated TCP port 1225 open.

Question 6: What is the final flag?
Answer: THM{f0und_th3_w4y_1n}
Status: Correct Answer (submitted in this run and verified in room)
Note: Connecting to the unlocked relay with `nc <MACHINE_IP> 1225` returned the Wareville Grid Relay access-granted banner containing THM{f0und_th3_w4y_1n}.

Task 2 also ends with a no-answer check-in, "Great work - you've cased the joint and knocked your way in. See you tomorrow!", which completed with the room.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan shortly after the 9:00 PM PKT unlock. Day 20 "Casing the Joint" (Enumeration - Nmap) was released and already showed "In progress 75%", with the free lab machine (10.49.178.239) and free AttackBox (10.49.149.166) already running.

The enumeration path in the room runs in order. First, a full TCP service scan finds the exposed surface:

```
nmap -Pn -n -sV -p- <MACHINE_IP>
22/tcp   ssh  OpenSSH 9.6p1 Ubuntu 3ubuntu13.5
80/tcp   http nginx 1.24.0 (Ubuntu)
3000/tcp http Node.js (Express)
8080/tcp http nginx 1.24.0 (Ubuntu)
```

Port 3000 is the interesting one: banner-grabbing it with `nc` and a manual `GET / HTTP/1.1` request leaks `X-Powered-By: GridManager/1.6.1`, and fetching it with `curl` gives the first flag, THM{b4nd1t_c0mms_l3ak3d}. The next clue is not on TCP at all - a UDP scan finds SNMP open on 161/udp, and `snmpwalk -v2c -c public <MACHINE_IP>` walks the public community string and discloses the port-knock sequence 24,12,2026.

Port knocking then unlocks the gated service: knocking 24, 12 and 2026 in order (each knock port itself stays closed) opens TCP port 1225, and `nc <MACHINE_IP> 1225` connects to the Wareville Grid Relay, whose access-granted banner carries the final flag THM{f0und_th3_w4y_1n}. Submitting that flag in this run triggered the congratulations page at 2/2 tasks, 6/6 questions, 100%, 48 points and 20/24 Advent rooms, with a 19 day streak. The calendar was re-checked (Day 20 Completed, Days 21-24 locked) and both the lab machine and AttackBox were terminated, both showing Status: Off.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: 4
- Task 2 Q2: 1.6.1
- Task 2 Q3: THM{b4nd1t_c0mms_l3ak3d}
- Task 2 Q4: 24,12,2026
- Task 2 Q5: 1225
- Task 2 Q6: THM{f0und_th3_w4y_1n}

## Lessons learned
- Enumerate the whole surface, not just the well-known ports: the full `-p-` TCP scan found 22, 80, 3000 and 8080 open, and the non-standard port 3000 (Node.js/Express) held the first flag.
- Banners leak versions: the `X-Powered-By: GridManager/1.6.1` header on port 3000 identifies the exact software version, which is what an attacker checks against known vulnerabilities - and what a defender should suppress.
- TCP is only half the picture: the knock sequence was hidden in SNMP on 161/udp, readable with the default `public` community string via `snmpwalk`. Default community strings and exposed SNMP are a classic information-disclosure risk.
- Port knocking hides a service until the right sequence is sent - port 1225 only appeared after knocking 24, 12, 2026 in order, and the knock ports themselves stay closed, so a single scan does not reveal the gated service.
- Clues chain together: scan, banner-grab, fetch the flag, walk SNMP, knock, connect. Each step's output is the next step's input, which is the core of enumeration methodology.

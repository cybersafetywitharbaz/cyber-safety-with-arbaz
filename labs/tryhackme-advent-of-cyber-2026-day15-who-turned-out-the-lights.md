# TryHackMe Advent of Cyber 2026 - Day 15: Who Turned Out the Lights?

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Who Turned Out the Lights?
- Room URL: https://tryhackme.com/room/networktrafficanalysis-aoc2026-f9nsphgbrg
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-15 (Asia/Karachi)
- Topic: Network Traffic Analysis (Easy, 40 min) - "Learn network traffic analysis with Wireshark by investigating a blackout in Wareville."
- Result: Room complete - 100%, 5/5 tasks completed, 13/13 checks correct (11 text answers submitted and marked Correct, plus the Task 1 "Completed" check and the Task 5 no-answer recommendation check). Streak: 14 days (highest 14), 15 of 24 rooms completed, Platinum League Rank 6 with 646 league points, Capability Score Level 47, Top 7%, 260 questions answered. Points earned specifically for this room and the ticket count (x/44) were not displayed on the room, congratulations, Advent, dashboard or profile pages checked, so no figures are claimed for those.
- Lab machines used (free): Free split-screen lab machine only - Bandits-Mail, IP 10.48.171.183. The Ubuntu desktop opened directly in split-screen; no AttackBox, VPN or separate VM was required and no lab credentials were shown. Desktop contained Terminal, Wireshark and `~/Desktop/artefacts` with `blackout.pcapng` (28,468 bytes) and `training.pcapng` (5,182 bytes). The machine was terminated after completion - the site confirmed "Machine terminated successfully". No AttackBox allowance was used.
- Flag obtained live from the lab capture, no walkthrough consulted. Every answer was Correct on first submission.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction
- No question; clicked "Completed".
- Status: Correct (verified in room)

### Task 2: What Is Network Traffic

Question 1: What is the term for a single chunk of data sent across a network?
Answer: packet
Status: Correct Answer (verified in room)

Question 2: Which unique number identifies a device on a network?
Answer: IP address
Status: Correct Answer (verified in room)

Question 3: What is the four-letter abbreviation for a packet capture?
Answer: PCAP
Status: Correct Answer (verified in room)

### Task 3: Getting Started With Wireshark

Question 1: What display filter isolates HTTP traffic?
Answer: http
Status: Correct Answer (verified in room)

Question 2: Which column shows where a packet is going?
Answer: Destination
Status: Correct Answer (verified in room)

Question 3: In training.pcapng, follow the first stream to the end. What single word is in the page <title>?
Answer: welcome
Status: Correct Answer (verified in room)
Note: In the lab terminal, `strings training.pcapng | grep -i title` showed `<title>welcome</title>` (and a later `<title>Town Hall Login</title>`).

Question 4: What credentials does the accepted request use?
Answer: townhall:gingerbread
Status: Correct Answer (verified in room)
Note: `strings training.pcapng | grep Auth` showed `Authorization: Basic dG93bmhhbGw6Z2luZ2VyYnJlYWQ=`, which `base64 -d` decoded to `townhall:gingerbread`. HTTP Basic auth is only Base64-encoded, not encrypted - anyone who captures the traffic can read the credentials.

### Task 4: Practical: Catching the GET Bandits

Question 1: What is the User-Agent in the attacker's traffic?
Answer: GET-Bandits/1.0
Status: Correct Answer (verified in room)
Note: `strings blackout.pcapng | grep User` showed repeated `User-Agent: GET-Bandits/1.0` - a custom User-Agent that stands out from normal browser traffic.

Question 2: Which page was requested to cut the power?
Answer: /admin/blackout
Status: Correct Answer (verified in room)
Note: `strings blackout.pcapng | grep admin` showed `POST /admin/blackout`, alongside recon requests like `GET /`, `GET /admin` and `GET /checkin?id=1` through `id=6`.

Question 3: What credentials were used on the power grid?
Answer: gridops:black0ut
Status: Correct Answer (verified in room)
Note: `strings blackout.pcapng | grep Auth` showed `Authorization: Basic Z3JpZG9wczpibGFjazB1dA==`, decoded with `base64 -d` to `gridops:black0ut` (with a zero in "black0ut").

Question 4: What is the flag?
Answer: THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}
Status: Correct Answer (verified in room)
Note: `strings blackout.pcapng | grep THM` revealed the flag in the blackout response. The capture was also opened in Wireshark to verify: 197 packets total, the `http` display filter showed 32 packets, and the attacker traffic ran from 10.10.44.20 to 198.51.100.45.

### Task 5: Conclusion
- No answer required; the room recommends the Traffic Analysis Essentials and TShark rooms for further learning. Clicked "Check".
- Status: Correct (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Days 1-14 showed Completed and Day 15 "Who Turned Out the Lights?" was newly available with "Start room" (0% on entry). Joined the room and started the free split-screen lab machine (Bandits-Mail, 10.48.171.183).

Task 2 covered the basics: a packet is a single chunk of data on a network, an IP address uniquely identifies a device, and a packet capture is abbreviated PCAP.

Task 3 introduced Wireshark: the `http` display filter isolates HTTP traffic, and the Destination column shows where a packet is going. In the lab terminal, the captures were in `~/Desktop/artefacts`. Reading the plain-text HTTP in `training.pcapng` with `strings`/`grep` (the same evidence Wireshark's Follow TCP Stream shows) gave the page title `welcome` and a Basic auth header that Base64-decoded to `townhall:gingerbread`.

Task 4 was the investigation. In `blackout.pcapng`, the attacker's requests carried the custom User-Agent `GET-Bandits/1.0`, probed pages like `/admin` and `/checkin?id=1..6`, then sent `POST /admin/blackout` with Basic credentials `gridops:black0ut` to cut the power - and the response contained the flag. Opening the same capture in Wireshark confirmed it visually: 197 packets, 32 shown by the `http` filter, attacker 10.10.44.20 talking to 198.51.100.45.

Key commands used in the lab terminal:

```
ls ~/Desktop
cd ~/Desktop/artefacts
ls -l
strings training.pcapng | grep -i title
strings training.pcapng | grep Auth
echo dG93bmhhbGw6Z2luZ2VyYnJlYWQ= | base64 -d
strings blackout.pcapng | grep User
strings blackout.pcapng | grep GET
strings blackout.pcapng | grep admin
strings blackout.pcapng | grep Auth
echo Z3JpZG9wczpibGFjazB1dA== | base64 -d
strings blackout.pcapng | grep THM
```

After the final answer the room showed 100% complete, 15/24 Advent rooms done, streak 14 days, Platinum League Rank 6. The lab machine was then terminated and the site confirmed "Machine terminated successfully".

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: packet
- Task 2 Q2: IP address
- Task 2 Q3: PCAP
- Task 3 Q1: http
- Task 3 Q2: Destination
- Task 3 Q3: welcome
- Task 3 Q4: townhall:gingerbread
- Task 4 Q1: GET-Bandits/1.0
- Task 4 Q2: /admin/blackout
- Task 4 Q3: gridops:black0ut
- Task 4 Q4: THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}
- Task 5: No answer needed

## Lessons learned
- Network traffic is made of packets, each carrying source and destination IP addresses; a PCAP file records that traffic for later analysis.
- Wireshark display filters cut noise fast: `http` reduced 197 packets to the 32 that mattered, and the Destination column shows where each packet is going.
- HTTP Basic authentication is only Base64-encoded, not encrypted - both `townhall:gingerbread` and `gridops:black0ut` were readable by anyone with the capture. Sensitive traffic needs HTTPS.
- A custom User-Agent like `GET-Bandits/1.0` is a strong indicator of compromise: legitimate browsers do not identify that way, so defenders can hunt on it.
- Attacker recon leaves a trail in the capture: probing `/admin` and `/checkin?id=1..6` before the final `POST /admin/blackout` shows the sequence from discovery to impact.
- Plain-text protocols make `strings` and `grep` on a capture a quick triage step, but Wireshark (filters, Follow TCP Stream) is the tool that confirms the story packet by packet.

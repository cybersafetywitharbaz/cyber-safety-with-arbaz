# TryHackMe Advent of Cyber 2026 - Day 24: Merry Christmas, Ya Filthy Animal

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Merry Christmas, Ya Filthy Animal
- Room URL: https://tryhackme.com/room/finalstand-aoc2026-3bt1fjyqaz
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-24 (Asia/Karachi)
- Topic: Advent of Cyber capstone / final showdown recap game (Easy). No VM or lab machine was needed; the room ran as an embedded "View Site" peg game. Nothing paid, no subscription taken.
- Result: Room complete - 1/1 flag question answered. Congratulations page: "Room complete", "Points earned 30", "Day streak 23", "Completed tasks 1", "24 rooms down. One last door." Final game result: "You locked every route. McSkidy did it." Score 3,580; routes locked 4/4; questions right 19/36 (the game's own count, including bonus/extra shots - a "miss" below means the shot missed the correct-answer peg, not that the correct answer was unknown).
- Verified live totals after completion (24 Dec 2026, ~22:06 PKT): Level 54, 128 rooms completed, SOC Level 1 path 31%, Advent of Cyber 2026 Days 1-24 all labelled Completed (24/24), 23-day streak, 12,207 points, 14 badges. Dashboard Advent tickets showed 24/44 - those are prize tickets, not rooms.

## Tasks and questions

### Task 1: The Final Showdown

The room is a recap peg game with 4 routes/levels. Each level alternates a ball-using warm-up shot (clears the pegs it hits) with a free question shot: hit the A/B/C peg carrying the correct answer and a blast clears nearby pegs. Aiming uses a dotted trajectory preview plus Aim left/right buttons (2 degrees per click). Landing in the moving bucket gives "SHOOT AGAIN"; running out of balls triggers a bonus question worth +1 ball.

#### Level 1: The Phishing Pier (locked, score 1,080, 2 balls left)
- Phishing email saying "act in the next 10 minutes" is using: Urgency
- An LLM generates text by predicting the: next token
- An LLM answer that sounds right but is made up is a: Hallucination
- Human-readable flag for `free`/`df`: `-h`
- LLM architecture: transformer
- Public sources about a person: OSINT
- LLM attack built up across several messages: Multi-stage prompting
- Manipulating people rather than systems: Social engineering
- Trying leaked username/password pairs on other sites: Credential stuffing
- Password manager master password: the one password you must remember

#### Level 2: The Web Portal Tunnel (locked, cumulative score 2,030, 2 balls left)
- Fix for a race condition: make the operation atomic
- IDOR parameter disguised as a random string: it is Base64-encoded
- Many requests changing the same resource at once: race condition
- Parameter to change for IDOR: `user_id`
- HTTP 403 means: found but locked (forbidden)
- Everything an LLM can "see" at once: context window
- List of candidate passwords: wordlist

#### Level 3: The SOC Blind Spot (locked, cumulative score 2,780, 6 balls left)
- Logs from a laptop/server itself: host logs
- Short for malicious software: malware (malicious software)
- Envelope of data across a network: packet
- Wireshark filter for website traffic: `http`
- Windows LOLBins catalogue: LOLBAS
- Malware pretending to be safe software: trojan

#### Level 4: The Cloud Uplink (locked, final score 3,580)
- Best defence against indirect prompt injection: treat external content as data, not instructions
- Indirect prompt injection is hidden in: external content the model reads
- What an AI agent needs so it knows when to stop: a stop condition
- A SUID program runs as the: file's owner
- Prompt injection is named after: SQL injection
- An IAM user is: an identity a person can sign in as
- Command showing "who am I" plus groups: `id`
- Safely prove impact in a simulated environment: pause the simulated heartbeat
- UID 0 account: root
- Knocking on ports in sequence to open a hidden service: port knocking
- Nmap flag for service/version detection: `-sV`
- Why indirect prompt injection is dangerous: an innocent user can trigger it just by using the app
- Bonus question (balls ran out, +1 ball): Nmap's default TCP scan checks the 1000 most common ports

Question: What flag do you get at the end of the final showdown?
Answer: `THM{A0C_2026_C0mpl3t3}`
Status: Correct Answer (verified in room - congratulations page shown)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan after the Day 24 unlock (9:00 PM PKT). Day 24, "Merry Christmas, Ya Filthy Animal", was the final room: one task, "The Final Showdown", with a single flag question answered by finishing the embedded peg game.

Each of the 4 routes recapped earlier Advent themes - phishing/social engineering and LLM basics (Level 1), web attacks such as IDOR and race conditions (Level 2), SOC/logging and malware basics (Level 3), and cloud/IAM, Linux privilege concepts and AI prompt injection (Level 4). Correct-answer peg shots cleared clusters of pegs with a blast; warm-up shots cleared individual pegs. In Level 4 the balls ran out once, and the bonus question (Nmap default TCP scan = 1000 most common ports) earned the extra ball needed to clear the last two pegs and lock route 4/4.

Locking all 4 routes revealed the flag `THM{A0C_2026_C0mpl3t3}`. Submitting it opened the congratulations page: "Room complete", 30 points earned, 23-day streak, "24 rooms down. One last door." The Advent page then showed every day, Day 1 to Day 24, labelled Completed - Advent of Cyber 2026 finished at 24/24.

No terminal commands were run and no machine was started for this room; all interaction was through the room page and its embedded game.

## Flags / answers
- Task 1 flag: `THM{A0C_2026_C0mpl3t3}`
- Game score: 3,580 - routes locked 4/4 - questions right 19/36 (game count)
- Points earned in room: 30 (room listing showed 8; completion awarded 30)

## Lessons learned
- The capstone tied the whole Advent together: phishing urgency and social engineering, LLM risks (hallucination, prompt injection - direct and indirect), web flaws (IDOR, race conditions, Base64-disguised parameters), SOC basics (host logs, packets, Wireshark `http` filter, LOLBAS, trojans), and cloud/Linux concepts (IAM users, SUID, UID 0 = root, port knocking, Nmap `-sV` and its default 1000-port TCP scan).
- Indirect prompt injection defence is a rule worth keeping: treat external content as data, never as instructions - an innocent user can trigger it just by using the app.
- Race conditions are fixed by making the operation atomic; IDOR hides in parameters like `user_id`, sometimes Base64-encoded to look random.
- Advent of Cyber 2026 complete: 24/24 rooms, finishing at Level 54 with 128 rooms completed overall, SOC Level 1 path 31%, a 23-day streak and 12,207 points - all on the free tier, nothing paid.

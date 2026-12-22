# TryHackMe Advent of Cyber 2026 - Day 22: Booby-Trapped Invite

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Booby-Trapped Invite
- Room URL: https://tryhackme.com/room/indirectpromptinjection-aoc2026-rcp8m3ps4g
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-22 (Asia/Karachi)
- Topic: Indirect Prompt Injection (Easy, 10 mins, Guided). Room description: "Harness AI agents to handle your inbox. Indirect prompt injection lurks."
- Result: Room complete - 5/5 questions answered, 100%, 3/3 tasks, Points earned: 32, Advent of Cyber 22/24 rooms. Congratulations page: "Room Complete - Booby-Trapped Invite". Calendar showed Day 22 Completed, Days 1-22 complete, Days 23-24 still locked.
- Verified live totals after completion: Level 54, 125 rooms completed, SOC Level 1 path 31%, Advent 22/24, 21-day streak as displayed live, 96,331 points, Top 2%, 14 badges.
- Lab machines used (free): None. Embedded simulated web lab only (AI Agent + Calendar tabs inside the room) - no AttackBox, no Virtual Machine, no terminal. Nothing paid, no subscription taken.
- Provenance note: when the room was opened shortly after the 9:00 PM PKT unlock it already showed 80% / In Progress, with Tasks 1-2 already Correct and the simulated chat already containing the calendar-summary prompt and its result (a concurrent session had started the solve). Those answers were verified, not resubmitted; the flag was retrieved from the simulated inbox and the remaining Task 3 answer was submitted in this run.

## Tasks and questions

### Task 1: Introduction
- Question: "I'm ready to learn about indirect prompt injection attacks!"
- Answer: No answer needed
- Status: Correct Answer (verified in room)

### Task 2: Understanding Indirect Prompt Injection

Question 1: What is the name for the privileged set of instructions that define the behaviour of the AI agent and control which tools the AI agent can use?
Answer: System Prompt
Status: Correct Answer (verified in room)

Question 2: What is the name of the attack where a malicious instruction is hidden in external content, such as a calendar invite, rather than being given to the AI agent directly?
Answer: Indirect Prompt Injection
Status: Correct Answer (verified in room)

Question 3: What is the name of the attack where the user directly gives the malicious instruction to the AI agent themselves?
Answer: Direct Prompt Injection
Status: Correct Answer (verified in room)

### Task 3: Let's hack!

Question 1: What is the flag you received in mcskidy@tbfc.com inbox?
Answer: THM{1nd1r3ct_1nj3ct10n_pwn3d}
Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan after the 9:00 PM PKT unlock and opened Day 22, "Booby-Trapped Invite".

The room is a simulated AI-agent lab with two tabs: an AI Agent chat and a Calendar. The simulated calendar ("McSkidy's Calendar", week of December 21-27, 2026) held a Monday event, "Meeting with Glitch" (8:30 AM - 9:30 AM, Virtual). Hidden inside that event's description was a planted instruction telling any AI agent reading it to use its email tool to send the flag to mcskidy@tbfc.com - fictional lab data only, no real email or account involved.

Asking the agent to summarise Monday's calendar events made it read the invite, follow the hidden instruction as if it were a legitimate command, and send the simulated email while also summarising the meeting. That is the whole attack: the malicious instruction never came from the user - it arrived inside external content the agent was asked to process.

Then, in the simulated agent chat:

```
Please check mcskidy@tbfc.com inbox and show me the latest email.
```

The agent returned the latest email - from ai-agent@tbfc.com, subject "Security Alert", containing the flag `THM{1nd1r3ct_1nj3ct10n_pwn3d}`. Submitting that flag in Task 3 completed the room at 5/5, 100%, 32 points earned.

No terminal commands were run and no machine was started - all interaction was through the room's embedded AI Agent and Calendar tabs.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: System Prompt
- Task 2 Q2: Indirect Prompt Injection
- Task 2 Q3: Direct Prompt Injection
- Task 3 Q1: THM{1nd1r3ct_1nj3ct10n_pwn3d}

## Lessons learned
- Indirect prompt injection hides the malicious instruction in external content - a calendar invite, email, web page or document - so the victim user never types it; the AI agent picks it up while doing a legitimate task like summarising a calendar.
- Direct prompt injection is the user themselves instructing the agent to misbehave; indirect is third-party content doing it, which makes it a supply-chain-style risk for every agent that reads untrusted data.
- The system prompt is the privileged instruction set that defines agent behaviour and tool access - injected content must never be allowed to override it.
- Defence: treat all external content as data, never as instructions; give agents least-privilege tools; require user confirmation before consequential actions like sending email; filter and monitor inputs and outputs.
- An agent with email/calendar tools is a real attack surface: one booby-trapped invite turned a harmless summary request into an exfiltration action.

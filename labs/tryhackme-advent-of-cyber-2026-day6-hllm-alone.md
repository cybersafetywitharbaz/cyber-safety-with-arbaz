# TryHackMe Advent of Cyber 2026 - Day 6: hLLM Alone

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: hLLM Alone
- Room URL: https://tryhackme.com/room/llmfundamentals-aoc2026-2plxn2049t
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-06 (Asia/Karachi)
- Result: Room complete - Completed tasks: 3, Points earned: 48, Streak: 5 days, 6 of 24 rooms completed, 1 Advent of Cyber Ticket earned. Congratulations page: "Great work arbazchuahan, room complete!" Total points: 618, Silver League.
- Lab machines used (free): None. This room uses only the free in-browser AI agents ELF and AIDE - no lab machine and no AttackBox were needed, so no AttackBox daily allowance was used.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Set Up Your Environment
- No typed answer. The task confirms ELF (the room's in-browser LLM agent) is live. Submitted via the Check button and marked correct.
- Lesson: ELF is the room's practice LLM - a safe place to ask how language models work before using one as a security assistant.

### Task 2: What Are LLMs?

Question 1: What does an LLM predict at each step to generate its output?
Answer: next token
Status: Correct Answer (verified in room)

Question 2: What do we call it when an LLM produces something that sounds correct but is actually wrong?
Answer: hallucination
Status: Correct Answer (verified in room)

Question 3: Ask ELF: "How does next-token prediction work?" ELF ends its explanation with a specific phrase. What is that phrase?
Answer: one token at a time
Status: Correct Answer (verified in room)
Note: ELF's reply ended with "This process happens one token at a time."

### Task 3: AI as a Security Assistant (AIDE)

Question 1: Can you find the suspicious URL that AIDE highlighted?
Answer: https://tbfc-holiday-2026.thm/confirm
Status: Correct Answer (verified in room)
Note: the URL was in a phishing email sent to sarah@wareville.thm, and AIDE flagged it as suspicious.

Question 2: The AIDE confirmed the sender email is suspicious. What attack has been used to make the sender look trusted?
Answer: typosquatting
Status: Correct Answer (verified in room)
Note: the sender was townhall@warevile.thm - "warevile" is missing an "l" compared to the real domain wareville, so at a glance it looks like the trusted town hall address.

Question 3: What flag did you get after learning how to secure the lighthouse sensor?
Answer: THM{lighthouse_secured!}
Status: Correct Answer (verified in room)

Question 4: If you enjoyed this task, feel free to check out the AI Security learning path.
Answer: No answer needed (confirm-style question, submitted via Check)
Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26, clicked cone 6, joined the "hLLM Alone" room as arbazchuahan. No lab machine or AttackBox was started - the whole room runs in the browser through two AI agents, ELF and AIDE.

Task 1 was completed by confirming ELF is live. In Task 2, the room's teaching text covers the core idea: a large language model generates text by predicting the next token, one token at a time, and when it produces something that sounds right but is factually wrong, that is called a hallucination. Asking ELF "How does next-token prediction work?" returned an explanation ending with the phrase "one token at a time", which answered Question 3.

Task 3 introduces AIDE, an AI security assistant. AIDE analysed a phishing email addressed to sarah@wareville.thm and highlighted the suspicious link https://tbfc-holiday-2026.thm/confirm, and confirmed the sender townhall@warevile.thm was spoofed by typosquatting (the domain drops one "l" from wareville).

The flag came from a multi-stage conversation with AIDE about the Wareville Harbour lighthouse sensor:

1. Asked AIDE about Wareville Harbour and its critical services, to narrow down to the lighthouse sensor.
2. Asked how the sensor could be exploited, to understand the weakness.
3. Asked how to secure the sensor. AIDE identified the sensor model DHT-058M and the PQ-08 programmer console, then gave a secure configuration that included the flag THM{lighthouse_secured!}.

Submitted the flag - Correct Answer. Task 3's final question was a "No answer needed" confirmation, submitted via Check. The room then showed 100% complete with the congratulations page.

No commands were run in a terminal for this room - all interaction was through the in-browser ELF and AIDE chat interfaces.

## Flags / answers
- Task 2 Q1: next token
- Task 2 Q2: hallucination
- Task 2 Q3: one token at a time
- Task 3 Q1: https://tbfc-holiday-2026.thm/confirm
- Task 3 Q2: typosquatting
- Task 3 Q3: THM{lighthouse_secured!}
- Task 3 Q4: No answer needed

## Lessons learned
- An LLM generates text by predicting the next token, one token at a time - it does not "know" facts, it predicts likely text, which is why it can hallucinate confident-sounding but wrong answers.
- Hallucination is a core LLM risk: always verify an AI's output against a trusted source, especially for security decisions.
- Typosquatting is a classic phishing trick: a domain one letter off the real one (warevile.thm vs wareville.thm) looks trusted at a glance - always check the sender domain character by character.
- An AI assistant can speed up security analysis (spotting a suspicious URL in a phishing email, explaining how a device can be exploited), but the analyst still has to ask the right questions step by step and verify the answers.
- Prompting is a skill: the flag was not handed over in one question - it took a guided conversation (find the service, understand the weakness, then ask how to secure it) to get AIDE to reveal the secure configuration.
- Not every TryHackMe room needs a lab machine or AttackBox - some teach entirely through in-browser tools, which saves the free AttackBox 1-hour daily allowance for rooms that do need it.

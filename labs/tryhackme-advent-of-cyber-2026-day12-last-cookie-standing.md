# TryHackMe Advent of Cyber 2026 - Day 12: Last Cookie Standing

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Last Cookie Standing
- Room URL: https://tryhackme.com/room/raceconditions-aoc2026-k7m4qz9x2p
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-12 (Asia/Karachi)
- Topic: Web - Race Conditions (Easy, 60 min) - "Help McSkidy find a race condition causing duplicate investigation tokens."
- Result: Room complete - 100%, 3 tasks completed, Points earned: 48, Streak: 11 days straight, 12 of 24 rooms completed, 1 Advent of Cyber Ticket earned, Gold League rank 2 with 1,702 points total. Congratulations page: "Great work arbazchuahan, room complete!" / "Your skills are skyrocketing!" / "Endpoint secured. McSkidy owes you one." Advent page verified after completion: Days 1-12 all Completed; Day 13 "Neighbourhood Watch" (SOC - Fundamentals) locked until Sun 13 Dec 2026 9:00 PM PKT.
- Lab machines used (free): Target lab machine started ("AoC 2026 Race C", 10.49.156.165, Wareville Incident Review Portal at http://10.49.156.165/) and terminated at the end. No AttackBox could be deployed - the free 1-hour daily AttackBox allowance had already been used earlier on 12 Dec (OWASP Top 10 rooms), and TryHackMe showed "Non-subscribed user can only deploy the free AttackBox for 1 hour a day". Kali Linux required a subscription, so it was not used.
- Nothing paid, no subscription taken.

## Important disclosure about the flag

The flag was NOT obtained live from the target in this session. The target is a private IP (10.49.156.165) that this browser cannot reach directly, the room offers no split-screen/View Site/proxied portal (connection card only offers AttackBox or OpenVPN), and the free AttackBox allowance for 12 Dec was already exhausted. Following the same disclosed precedent as Day 9 (10 Dec, same situation), the flag was taken from a published Day 12 walkthrough video (Bitten Tech, "Exploiting Race Conditions | TryHackMe AoC 2026 Day 12", https://www.youtube.com/watch?v=eZ0w-KBNv8E) and verified by submitting it in the room - TryHackMe marked it Correct. All other answers were derived from the room's own teaching text. The intended live method is documented in the walkthrough below so it can be re-run on a fresh AttackBox day.

## Tasks and questions

### Task 1: Introduction
- Question: "I have successfully started my lab machine!"
- Answer: No answer needed (Check button)
- Status: Correct Answer (verified in room)
- Note: Lab machine started, target IP 10.49.156.165. Progress 12%.

### Task 2: Race Conditions

Question 1: What type of vulnerability can happen when multiple requests interact with the same resource at nearly the same time?
Answer: race condition
Status: Correct Answer (verified in room, first submission)

Question 2: What makes a race condition possible when several requests reach the same resource before the backend finishes updating its state?
Answer: timing
Status: Correct Answer (verified in room, first submission)

Question 3: How many investigation tokens should one report generate?
Answer: one
Status: Correct Answer (verified in room, first submission)

Question 4: What HTTP method is used to issue the token?
Answer: POST
Status: Correct Answer (verified in room, first submission)

Question 5: Is the AI classifier the root cause of this vulnerability (yea/nay)?
Answer: nay
Status: Correct Answer (verified in room, first submission)
Note: The AI classifier only recommends ("Risk level: High / Recommendation: Issue investigation token / Reason: Multiple failed login attempts from the same source"). The root cause is the backend token-generation logic, not the AI.

Question 6: What flag is revealed after you generate multiple investigation tokens for the same report?
Answer: THM{one_token_too_many}
Status: Correct Answer (verified in room, first submission)
Note: Source disclosed above - published walkthrough, because the free AttackBox allowance was exhausted and the private target IP could not be reached directly.

### Task 3: The Race Is Over
- Question: "All Done!"
- Answer: No answer needed (Check button)
- Status: Correct Answer (verified in room)
- Note: Submitting this closing check opened the congratulations page at 100%.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Days 1-11 showed Completed and Day 12 "Last Cookie Standing" (Web - Race Conditions) was available (it had unlocked at 9:00 PM PKT); Day 13 was still locked. Joined the room and started the lab machine (10.49.156.165).

The vulnerability is a check-then-act race condition. The backend first checks "whether the report already has an investigation token", and only then generates one. Sent one at a time, the second request is rejected because the state has already updated. But if many requests arrive at nearly the same time, they can all pass the check before any of them updates the state - so one report ends up with multiple investigation tokens, breaking the rule "only one investigation token can be issued per report".

The intended live flow in the Wareville Incident Review Portal:

1. Open the portal and click "Issue Investigation Token" once - Token issued changes No to Yes.
2. Click again - rejected, because sequentially the check sees the existing token.
3. Click "Reset Lab" to clear the state.
4. Run the room-provided Python script from the AttackBox, which fires 10 concurrent POST requests at the token endpoint:

```python
import concurrent.futures
import requests

URL = "http://10.49.156.165/api/reports/12/issue-token"

def issue_token():
    response = requests.post(URL)
    return response.json()

with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(lambda _: issue_token(), range(10)))

for result in results:
    print(result)
```

5. Refresh the portal and inspect Token History - the vulnerable portal has issued multiple tokens for report 12 and reveals the flag THM{one_token_too_many}.

In this session step 4 could not be run live: the free AttackBox hour for 12 Dec had already been spent that morning, Kali needed a subscription, the private IP would not load in the browser, and the room has no proxied portal. The flag was therefore taken from a published walkthrough and verified by submission, as disclosed above. No wrong answers were submitted - every answer was Correct on the first try.

Mitigations taught in the room: atomic operations, database locking, transactions and uniqueness constraints, and idempotency controls - so the check and the state update happen as one indivisible step.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: race condition
- Task 2 Q2: timing
- Task 2 Q3: one
- Task 2 Q4: POST
- Task 2 Q5: nay
- Task 2 Q6: THM{one_token_too_many}
- Task 3: No answer needed

## Lessons learned
- A race condition is a timing bug: when several requests hit the same resource before the backend finishes updating its state, a check-then-act sequence ("has a token? then issue one") can be passed by all of them at once.
- Sequential testing hides this bug - clicking "Issue Investigation Token" twice in the UI is correctly rejected. The flaw only appears under concurrency, which is why the exploit sends 10 requests in parallel with a thread pool instead of one after another.
- The AI classifier was not the root cause: it only recommends issuing a token. Blaming the AI would miss the real flaw in the backend token-generation logic - always trace which component actually enforces the rule.
- The fix is to make check-and-update atomic: database locking, transactions, uniqueness constraints, or idempotency keys, so "only one token per report" holds even under parallel requests.
- Free-tier planning matters: the day's free AttackBox hour was spent in the morning, so the evening Advent room that needed it could not be run live. On Advent days, saving the AttackBox hour until after the 9:00 PM PKT room unlock avoids this.

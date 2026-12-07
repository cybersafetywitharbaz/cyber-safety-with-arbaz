# TryHackMe Advent of Cyber 2026 - Day 7: Home (Page) Alone

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Home (Page) Alone
- Room URL: https://tryhackme.com/room/webbasics-aoc2026-hap1rzb4an
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-07 (Asia/Karachi)
- Result: Room complete - 7/7 questions answered, 100%, Points earned: 48, Streak: 6 days straight, 7 of 24 rooms completed, 1 Advent of Cyber Ticket earned. Congratulations page: "Great work arbazchuahan — Room completed". Dashboard confirmed "Great work arbazchuahan, room complete!" and Advent of Cyber 2026 "7 / 44 tickets".
- Lab machines used (free): None. This room is a free static site - its connection card stated: Static Site, no AttackBox, no Virtual Machine, Split Screen: Yes, Direct Link: Yes, no credentials. No lab machine, no AttackBox and no VPN were needed, so no AttackBox daily allowance was used.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction
- Question: "Let's start!"
- Answer: No answer needed (the field was disabled and showed "No answer needed")
- Status: Correct Answer (verified in room)
- Note: The task text sets up the story - the house is a website, each room is a web page - and the team will learn HTML, CSS, JavaScript and HTTP. It also points to the questions in the connection card.

### Task 2: How a Web Page Is Made

Question 1: What language defines the structure of a web page, using tags like `<p>`?
Answer: HTML
Status: Correct Answer (verified in room)

Question 2: What is the hex value of the website's background (e.g., #abcdef)?
Answer: #fdf6e3
Status: Correct Answer (verified in room)
Note: The generic CSS example in the task text uses #f0f4f8 - that was tried first and marked Incorrect. The real value came from the site itself: View Site > "The Code" tab showed the site's actual CSS, `body { background: #fdf6e3; }`. Lesson: always check the live site, not the example in the teaching text.

Question 3: What language can make a web page animate or interactive, using buttons or sliders?
Answer: JavaScript
Status: Correct Answer (verified in room)

### Task 3: GET Bandits

Question 1: What IP address did the browser connect to when you visited the website?
Answer: 10.10.87.42
Status: Correct Answer (verified in room)
Note: Shown in the site's "The Request" tab as Host 10.10.87.42.

Question 2: What is the name of the header that tells the server your browser's name and version?
Answer: Mozilla/5.0
Status: Correct Answer (verified in room)
Note: The header itself is User-Agent - the task text says so - and the value shown in the site's "The Request" tab was `User-Agent: Mozilla/5.0`. The answer the room accepted was the value, Mozilla/5.0.

Question 3: What status code did the server return when it successfully sent the web page?
Answer: 200
Status: Correct Answer (verified in room)
Note: Shown in the site's "The Request" tab as Response 200 OK.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan - Day 7 showed "Available". Clicked Day 7, which opened the room "Home (Page) Alone", and joined the room.

Task 1 was completed by submitting the "No answer needed" question after reading the introduction and checking the connection card (free static site, no machine needed).

In Task 2, the room's teaching text covers the three building blocks of a web page: HTML defines the structure (tags like `<p>`), CSS styles it, and JavaScript makes it interactive. The background-colour question needed the live site, not the example: View Site > "The Code" tab showed the real CSS `body { background: #fdf6e3; }`.

In Task 3, the same View Site split-screen's "The Request" tab showed the full HTTP exchange:

```
Request  GET / HTTP/1.1
Host     10.10.87.42
User-Agent  Mozilla/5.0
Accept   text/html,application/xhtml+xml
Accept-Language  en-US,en;q=0.9

Response 200 OK
Content-Type  text/html
Content-Length  3421
```

Those values answered all three questions: the host IP 10.10.87.42, the User-Agent value Mozilla/5.0, and the success status code 200. After the final answer the room navigated to the congratulations page at 7/7, 100%, 48 points earned.

No commands were run in a terminal for this room - all interaction was through the room page and the in-browser View Site split-screen (The Code / The Request tabs).

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: HTML
- Task 2 Q2: #fdf6e3
- Task 2 Q3: JavaScript
- Task 3 Q1: 10.10.87.42
- Task 3 Q2: Mozilla/5.0
- Task 3 Q3: 200

## Lessons learned
- A web page has three layers: HTML for structure, CSS for styling, JavaScript for interactivity - and the room's house analogy maps each room of the house to a web page.
- Example values in teaching text are not the answer: the CSS example used #f0f4f8, but the live site's real background was #fdf6e3. Always verify against the actual target.
- An HTTP request reveals a lot: the Host header gives the server IP (10.10.87.42), the User-Agent header identifies the browser (Mozilla/5.0), and the response status code 200 means the page was sent successfully.
- The User-Agent header is a fingerprinting surface - it tells the server your browser name and version, which is useful information for both defenders (spotting odd clients) and attackers (targeting known browser versions).
- Not every TryHackMe room needs a lab machine or AttackBox - this one taught entirely through a free static site with a split-screen code/request viewer, which saves the free AttackBox 1-hour daily allowance for rooms that do need it.

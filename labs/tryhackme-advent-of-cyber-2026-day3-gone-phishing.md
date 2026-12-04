# TryHackMe — Advent of Cyber 2026, Day 3: "Gone Phishing" (Phishing / Social Engineering)

- **Room:** https://tryhackme.com/room/phishing-aoc2026-o2380uhfet
- **Status:** 100% complete, 9/9 questions correct — solved 4 Dec 2026
- **Difficulty:** Easy (Beginner, phishing / social engineering)
- **Points:** 56 + 1 Advent of Cyber Ticket (3 of 24 rooms completed, 3-day streak)

## What the room taught

Phishing does not break into software — it tricks a **person** into acting,
so it is a form of **social engineering**. The classic persuasion lever is
**urgency**: act before the offer disappears, before the account is locked,
before the parcel is returned. The red flags to check before clicking:
**hover** over a link on desktop to preview its true destination, watch for
**lookalike domains** (wareviIle.thm — a capital I standing in for a lowercase
l), and never act on an unexpected "urgent" request from your employer without
verifying it through a **second channel**. The last line of defence is the
human reading the email.

## How it was solved

Task 1 — Home Alone in Wareville. The scenario opens on the classic bait:
a "You've won a prize!" email. Opening it and continuing sets up the lesson.

Task 2 — Why Phishing Works. The room's Wareville email pushes readers to
act before the offer disappears — that lever is urgency, and the attack
category is social engineering because it targets people, not machines.

Task 3 — Reading the Red Flags. On desktop, hovering previews a link's true
destination without clicking it. The "TBFC HR" display name hides a lookalike
domain (wareviIle.thm, capital I for lowercase l). An unexpected urgent
employer request must be verified through a second channel before acting.

Task 4 — The Verdict (Wareville Mail inbox game). 11 emails sorted,
**11/11 correct with 2 lives kept** — "Phishing Analyst Extraordinaire":

Phishing (8):
- TBFC Rewards & Perks — free World Cup fan bundle
- TBFC IT Security — unusual sign-in alert, wareville-secure-alerts.net
- Wareville Parcel Post — redelivery fee, warevile-post.thm
- Google AI Talent Team — job offer, zoom-webinars.us
- TBFC Helpdesk — account suspension, link/domain mismatch
- TBFC Cloud Drive Billing — cloud-tbfc-renew.info
- TBFC Perks Membership — tbfc-perks-reactivate.net
- Wareville Townhall — fully paid December off, warevile.thm

Legitimate (3):
- Sam Whitfield — meeting reschedule
- TBFC Facilities — office supplies delivery
- Alicia Moreno — 1:1 catch-up

Clearing the pass threshold revealed the flag, which was submitted and
accepted. (One Task 2 check briefly hit TryHackMe's "going too fast" rate
limit; after a 30-second wait the same answer was accepted.)

## Answers

- General category of attack that tricks a person into acting — **social engineering**
- Persuasion lever: act before the offer disappears — **urgency**
- Phishing targets ______ rather than machines — **people**
- Action to preview a link's true destination without clicking — **hover**
- Deceptive domain using a lookalike spelling (wareviIle.thm) — **lookalike domain**
- Verify an unexpected urgent employer request through a ______ _______ — **second channel**
- Flag (The Verdict) — **THM{wareville_mcskidy_last_line_of_defense}**

## Lesson learned

Phishing works on people, not software: urgency is the lever, lookalike
domains and mismatched links are the tells. Hover before you click, verify
urgent requests through a second channel, and remember you are the last
line of defence.

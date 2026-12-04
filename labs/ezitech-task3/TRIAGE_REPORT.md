# Falcons Sports Club — API Triage Report and False Positive Analysis

**Prepared for:** Falcons Sports Club management (non-technical summary)
**Prepared by:** Arbaz Ahmed Naveed, Cyber Security Intern (ETI-40704), Ezitech
**Date:** 4 December 2026
**Project:** Falcons Sports Club API Log Detection and Triage — Task 3 of 3
**Data:** `falcons_api.log` — 500 API log entries from 2 December 2026,
09:00–11:30 (about 2.5 hours). All addresses are sample/test addresses;
no real member data was involved.

---

## Executive summary

Someone tried to break into the Falcons Sports Club booking system three
times on 2 December 2026. Three different internet addresses attacked the
club's login page (guessing passwords) and the booking page (flooding it
with requests). **None of the three attacks succeeded** — every one of
their 50 attempts was rejected, and no attacker ever got into a member
account in this log.

We built an automatic alarm for this exact pattern: **if one address makes
5 or more failed login/booking requests within 60 seconds, raise an alert.**
Tested against the full log, the alarm caught **all 3 attackers (100%)**
and wrongly flagged **none of the 16 normal users (0%)**. The alarm is
ready to use — this report explains how it works, what could still go
wrong, and what the club should fix next.

| Result | Number |
|---|---|
| Log entries checked | 500 |
| Attackers found | 3 |
| Attack attempts blocked | 50 (10% of all traffic) |
| Normal users wrongly flagged | 0 out of 16 |
| Attackers the alarm caught | 3 out of 3 (**100%**) |
| Successful break-ins | 0 |

---

## What happened

On the morning of 2 December 2026, three separate addresses hammered the
club's API. A normal member makes a few requests spread over minutes; these
three made 9–18 failed requests inside a single minute, all from one
address each — the classic shape of an automated attack.

| Attacker address | When | What they did | Attempts |
|---|---|---|---|
| 185.220.101.37 | 10:01:02–10:01:48 (46 seconds) | Flooded `/api/bookings` — got "too many requests" (429) every time | 18 |
| 45.148.10.91 | 09:22:13–09:22:45 (32 seconds), then again 11:10:14–11:10:36 | First guessed passwords on `/api/login` (401 "not allowed"), then flooded `/api/bookings` (429) | 14 + 9 = 23 |
| 91.240.118.200 | 10:37:01–10:37:35 (34 seconds) | Guessed passwords on `/api/login` (401) | 9 |

**What each attack means, in plain terms:**

- **Password guessing (401 errors on `/api/login`)** — the attacker tried
  many passwords one after another, hoping one would work. This is the
  most serious of the three, because a guessed password means access to a
  member's account. Both 45.148.10.91 and 91.240.118.200 did this.
- **Booking-page flooding (429 errors on `/api/bookings`)** — the attacker
  sent requests so fast the system had to say "slow down". Left unchecked,
  this can crowd out real members trying to book a court.

**What the attackers did NOT do:** in this log, every attacker request
failed. There are zero successful (200) responses from any of the three
addresses, so there is no evidence any account was accessed. The other
failed requests in the log (12 "page not found" 404s and 13 server errors
500s) came from normal members and are ordinary website noise, not
attacks.

![Failed requests per attacker IP](charts/failed_per_attacker_ip.png)

---

## How the detection alarm works (no jargon)

The alarm is a written rule (a Sigma rule, `falcons_api_abuse_sigma.yml`
from Task 2) that a monitoring system can run automatically. It works in
two steps:

1. **Notice one failed attempt.** A "429" means "you asked too fast" and a
   "401" means "wrong password / not allowed". One of these alone means
   almost nothing — anyone can mistype a password once.
2. **Count them per address, per minute.** If **one address racks up 5 or
   more of these failures within 60 seconds**, the alarm fires. Five
   failures in a minute from one address is not how a real person uses a
   booking site — it is how an automated attack behaves.

Why 5 in 60 seconds? In this log, the busiest normal member managed only
**1 failed request in any minute** — five times below the alarm line — while
the quietest attacker managed 9. The gap between normal and attack
behaviour is wide, so the threshold is safe and simple.

The rule was checked with the official Sigma validator (`sigma check`):
**0 errors, 0 issues.** It is mapped to MITRE ATT&CK T1190 (exploiting a
public-facing application) and T1110.001 (password guessing).

---

## Did the alarm work? True positives and false positives

We tested the alarm against the whole log, where we already know who the
attackers are. Two scores matter:

- **True positive rate — "of the real attacks, how many did we catch?"**
  **100%.** All 3 attackers were caught; none slipped through.
- **False positive rate — "of the normal users, how many did we wrongly
  flag?"** **0%.** None of the 16 normal users was flagged.

| | Alarm fired | Alarm stayed quiet |
|---|---|---|
| **Real attacker** | 3 (caught) | 0 (missed) |
| **Normal user** | 0 (wrongly flagged) | 16 (correctly ignored) |

The same picture holds request-by-request: of the 500 log entries, the
rule matched exactly the 50 malicious ones — **50 caught, 0 missed,
0 wrongly matched, 450 correctly ignored**. Precision is 100%: everything
the alarm pointed at was genuinely malicious.

![Confusion matrix — IP level](charts/confusion_matrix.png)

**Honest limits:** this test used a sample log where the attackers were
already known, so 100% / 0% is the score *on this data*, not a promise for
live traffic. Real traffic is messier, which is why the next section
matters.

---

## False positives: what could look like an attack (and what to do)

A false positive is the alarm firing on a normal user. On live traffic,
these are the realistic cases — and how to handle each:

| Situation | Why it looks like an attack | What to do |
|---|---|---|
| **Many members on one shared address** — an office, a school, or a club Wi-Fi network where dozens of people share one public address | Their failed requests add up under one address and can cross "5 in a minute" together | Before blocking, check whether the failures come from many different accounts/devices. If so, raise the limit for that address or exclude known shared addresses from auto-blocking (alert only). |
| **A genuine rush** — bookings open for a popular tournament and hundreds of members try at once | A flood of requests, some failing with 429, in the same minute | Expect it: pre-announce the opening, raise rate limits for that window, and treat a burst aimed at `/api/bookings` during a known rush as "busy", not "attack". |
| **Password-reset storms** — after a "reset your password" email goes out, many members mistype or retry logins at once | Many 401s in a short window | Check the usernames: if the failures spread across many different accounts, it is members, not one attacker. A single address hammering *one* account is the attack pattern. |
| **A broken app or script retrying** — a member's phone app stuck in a loop, re-sending a failed request | Repeated identical failures from one address | Contact the member / fix the app; the alarm is doing its job, but the fix is technical support, not a block. |
| **Health checks / monitoring tools** — automated systems that ping the API every minute | Regular repeated requests that sometimes fail | Put monitoring addresses on an allow-list so their checks never count toward the alarm. |

**Rule of thumb for the on-call team:** the alarm is a *starting point*,
not a verdict. Confirm in 30 seconds before blocking: same address, same
one or two pages, failures only (no successful logins), and no known rush
or shared network. If all four check out, block.

---

## Remediation steps for Falcons Sports Club

In priority order — what to do now, this week, and ongoing.

### Do now (today)

1. **Block the three attacker addresses** at the firewall / WAF:
   185.220.101.37, 45.148.10.91, 91.240.118.200. They have no legitimate
   business with the club.
2. **Confirm no account was taken over.** In this log there is no evidence
   of it (zero successful requests from the attackers), but check the live
   login records for these addresses and for any successful login that
   followed a burst of failures. If any member account logged in from one
   of these addresses, force a password reset for that account and tell
   the member.
3. **Turn on the Sigma alarm** in the club's monitoring system (SIEM) with
   the rule from Task 2. Alert the on-call person when it fires.

### Do this week

4. **Rate-limit the login and booking pages.** For example: no more than 5
   failed login attempts per minute from one address, then a temporary
   block; cap booking requests per address so one address cannot crowd out
   real members.
5. **Add lockout + CAPTCHA on login.** After several wrong passwords,
   lock the account briefly or ask for a CAPTCHA. This stops password
   guessing even if the attacker changes addresses.
6. **Strengthen passwords and turn on MFA for staff/admin accounts.**
   Member passwords should be long (12+ characters); staff and admin
   accounts should require a second factor.
7. **Clean up the background noise.** 12 requests hit `/api/unknown-page`
   (a broken link somewhere) and 13 requests returned server errors (500).
   Fix the broken link and investigate the server errors — they are not
   attacks, but they hide real problems.

### Ongoing

8. **Watch a simple dashboard:** failed logins (401) and "too fast" (429)
   per minute, plus the alarm's fire count. A sudden rise is the earliest
   warning of a new attack.
9. **Review the alarm weekly for the first month.** If it fires on normal
   users, note the cause (shared address, rush, broken app) and tune the
   threshold or allow-list — do not just turn it off.
10. **Keep logs for at least 90 days** and re-run this analysis monthly, so
    the next attack is caught with evidence, not guesswork.

---

## Files in this task

| File | What it is |
|---|---|
| `triage_analysis.ipynb` | Jupyter Notebook — loads the log, replays the Sigma rule, computes the true/false positive rates, and draws the charts (executed end-to-end; outputs are real computed values) |
| `TRIAGE_REPORT.md` | This report (manager-friendly) |
| `triage_analysis.py` | The same analysis as a plain Python script (for re-running without Jupyter) |
| `charts/failed_per_attacker_ip.png` | Bar chart: failed requests per attacker IP |
| `charts/confusion_matrix.png` | Confusion matrix: rule performance at a glance |
| `build_notebook.py` | Builds and executes the notebook, verifies its numbers |
| `README.md` | Task overview and how to run the notebook |

Related work: Task 1 log + analyzer (`../task1/`), Task 2 Sigma rule
(`../task2/falcons_api_abuse_sigma.yml`, validated 0 errors, approved
100/100 on 4 Dec 2026). GitHub repo:
`labs/ezitech-task3/` (notebook + report), `labs/ezitech-task1/`,
`labs/ezitech-task2/`.

---

*Method note: the "ground truth" (which entries are malicious) is known
because the sample log was generated with 50 malicious entries from the 3
attacker addresses (Task 1). Rates are computed from that labelled data,
so they describe this sample exactly; live-traffic rates will differ and
should be re-measured after the rule runs for a few weeks.*

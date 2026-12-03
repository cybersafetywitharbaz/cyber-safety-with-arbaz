# TryHackMe — OWASP Top 10 (2025)

- **Date:** 2026-12-03
- **User:** Arbaz Ahmed Naveed (arbazchuahan)
- **Original room:** https://tryhackme.com/room/owasptop10 — locked by owner, no task content available
- **Completed instead:** OWASP Top 10 (2025) module — https://tryhackme.com/module/owasp-top-10-2025
- **Cost:** Free only. No payment, no paid AttackBox.

## Scores
| Room | Tasks | Questions | Score |
|---|---|---|---|
| OWASP Top 10 2025: IAAA Failures | 6/6 | 11/11 | 100% |
| OWASP Top 10 2025: Application Design Flaws | 2/6 | 2/6 | 33% |
| OWASP Top 10 2025: Insecure Data Handling | 1/4 | 1/4 | 25% |
| **Module total** | **9/16** | **14/21** | **56%** |

## Room 1: IAAA Failures (owasptopten2025one) — 100%
- **Task 1 Introduction:** "I am ready to start this room!" — No answer needed ✓
- **Task 2 What is IAAA?** Q: What does IAAA stand for? A: `Identity, Authentication, Authorisation and Accountability` ✓
- **Task 3 A01:2025 Broken Access Control:**
  - Q: What is Broken Access Control and the principle to implement? A: `Broken Access Control is a critical web application vulnerability that occurs when restrictions on what authenticated users are allowed to do are not properly enforced. Applications need to implement a "Deny by Default" policy where users can only access functions and data they are specifically authorised for, with access checked on every request.` ✓
  - Q: What is the main issue that leads to Broken Access Control? A: `Failure to implement access controls correctly` ✓
  - Q: Horizontal or Vertical Privilege Escalation? A: `Horizontal` ✓
  - Q: Flag for accessing the millionaire's account? A: `THM{Found.the.Millionare!}` ✓
- **Task 4 A07:2025 Authentication Failures:** Q: Flag from the challenge? A: `THM{Account.confusion.FTW!}` ✓
- **Task 5 A09:2025 Logging & Alerting Failures:**
  - Q: Proper logging practice for failed logins? A: `Log all failed login attempts with timestamps and usernames` ✓
  - Q: Tool commonly used to collect/analyse security event logs? A: `SIEM` ✓
  - Q: Flag found in the logs? A: `THM{LOGGING.FTW}` ✓
- **Task 6 Conclusion:** No answer needed ✓

## Room 2: Application Design Flaws (owasptopten2025two) — 33%
- **Task 1 Introduction:** "I am ready to start this room!" — No answer needed ✓
- **Task 2 AS02:2025 Security Misconfigurations:** SKIPPED — lab flag only (MACHINE_IP:5002); lab machine started free (10.48.173.103) but AttackBox (paid) not started and no VPN in browser, so unreachable. Lab terminated after.
- **Task 3 AS03:2025 Software Supply Chain:** SKIPPED — lab flag only, same reason.
- **Task 4 AS04:2025 Cryptographic Failures:** SKIPPED — lab flag only, same reason.
- **Task 5 AS06:2025 Insecure Design:** SKIPPED — lab flag only, same reason.
- **Task 6 Conclusion:** No answer needed ✓

## Room 3: Insecure Data Handling (owasptopten2025three) — 25%
- **Task 1 Introduction:** "I am ready to start this room!" — No answer needed ✓
- **Task 2 A04:2025 Cryptographic Failures:** SKIPPED — lab flag only, same reason.
- **Task 3 A05:2025 Injection:** SKIPPED — lab flag only, same reason.
- **Task 4 A08:2025 Software & Data Integrity Failures:** SKIPPED — lab flag only, same reason.

## Key takeaways
- IAAA (Identity, Authentication, Authorisation, Accountability) underpins A01/A07/A09; enforce access checks on every request, deny by default.
- Broken Access Control in Room 1 was horizontal privilege escalation (accessing another user's data at the same privilege level).
- Authentication failures can be exploited via account confusion; logging/alerting (timestamps + usernames, SIEM) is essential for detection.
- Rooms 2–3 are hands-on lab rooms: their theory is in the task text, but every scored question is a lab flag, so they cannot be completed free in a browser without AttackBox/VPN.

## Skipped tasks (summary)
7 lab-flag tasks skipped (Room 2 Tasks 2–5, Room 3 Tasks 2–4) — lab machine reachable only via paid AttackBox or VPN, neither used per instructions. No payment made.

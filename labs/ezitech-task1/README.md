# Falcons Sports Club API — Log Detection and Triage

Ezitech Cyber Security Internship (SOC Analyst, Blue Team) — Trial Task 1:
**"Generate and Analyze Sample API Logs"**
Intern: Arbaz Ahmed Naveed (ETI-40704) · Mentor: Saad Ahmed · Due: Fri 4 Dec 2026

## What this does

1. **`generate_logs.py`** creates a realistic sample log file for the Falcons
   Sports Club booking API — **500 entries** (Apache combined log format)
   with timestamps, IP addresses, endpoints and status codes, including
   **10% malicious traffic (50 entries)**: 429 rate-limit abuse and
   401 brute-force login bursts.
2. **`analyze_logs.py`** parses the log and flags any IP with **more than
   5 failed requests (status >= 400) in any 1-minute window**.

All data is generated locally with Python. All IPs are documentation /
TEST-NET ranges (192.0.2.x, 198.51.100.x, 203.0.113.x) — no real systems
were touched.

## How to run

```bash
python3 generate_logs.py   # writes falcons_api.log (500 entries)
python3 analyze_logs.py    # prints the triage + writes analysis_output.txt
```

Requires Python 3.10+ and `pandas` (`pip install pandas`).

## Sample output (`analysis_output.txt`)

```text
Falcons Sports Club API — Log Triage
========================================
Total log entries parsed : 500
Failed requests (>=400)  : 75
Suspicious IPs flagged   : 3

IP 185.220.101.37: 18 failed requests in 1 minute (2026-12-02 10:01:02+05:00 to 2026-12-02 10:01:48+05:00)
  total failed: 18, statuses: [429], endpoints: ['/api/bookings']
IP 45.148.10.91: 14 failed requests in 1 minute (2026-12-02 09:22:13+05:00 to 2026-12-02 09:22:45+05:00)
  total failed: 23, statuses: [401, 429], endpoints: ['/api/bookings', '/api/login']
IP 91.240.118.200: 9 failed requests in 1 minute (2026-12-02 10:37:01+05:00 to 2026-12-02 10:37:35+05:00)
  total failed: 9, statuses: [401], endpoints: ['/api/login']
```

## Findings (what I did and why)

- **185.220.101.37 — 18× 429 on `/api/bookings` in under a minute:**
  classic rate-limit abuse. Recommend: rate-limit the bookings endpoint
  and block the IP at the WAF/firewall.
- **45.148.10.91 — 14× 401 on `/api/login` plus 9× 429 on
  `/api/bookings`:** credential brute-force followed by API abuse from the
  same IP. Recommend: block the IP, enforce account lockout / CAPTCHA on
  login, and review whether any account was compromised.
- **91.240.118.200 — 9× 401 on `/api/login` in 35 seconds:**
  brute-force attempt. Recommend: block the IP and monitor login failures.
- Background noise (scattered 404/500s from normal member IPs) stays below
  the threshold, so the rule does not flag legitimate users.

## Files

| File | Purpose |
|---|---|
| `generate_logs.py` | Generates `falcons_api.log` (500 entries, 10% malicious) |
| `analyze_logs.py` | Parses the log, flags IPs with >5 failed requests in 1 minute |
| `falcons_api.log` | Generated sample log (500 entries) |
| `analysis_output.txt` | Triage report produced by the analyzer |
| `README.md` | This file |

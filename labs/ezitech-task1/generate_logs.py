"""
generate_logs.py — Falcons Sports Club booking API: sample log generator.
Ezitech SOC Analyst trial, Task 1: "Generate and Analyze Sample API Logs".

Generates 500 Apache-style log entries for the Falcons Sports Club booking API:
  - 450 normal entries (realistic bookings traffic)
  - 50 malicious entries (10%): rate-limit abuse (429) and brute-force
    login bursts (401) from 3 attacker IPs, clustered inside 1-minute
    windows so the analyzer can flag them.

Output: falcons_api.log (Apache combined log format)

Run:  python3 generate_logs.py
"""

import random
from datetime import datetime, timedelta

random.seed(42)

OUT_FILE = "falcons_api.log"

# --- Normal traffic profile -------------------------------------------------
NORMAL_IPS = [
    "203.0.113.10", "203.0.113.21", "198.51.100.44", "192.0.2.88",
    "203.0.113.57", "198.51.100.19", "192.0.2.131", "203.0.113.90",
    "198.51.100.73", "192.0.2.15", "203.0.113.120", "198.51.100.150",
    "192.0.2.200", "203.0.113.144", "198.51.100.201", "192.0.2.55",
]

ENDPOINTS = [
    ("GET", "/api/bookings", 200, 412),
    ("POST", "/api/bookings", 201, 520),
    ("GET", "/api/slots", 200, 388),
    ("GET", "/api/members", 200, 296),
    ("GET", "/api/courts", 200, 301),
    ("POST", "/api/payments", 200, 445),
    ("GET", "/api/bookings/1024", 200, 377),
    ("DELETE", "/api/bookings/1024", 204, 0),
    ("GET", "/api/unknown-page", 404, 210),
    ("GET", "/api/bookings", 200, 405),
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36",
]

# --- Attacker profile (the 10% malicious traffic) --------------------------
# Each attacker bursts inside a short window so ">5 failed requests in
# 1 minute" fires for them, while background noise stays below the threshold.
ATTACKERS = [
    # (ip, status, endpoint, count, window_seconds, start_offset_minutes)
    ("45.148.10.91", 401, "/api/login", 14, 45, 22),    # brute-force logins
    ("185.220.101.37", 429, "/api/bookings", 18, 50, 61),  # rate-limit abuse
    ("91.240.118.200", 401, "/api/login", 9, 35, 97),   # brute-force logins
    ("45.148.10.91", 429, "/api/bookings", 9, 40, 130),  # same IP, second burst
]


def fmt_ts(dt: datetime) -> str:
    return dt.strftime("%d/%b/%Y:%H:%M:%S +0500")


def line(ip: str, dt: datetime, method: str, endpoint: str,
         status: int, size: int, ua: str) -> str:
    return (f'{ip} - - [{fmt_ts(dt)}] "{method} {endpoint} HTTP/1.1" '
            f'{status} {size} "-" "{ua}"')


def main() -> None:
    start = datetime(2026, 12, 2, 9, 0, 0)
    entries = []

    # Normal traffic: 450 entries spread over ~2.5 hours.
    for _ in range(450):
        dt = start + timedelta(seconds=random.randint(0, 9000))
        method, endpoint, status, size = random.choice(ENDPOINTS)
        # Keep 404s rare (a real API does not get 10% of traffic on a
        # nonexistent page): keep an unknown-page hit only ~15% of the time.
        if endpoint == "/api/unknown-page" and random.random() > 0.15:
            method, endpoint, status, size = ("GET", "/api/slots", 200, 388)
        # A little background noise: occasional lone 404/500, never bursty.
        if random.random() < 0.03:
            status, size = 500, 180
        entries.append(line(random.choice(NORMAL_IPS), dt, method,
                            endpoint, status, size,
                            random.choice(USER_AGENTS)))

    # Malicious traffic: 50 entries in tight bursts.
    for ip, status, endpoint, count, window, offset_min in ATTACKERS:
        burst_start = start + timedelta(minutes=offset_min)
        for _ in range(count):
            dt = burst_start + timedelta(seconds=random.randint(0, window))
            entries.append(line(ip, dt, "POST", endpoint, status, 190,
                                "python-requests/2.32.3"))

    entries.sort(key=lambda e: e.split("[")[1].split("]")[0])

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(entries) + "\n")

    print(f"Wrote {len(entries)} entries to {OUT_FILE}")
    print(f"  normal: 450, malicious: {len(entries) - 450} "
          f"({(len(entries) - 450) / len(entries):.0%})")


if __name__ == "__main__":
    main()

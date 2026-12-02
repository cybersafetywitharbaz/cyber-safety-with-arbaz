"""
analyze_logs.py — Falcons Sports Club booking API: suspicious-IP detector.
Ezitech SOC Analyst trial, Task 1: "Generate and Analyze Sample API Logs".

Parses falcons_api.log (Apache combined format) and flags any IP with
MORE THAN 5 failed requests (HTTP status >= 400) inside any 1-minute
sliding window — the brute-force / rate-limit abuse pattern from the brief.

Output: printed triage summary + analysis_output.txt

Run:  python3 analyze_logs.py
"""

import re
from datetime import timedelta

import pandas as pd

LOG_FILE = "falcons_api.log"
OUT_FILE = "analysis_output.txt"

# 203.0.113.10 - - [02/Dec/2026:09:14:22 +0500] "POST /api/bookings HTTP/1.1" 201 342 ...
LOG_RE = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<ts>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<endpoint>\S+) [^"]*" '
    r'(?P<status>\d{3}) (?P<size>\d+)'
)

THRESHOLD = 5          # more than 5 failed requests ...
WINDOW = timedelta(minutes=1)   # ... inside 1 minute


def load_logs(path: str) -> pd.DataFrame:
    rows = []
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            m = LOG_RE.match(line.strip())
            if not m:
                print(f"WARNING: line {line_no} did not parse, skipped")
                continue
            d = m.groupdict()
            rows.append({
                "ip": d["ip"],
                "timestamp": pd.to_datetime(
                    d["ts"], format="%d/%b/%Y:%H:%M:%S %z"),
                "method": d["method"],
                "endpoint": d["endpoint"],
                "status": int(d["status"]),
                "size": int(d["size"]),
            })
    df = pd.DataFrame(rows).sort_values("timestamp").reset_index(drop=True)
    df["failed"] = df["status"] >= 400
    return df


def find_suspicious(df: pd.DataFrame) -> pd.DataFrame:
    """Sliding 1-minute window per IP over failed requests only."""
    failed = df[df["failed"]].copy()
    hits = []
    for ip, group in failed.groupby("ip"):
        times = group["timestamp"].tolist()
        statuses = group["status"].tolist()
        endpoints = group["endpoint"].tolist()
        n = len(times)
        j = 0
        worst = (0, None, None)  # count, window_start, window_end
        for i in range(n):
            while times[i] - times[j] > WINDOW:
                j += 1
            count = i - j + 1
            if count > worst[0]:
                worst = (count, times[j], times[i])
        if worst[0] > THRESHOLD:
            hits.append({
                "ip": ip,
                "max_failed_in_1min": worst[0],
                "window_start": worst[1],
                "window_end": worst[2],
                "total_failed": n,
                "statuses_seen": sorted(set(statuses)),
                "endpoints_hit": sorted(set(endpoints)),
            })
    return pd.DataFrame(hits).sort_values(
        "max_failed_in_1min", ascending=False) if hits else pd.DataFrame()


def main() -> None:
    df = load_logs(LOG_FILE)
    total = len(df)
    failed_total = int(df["failed"].sum())
    suspicious = find_suspicious(df)

    lines = []
    lines.append("Falcons Sports Club API — Log Triage")
    lines.append("=" * 40)
    lines.append(f"Total log entries parsed : {total}")
    lines.append(f"Failed requests (>=400)  : {failed_total}")
    lines.append(f"Suspicious IPs flagged   : {len(suspicious)}")
    lines.append("")
    if suspicious.empty:
        lines.append("No IP exceeded 5 failed requests in any 1-minute window.")
    else:
        for _, r in suspicious.iterrows():
            lines.append(f"IP {r['ip']}: {r['max_failed_in_1min']} failed "
                         f"requests in 1 minute "
                         f"({r['window_start']} to {r['window_end']})")
            lines.append(f"  total failed: {r['total_failed']}, "
                         f"statuses: {r['statuses_seen']}, "
                         f"endpoints: {r['endpoints_hit']}")
    lines.append("")
    lines.append("Top endpoints by failed requests:")
    top = (df[df["failed"]].groupby("endpoint").size()
           .sort_values(ascending=False))
    for endpoint, count in top.items():
        lines.append(f"  {endpoint}: {count}")
    lines.append("")
    lines.append("Status code breakdown:")
    for status, count in df["status"].value_counts().sort_index().items():
        lines.append(f"  {status}: {count}")

    report = "\n".join(lines)
    print(report)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"\nSaved to {OUT_FILE}")


if __name__ == "__main__":
    main()

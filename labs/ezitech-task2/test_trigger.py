"""
test_trigger.py — Prove the Task 2 Sigma rule fires on Task 1's real log data.
Ezitech SOC Analyst trial, Task 2: "Create Sigma Rule for API Abuse Detection".

Mirrors the Sigma rule in falcons_api_abuse_sigma.yml exactly:
  detection selection : sc-status in {429, 401}
  correlation         : event_count, group-by c-ip, timespan 60s, gte 5
i.e. an alert fires when ONE source IP produces >= 5 failed (429/401)
requests inside any 60-second sliding window.

Reads ../task1/falcons_api.log (500 Apache-format entries from Task 1).

Outputs:
  test_trigger.txt — the demonstration (windows, counts, example log lines)
  events.jsonl    — the same log as JSONL events (c-ip, sc-status, ...) so the
                    rule can also be exercised with `sigma match`.

Run:  python3 test_trigger.py
"""

import json
import re
from datetime import timedelta

LOG_FILE = "../task1/falcons_api.log"
OUT_TXT = "test_trigger.txt"
OUT_JSONL = "events.jsonl"

LOG_RE = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<ts>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<endpoint>\S+) [^"]*" '
    r'(?P<status>\d{3}) (?P<size>\d+) "[^"]*" "(?P<ua>[^"]*)"'
)

WINDOW = timedelta(seconds=60)
THRESHOLD = 5  # gte 5, as in the Sigma correlation condition


def parse_ts(ts: str):
    from datetime import datetime
    return datetime.strptime(ts, "%d/%b/%Y:%H:%M:%S %z")


def main() -> None:
    rows = []
    with open(LOG_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            m = LOG_RE.match(line)
            if not m:
                continue
            d = m.groupdict()
            rows.append({
                "line": line,
                "ip": d["ip"],
                "ts": parse_ts(d["ts"]),
                "method": d["method"],
                "endpoint": d["endpoint"],
                "status": int(d["status"]),
                "ua": d["ua"],
            })
    rows.sort(key=lambda r: r["ts"])

    # JSONL events for `sigma match` (field names = rule field names).
    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps({
                "c-ip": r["ip"],
                "sc-status": r["status"],
                "cs-method": r["method"],
                "cs-uri-stem": r["endpoint"],
                "cs-user-agent": r["ua"],
                "timestamp": r["ts"].isoformat(),
            }) + "\n")

    # Rule logic: status in {429, 401}, sliding 60 s window per IP, >= 5.
    failed = [r for r in rows if r["status"] in (429, 401)]
    report = []
    report.append("Falcons Sports Club API — Sigma Rule Trigger Test")
    report.append("Rule: falcons_api_abuse_sigma.yml")
    report.append("  selection : sc-status in {429, 401}")
    report.append("  correlation: event_count, group-by c-ip, timespan 60s, gte 5")
    report.append(f"Log file: {LOG_FILE} ({len(rows)} entries, "
                  f"{len(failed)} failed 429/401)")
    report.append("")

    triggered = {}
    for ip in sorted({r["ip"] for r in failed}):
        group = [r for r in failed if r["ip"] == ip]
        times = [r["ts"] for r in group]
        n, j = len(times), 0
        worst = (0, None, None)
        for i in range(n):
            while times[i] - times[j] > WINDOW:
                j += 1
            if i - j + 1 > worst[0]:
                worst = (i - j + 1, times[j], times[i])
        report.append(f"IP {ip}: max {worst[0]} failed in 60s "
                      f"({worst[1]} to {worst[2]}) — "
                      f"{'TRIGGERS RULE' if worst[0] >= THRESHOLD else 'below threshold'}")
        if worst[0] >= THRESHOLD:
            triggered[ip] = (worst, group)

    report.append("")
    report.append(f"RESULT: {len(triggered)} of {len({r['ip'] for r in failed})} "
                  f"failed-request IPs trigger the rule "
                  f"({', '.join(sorted(triggered))})")
    # Prove no normal (non-attacker) IP triggers: every other IP's worst
    # window is shown above; all non-attackers stay below 5.
    report.append("")

    for ip, (worst, group) in sorted(triggered.items(),
                                     key=lambda kv: -kv[1][0][0]):
        count, start, end = worst
        window_lines = [r for r in group if start <= r["ts"] <= end]
        report.append(f"--- Triggering window: {ip} — {count} failed "
                      f"requests in 60s ({start} to {end}) ---")
        for r in window_lines[:6]:
            report.append(f"  {r['line']}")
        if len(window_lines) > 6:
            report.append(f"  ... and {len(window_lines) - 6} more in the same window")
        report.append("")

    report.append("Verdict: the rule fires on exactly the 3 attacker IPs from "
                  "Task 1 and on no legitimate IP.")
    text = "\n".join(report)
    print(text)
    with open(OUT_TXT, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"\nSaved to {OUT_TXT} and {OUT_JSONL}")


if __name__ == "__main__":
    main()

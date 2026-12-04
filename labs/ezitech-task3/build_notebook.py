"""
build_notebook.py — builds triage_analysis.ipynb with nbformat, executes
every code cell in order (shared namespace, cwd = task3/), captures stdout
and the charts each cell saves, and writes the outputs back into the
notebook. Verifies the executed numbers match the verified Task 1/2 results.

Run:  python3 build_notebook.py
"""

import base64
import io
import json
import sys
import time
from contextlib import redirect_stdout
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).resolve().parent
NB_PATH = HERE / "triage_analysis.ipynb"
CHART_DIR = HERE / "charts"

CELLS = [
    ("md", """# Falcons Sports Club API — Triage Report and False Positive Analysis

**Ezitech Cyber Security Internship (SOC Analyst, Blue Team) — Trial Task 3:
"Build Triage Report and False Positive Analysis"**
Intern: Arbaz Ahmed Naveed (ETI-40704) · Mentor: Saad Ahmed · Due: Sun 6 Dec 2026

This notebook combines the Task 1 log analysis and the Task 2 Sigma rule
results. It loads the same sample log, replays the Sigma rule logic, and
measures how well the rule works: the **true positive rate** (how many of
the real attackers it caught) and the **false positive rate** (how often it
wrongly flagged a normal user).

Data: `../task1/falcons_api.log` — 500 Apache-format API log entries
(450 normal + 50 malicious, generated in Task 1). All IPs are TEST-NET
documentation ranges; no real systems were touched.
"""),
    ("code", '''import re
from datetime import timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

LOG_FILE = Path("../task1/falcons_api.log")
CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)

# Ground truth from Task 1: the 3 known attacker IPs
ATTACKER_IPS = {"185.220.101.37", "45.148.10.91", "91.240.118.200"}

# Task 2 Sigma rule, document 1 (detection selection):
# one HTTP 429 (Too Many Requests) or 401 (Unauthorized) in an Apache log.
# Document 2 (correlation): >= 5 such matches from ONE source IP in 60 s.
THRESHOLD = 5
WINDOW = timedelta(seconds=60)

LOG_RE = re.compile(
    r"(?P<ip>\\S+) \\S+ \\S+ \\[(?P<ts>[^\\]]+)\\] "
    r'"(?P<method>\\S+) (?P<endpoint>\\S+) [^"]*" '
    r"(?P<status>\\d{3}) (?P<size>\\d+)"
)

rows = []
for line_no, line in enumerate(open(LOG_FILE, encoding="utf-8"), 1):
    m = LOG_RE.match(line.strip())
    if not m:
        print(f"WARNING: line {line_no} did not parse, skipped")
        continue
    d = m.groupdict()
    rows.append({
        "ip": d["ip"],
        "timestamp": pd.to_datetime(d["ts"], format="%d/%b/%Y:%H:%M:%S %z"),
        "method": d["method"],
        "endpoint": d["endpoint"],
        "status": int(d["status"]),
        "size": int(d["size"]),
    })

df = pd.DataFrame(rows).sort_values("timestamp").reset_index(drop=True)
df["is_attacker"] = df["ip"].isin(ATTACKER_IPS)
df["rule_match"] = df["status"].isin([429, 401])   # Sigma detection selection

print(f"Log entries parsed : {len(df)}")
print(f"Time range         : {df['timestamp'].min()} -> {df['timestamp'].max()}")
print(f"Distinct IPs       : {df['ip'].nunique()} "
      f"({len(ATTACKER_IPS)} attacker, {df['ip'].nunique() - len(ATTACKER_IPS)} legitimate)")
print(f"Malicious entries  : {int(df['is_attacker'].sum())} (from the 3 attacker IPs)")
print(f"Rule matches 429/401: {int(df['rule_match'].sum())}")
print()
print("Status code breakdown:")
print(df["status"].value_counts().sort_index().to_string())
print()
print("First 5 log lines:")
print(df.head().to_string(index=False))'''),
    ("md", """## The Sigma rule, in plain words

Task 2 turned the manual triage into an automatic rule
(`falcons_api_abuse_sigma.yml`, validated with sigma-cli: 0 errors):

- **One failed request** (HTTP 429 "too many requests" or 401 "not allowed
  in") is just a single event — not enough to act on.
- **The alarm fires** when **one address (IP) makes 5 or more of these
  failed requests within 60 seconds**. That pattern is what the three
  attackers did in Task 1, and normal users never do it in this log.

Next: replay that rule over the log and see which IPs it flags.
"""),
    ("code", '''def worst_window(times):
    """Largest number of events inside any 60-second sliding window."""
    n = len(times)
    j = 0
    worst = 0
    for i in range(n):
        while times[i] - times[j] > WINDOW:
            j += 1
        worst = max(worst, i - j + 1)
    return worst

per_ip = []
for ip, group in df.groupby("ip"):
    matched = group[group["rule_match"]].sort_values("timestamp")
    worst = worst_window(matched["timestamp"].tolist()) if len(matched) else 0
    per_ip.append({
        "ip": ip,
        "is_attacker": ip in ATTACKER_IPS,
        "total_entries": len(group),
        "rule_matches_429_401": int(group["rule_match"].sum()),
        "worst_60s": worst,
        "flagged": worst >= THRESHOLD,
    })

ips = pd.DataFrame(per_ip).sort_values("worst_60s", ascending=False)
print("Per-IP detection results (Sigma correlation: >=5 x 429/401 in 60 s):")
print(ips.to_string(index=False))
print()
print(f"IPs flagged by the rule: {int(ips['flagged'].sum())} "
      f"(attackers: {int((ips['is_attacker'] & ips['flagged']).sum())}, "
      f"legitimate: {int(((~ips['is_attacker']) & ips['flagged']).sum())})")'''),
    ("md", """## True positive rate and false positive rate

Ground truth: an entry is **malicious** if it comes from one of the 3 known
attacker IPs, **legitimate** otherwise.

- **True positive (TP)** — a real attacker the rule caught.
- **False negative (FN)** — a real attacker the rule missed.
- **False positive (FP)** — a normal user the rule wrongly flagged.
- **True negative (TN)** — a normal user the rule correctly left alone.

**TPR = TP / (TP + FN)** — share of real attackers caught.
**FPR = FP / (FP + TN)** — share of normal users wrongly flagged.
"""),
    ("code", '''# --- IP level: the correlation alarm (the thing that pages the SOC) ---
tp_ip = int(((ips["is_attacker"]) & (ips["flagged"])).sum())
fn_ip = int(((ips["is_attacker"]) & (~ips["flagged"])).sum())
fp_ip = int(((~ips["is_attacker"]) & (ips["flagged"])).sum())
tn_ip = int(((~ips["is_attacker"]) & (~ips["flagged"])).sum())
tpr_ip = tp_ip / (tp_ip + fn_ip)
fpr_ip = fp_ip / (fp_ip + tn_ip)

print("IP level  (alarm: >=5 x 429/401 from one IP in 60 s)")
print(f"  TP={tp_ip}  FN={fn_ip}  FP={fp_ip}  TN={tn_ip}")
print(f"  True Positive Rate  = {tpr_ip:.1%}")
print(f"  False Positive Rate = {fpr_ip:.1%}")

# --- Event level: the detection selection (one 429/401) ---
tp_ev = int(((df["is_attacker"]) & (df["rule_match"])).sum())
fn_ev = int(((df["is_attacker"]) & (~df["rule_match"])).sum())
fp_ev = int(((~df["is_attacker"]) & (df["rule_match"])).sum())
tn_ev = int(((~df["is_attacker"]) & (~df["rule_match"])).sum())
tpr_ev = tp_ev / (tp_ev + fn_ev)
fpr_ev = fp_ev / (fp_ev + tn_ev)
precision_ev = tp_ev / (tp_ev + fp_ev)

print()
print("Event level  (selection: one 429/401)")
print(f"  TP={tp_ev}  FN={fn_ev}  FP={fp_ev}  TN={tn_ev}")
print(f"  True Positive Rate  = {tpr_ev:.1%}")
print(f"  False Positive Rate = {fpr_ev:.1%}")
print(f"  Precision           = {precision_ev:.1%}  (of everything the rule matched, "
      "how much was really malicious)")

# Safety margin: the busiest legitimate IP never came close to the threshold.
legit_failed = df[(df["status"] >= 400) & (~df["is_attacker"])]
worst_legit = max(
    (worst_window(g["timestamp"].tolist()) for _, g in legit_failed.groupby("ip")),
    default=0,
)
print()
print(f"Closest legitimate IP: worst 60 s window = {worst_legit} failed request(s) "
      f"(threshold is {THRESHOLD}) — a wide safety margin.")'''),
    ("md", """## Charts

1. Failed requests per attacker IP — how hard each attacker hit the API.
2. Confusion matrix (IP level) — the rule's scorecard at a glance.
"""),
    ("code", '''atk = ips[ips["is_attacker"]].sort_values("rule_matches_429_401", ascending=True)
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.barh(atk["ip"], atk["rule_matches_429_401"], color="#c0392b")
for i, n in enumerate(atk["rule_matches_429_401"]):
    ax.text(n + 0.4, i, str(n), va="center", fontsize=10)
ax.set_xlabel("Failed requests matching the rule (HTTP 429 / 401)")
ax.set_title("Failed requests per attacker IP (Task 1 log, 500 entries)")
ax.set_xlim(0, max(atk["rule_matches_429_401"]) + 3)
fig.tight_layout()
fig.savefig(CHART_DIR / "failed_per_attacker_ip.png", dpi=150)
plt.close(fig)
print("Saved charts/failed_per_attacker_ip.png")'''),
    ("code", '''cm = [[tp_ip, fn_ip], [fp_ip, tn_ip]]
fig, ax = plt.subplots(figsize=(5.5, 4.5))
im = ax.imshow(cm, cmap="Blues", vmin=0, vmax=max(tn_ip, 1))
ax.set_xticks([0, 1])
ax.set_xticklabels(["Flagged by rule", "Not flagged"])
ax.set_yticks([0, 1])
ax.set_yticklabels(["Attacker IP", "Legitimate IP"])
for r in range(2):
    for c in range(2):
        ax.text(c, r, str(cm[r][c]), ha="center", va="center",
                fontsize=16, fontweight="bold",
                color="white" if cm[r][c] > max(tn_ip, 1) / 2 else "black")
ax.set_title(f"Confusion matrix — IP level\\nTPR = {tpr_ip:.0%},  FPR = {fpr_ip:.0%}")
fig.tight_layout()
fig.savefig(CHART_DIR / "confusion_matrix.png", dpi=150)
plt.close(fig)
print("Saved charts/confusion_matrix.png")'''),
    ("md", """## Conclusion — what the numbers mean

- **The rule caught every attacker (TPR 100%) and wrongly flagged nobody
  (FPR 0%)** on this 500-entry sample log. All 3 attacker IPs fired the
  alarm; all 16 legitimate IPs stayed clear, and the busiest legitimate IP
  managed only 1 failed request in any 60-second window — far below the
  threshold of 5.
- **Why it works:** the attackers did in seconds what a real person cannot
  — 9 to 18 failed requests inside a single minute, all from one address,
  all aimed at `/api/login` (password guessing) or `/api/bookings`
  (rate-limit abuse). Normal members spread their requests out and almost
  never see a 429 or 401 at all.
- **Limits (honest note):** this is a *sample* log with known ground truth.
  On live traffic the rule can still misfire — for example many members
  behind one shared office Wi-Fi address, or a genuine rush when bookings
  open. The full false-positive discussion and the fixes for the club are
  in `TRIAGE_REPORT.md`.
"""),
]


def build() -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook(metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python",
                       "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    })
    for kind, source in CELLS:
        if kind == "md":
            nb.cells.append(nbf.v4.new_markdown_cell(source))
        else:
            nb.cells.append(nbf.v4.new_code_cell(source))
    return nb


def execute(nb) -> None:
    """Run each code cell in order; capture stdout and chart PNGs."""
    namespace = {"__name__": "__main__"}
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        before = {p: p.stat().st_mtime for p in CHART_DIR.glob("*.png")}
        buf = io.StringIO()
        cell.outputs = []
        try:
            with redirect_stdout(buf):
                exec(compile(cell.source, "<notebook>", "exec"), namespace)
        except Exception as exc:  # noqa: BLE001 - report and stop
            cell.outputs.append(nbf.v4.new_output(
                "error", ename=type(exc).__name__, evalue=str(exc),
                traceback=[str(exc)]))
            print(f"ERROR in cell: {exc}", file=sys.stderr)
            raise
        out = buf.getvalue()
        if out:
            cell.outputs.append(nbf.v4.new_output("stream", name="stdout",
                                                  text=out))
        # attach any chart PNG created/updated by this cell
        for p in sorted(CHART_DIR.glob("*.png")):
            if p not in before or p.stat().st_mtime > before[p]:
                data = base64.b64encode(p.read_bytes()).decode()
                cell.outputs.append(nbf.v4.new_output(
                    "execute_result",
                    data={"image/png": data},
                    metadata={"image/png": {"width": 640}},
                    execution_count=None))
        cell["execution_count"] = 1
    print("All code cells executed cleanly.")


def verify(nb) -> None:
    """Check the executed outputs contain the expected verified numbers."""
    text = json.dumps(nb, default=str)
    checks = [
        ("Log entries parsed : 500", "500 entries parsed"),
        ("True Positive Rate  = 100.0%", "IP-level TPR 100%"),
        ("False Positive Rate = 0.0%", "IP-level FPR 0%"),
        ("TP=3  FN=0  FP=0  TN=16", "IP confusion matrix 3/0/0/16"),
        ("TP=50  FN=0  FP=0  TN=450", "event confusion matrix 50/0/0/450"),
        ("IPs flagged by the rule: 3", "3 IPs flagged"),
    ]
    for needle, label in checks:
        assert needle in text, f"VERIFY FAILED: {label} not in notebook outputs"
        print(f"  OK — {label}")
    for cell in nb.cells:
        if cell.cell_type == "code":
            assert not any(o.get("output_type") == "error"
                           for o in cell.outputs), "error output present"
    print("Notebook verification passed.")


def main() -> None:
    nb = build()
    execute(nb)
    verify(nb)
    nbf.write(nb, NB_PATH)
    print(f"Wrote {NB_PATH}")


if __name__ == "__main__":
    main()

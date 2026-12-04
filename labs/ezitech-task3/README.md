# Ezitech Task 3 — Build Triage Report and False Positive Analysis

**Intern:** Arbaz Ahmed Naveed (ETI-40704) — SOC Analyst trial
**Date:** 4 Dec 2026 | **Due:** Sun 6 Dec 2026 | **Status:** built + verified, NOT submitted
**Points:** 100 | **Priority:** High

## What this is

Task 1 found 3 attacker IPs abusing the Falcons Sports Club booking API.
Task 2 turned that into an automatic Sigma rule (approved 100/100,
4 Dec 2026; mentor moved the intern to level 3). This task closes the
loop: replay the rule over the same log, measure how well it works
(true positive rate / false positive rate), and write a triage report a
non-technical manager can act on.

## Key results (all computed from the real log — nothing hand-typed)

| Measure | Value |
|---|---|
| Log entries checked | 500 (2 Dec 2026, 09:00–11:30) |
| Distinct IPs | 19 (3 attacker, 16 legitimate) |
| Attacker IPs flagged by the rule | 3 of 3 |
| Legitimate IPs wrongly flagged | 0 of 16 |
| **True Positive Rate (IP level)** | **100%** (TP=3, FN=0) |
| **False Positive Rate (IP level)** | **0%** (FP=0, TN=16) |
| True Positive Rate (event level) | 100% (TP=50, FN=0) |
| False Positive Rate (event level) | 0% (FP=0, TN=450) |
| Precision | 100% |
| Safety margin | Busiest legitimate IP: 1 failed request in any 60 s window (threshold is 5) |

## Files

| File | Purpose |
|---|---|
| `triage_analysis.ipynb` | Jupyter Notebook — loads the log, replays the Sigma rule logic (>=5 x 429/401 from one IP in 60 s), computes TPR/FPR, draws the charts. Executed end-to-end; outputs are real computed values. |
| `TRIAGE_REPORT.md` | Manager-friendly triage report: what happened, how the rule works in plain language, FP/TP analysis, future false-positive scenarios, remediation steps |
| `triage_analysis.py` | The same analysis as a plain Python script (run without Jupyter) |
| `build_notebook.py` | Builds the notebook with nbformat, executes every code cell, verifies the numbers |
| `charts/failed_per_attacker_ip.png` | Bar chart: failed requests per attacker IP |
| `charts/confusion_matrix.png` | Confusion matrix (IP level) |
| `README.md` | This file |

## How to run the notebook

```bash
cd task3
python3 build_notebook.py   # rebuilds + executes triage_analysis.ipynb, verifies numbers
# or open triage_analysis.ipynb in Jupyter and Run All
# (run from the task3/ folder so ../task1/falcons_api.log resolves)
```

Requires Python 3.10+, `pandas`, `matplotlib`, `nbformat`.

## The 3 attackers (from Task 1, confirmed again here)

- **185.220.101.37** — 18x 429 on `/api/bookings`, 10:01:02–10:01:48
- **45.148.10.91** — 14x 401 on `/api/login` (09:22) + 9x 429 on `/api/bookings` (11:10)
- **91.240.118.200** — 9x 401 on `/api/login`, 10:37:01–10:37:35

Zero successful requests from any attacker IP in the log — no evidence of
a break-in.

## Submission (for the parent — NOT done here)

Per the brief: submit a public GitHub repo link + a short note on what was
done and why (task https://portal.ezitech.org/intern/tasks/3172). The repo
folder is `labs/ezitech-task3/` (notebook + report). Nothing has been
submitted to the portal and nothing pushed to GitHub.

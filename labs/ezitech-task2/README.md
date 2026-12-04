# Ezitech Task 2 — Create Sigma Rule for API Abuse Detection

**Intern:** Arbaz Ahmed Naveed (ETI-40704) — SOC Analyst trial
**Date:** 3 Dec 2026 | **Due:** Sat 5 Dec 2026 | **Status:** Submitted — Approved 100/100 (4 Dec 2026)

> **Follow-on:** the triage report and Jupyter Notebook that build on this
> rule are in Task 3 — see `labs/ezitech-task3/triage_analysis.ipynb`
> (notebook with detection results and FP/TP analysis) and
> `labs/ezitech-task3/TRIAGE_REPORT.md` (manager-friendly report).

## What this is

Task 1 found, by hand, that 3 attacker IPs were abusing the Falcons Sports
Club booking API in tight bursts. This task turns that manual triage into a
reusable Sigma detection rule so the same abuse is caught automatically next
time.

## The rule — `falcons_api_abuse_sigma.yml`

One file, **two YAML documents** (the modern Sigma correlation format):

| Doc | Title | Purpose |
|-----|-------|---------|
| 1 | Falcons Sports Club API Abuse — Failed API Request (`ec7570d8-06a4-40fa-bc59-8a8bf18a6507`) | Detection: matches ONE failed request — `sc-status` 429 or 401 — in an Apache webserver access log (`logsource: category webserver, product apache`). |
| 2 | Falcons Sports Club API Abuse — Excessive Failed Requests From Single Source IP (`cdf17632-1d58-49c3-90a2-5b290d3ee512`) | Correlation: `event_count`, `group-by: c-ip`, `timespan: 60s`, `condition: gte: 5` — fires when ONE source IP matches doc 1 five or more times in 60 seconds. Level: high. |

Both documents carry the MITRE ATT&CK references the brief asked for:

- **T1190 — Exploit Public-Facing Application** (the 429 rate-limit abuse on `/api/bookings`)
- **T1110.001 — Brute Force: Password Guessing** (the 401 bursts on `/api/login`)
- tags: `attack.t1190`, `attack.t1110.001`; references link to the ATT&CK pages.

False positives are listed in the rule (shared NAT/proxy IP, misconfigured
retrying client, health checks, a real user mistyping a password).

### Two things the validator taught us

1. **The old pipe syntax is dead.** The brief's example shape
   (`condition: selection | count() by c-ip > 5`) is deprecated — pySigma /
   sigma-cli 4.x rejects it with a condition error. Correlations replaced it,
   so the count/timeframe live in the `correlation:` block instead. The
   detection logic is identical.
2. **Bare tactic tags fail validation.** `attack.initial_access` /
   `attack.credential_access` were flagged `InvalidATTACKTagIssue`, so they
   were removed; the technique tags (`attack.t1190`, `attack.t1110.001`)
   validate cleanly.

### Threshold note

Task 1's analyzer flagged **> 5** failed requests in a minute. This rule uses
**>= 5** because the Task 2 brief and mentor check both say "5+ in
60 seconds". All three Task 1 attackers still fire under either threshold
(9, 14 and 18 in their worst 60 s windows).

## Validation — sigma-cli (installed in `.venv/`)

```
$ sigma check -i falcons_api_abuse_sigma.yml
Found 0 errors, 0 condition errors and 0 issues.
No rule errors found. / No condition errors found. / No validation issues found.
exit code: 0
```

Full output saved in `validation_output.txt`. (Run with the venv:
`.venv/bin/sigma check -i falcons_api_abuse_sigma.yml`.)

## Trigger proof — real Task 1 log data

`test_trigger.py` replays the rule's exact logic over
`../task1/falcons_api.log` (500 entries, 50 failed 429/401). Results in
`test_trigger.txt`:

| IP | Worst 60 s window | Verdict |
|----|-------------------|---------|
| 185.220.101.37 | 18 failed (10:01:02–10:01:48) | TRIGGERS |
| 45.148.10.91 | 14 failed (09:22:13–09:22:45) | TRIGGERS |
| 91.240.118.200 | 9 failed (10:37:01–10:37:35) | TRIGGERS |

Exactly the 3 attacker IPs from Task 1 fire — no legitimate IP does.

Extra check with the Sigma engine itself (`sigma_match_output.txt`):

```
$ sigma match falcons_api_abuse_sigma.yml -e events.jsonl --category webserver --product apache
| Falcons Sports Club API Abuse - Failed API Request | low | 50 |
```

All 50 failed log lines match the detection selection. (`sigma match`
evaluates per-event selections only; the count/timeframe part is proven by
`test_trigger.py` above.)

Example triggering log line:

```
185.220.101.37 - - [02/Dec/2026:10:01:02 +0500] "POST /api/bookings HTTP/1.1" 429 190 "-" "python-requests/2.32.3"
```

## Screenshots

| File | Shows |
|------|-------|
| `screenshots/1_rule_in_editor.png` | The rule file open in an editor view (full file, line numbers) |
| `screenshots/2_validator_pass.png` | `sigma check -i` passing: 0 errors, 0 issues |
| `screenshots/3_trigger_log_line.png` | The trigger test: 3 IPs fire, plus the example log line |

## Files

```
task2/
├── falcons_api_abuse_sigma.yml   # the rule (2 documents)
├── test_trigger.py               # replay of the rule logic on Task 1 logs
├── test_trigger.txt              # trigger demonstration output
├── events.jsonl                  # Task 1 log as JSONL events (for sigma match)
├── validation_output.txt         # sigma check -i output (0 errors, 0 issues)
├── sigma_match_output.txt        # sigma match output (50 events matched)
├── make_screenshots.py           # renders the 3 screenshots with PIL
├── README.md                     # this file
├── .venv/                        # sigma-cli 4.1.0 (pySigma 2.2.0)
└── screenshots/
    ├── 1_rule_in_editor.png
    ├── 2_validator_pass.png
    └── 3_trigger_log_line.png
```

## Submission

Per the brief: a public GitHub repo link was submitted plus a short note in
the portal comment box (task https://portal.ezitech.org/intern/tasks/3138).
Submitted 3 Dec 2026; **reviewed and Approved 100/100 on 4 Dec 2026**.
(Note: the portal comment field caps at 2000 characters, so the full rule
could not be pasted there — a short pointer note was submitted instead and
the complete rule is delivered via the GitHub repo link.)

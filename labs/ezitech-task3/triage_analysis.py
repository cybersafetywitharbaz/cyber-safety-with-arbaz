"""
triage_analysis.py — Falcons Sports Club API: Sigma rule FP/TP analysis.
Ezitech SOC Analyst trial, Task 3: "Build Triage Report and False Positive
Analysis".

Loads ../task1/falcons_api.log (500 Apache-format entries), applies the
Task 2 Sigma correlation logic (>= 5 HTTP 429/401 responses from the same
source IP in any sliding 60-second window), and scores the rule against
ground truth:
    malicious  = entries from the 3 known attacker IPs (Task 1)
    legitimate = all other entries

Produces the confusion matrices (IP level + event level), TPR, FPR,
precision, and the two charts used by the notebook and the report:
    charts/failed_per_attacker_ip.png
    charts/confusion_matrix.png

Run:  python3 triage_analysis.py
"""

import re
from datetime import timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
LOG_FILE = HERE.parent / "task1" / "falcons_api.log"
CHART_DIR = HERE / "charts"
CHART_DIR.mkdir(exist_ok=True)

ATTACKER_IPS = {
    "185.220.101.37",
    "45.148.10.91",
    "91.240.118.200",
}

LOG_RE = re.compile(
    r"(?P<ip>\S+) \S+ \S+ \[(?P<ts>[^\]]+)\] "
    r'"(?P<method>\S+) (?P<endpoint>\S+) [^"]*" '
    r"(?P<status>\d{3}) (?P<size>\d+)"
)

THRESHOLD = 5            # >= 5 matching events (Task 2 Sigma correlation: gte 5)
WINDOW = timedelta(seconds=60)


def load_logs(path: Path) -> pd.DataFrame:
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
                "timestamp": pd.to_datetime(d["ts"], format="%d/%b/%Y:%H:%M:%S %z"),
                "method": d["method"],
                "endpoint": d["endpoint"],
                "status": int(d["status"]),
                "size": int(d["size"]),
            })
    df = pd.DataFrame(rows).sort_values("timestamp").reset_index(drop=True)
    df["is_attacker"] = df["ip"].isin(ATTACKER_IPS)
    # Task 2 detection selection: one 429 or 401 in an Apache access log
    df["rule_match"] = df["status"].isin([429, 401])
    return df


def worst_window(times) -> tuple:
    """Largest number of events inside any 60-second sliding window."""
    n = len(times)
    j = 0
    worst = 0
    for i in range(n):
        while times[i] - times[j] > WINDOW:
            j += 1
        worst = max(worst, i - j + 1)
    return worst


def main() -> dict:
    df = load_logs(LOG_FILE)

    # ---- per-IP Sigma correlation: >=5 rule matches in any 60 s window ----
    per_ip = []
    for ip, group in df.groupby("ip"):
        matched = group[group["rule_match"]].sort_values("timestamp")
        worst = worst_window(matched["timestamp"].tolist()) if len(matched) else 0
        per_ip.append({
            "ip": ip,
            "is_attacker": ip in ATTACKER_IPS,
            "total_entries": len(group),
            "rule_matches": int(group["rule_match"].sum()),
            "worst_60s": worst,
            "flagged": worst >= THRESHOLD,
            "statuses": sorted(group["status"].unique().tolist()),
            "endpoints": sorted(group["endpoint"].unique().tolist()),
        })
    ips = pd.DataFrame(per_ip).sort_values("worst_60s", ascending=False)

    # ---- IP-level confusion matrix ----
    def count(mask_a, mask_b):
        return int((mask_a & mask_b).sum())

    tp_ip = count(ips["is_attacker"], ips["flagged"])
    fn_ip = count(ips["is_attacker"], ~ips["flagged"])
    fp_ip = count(~ips["is_attacker"], ips["flagged"])
    tn_ip = count(~ips["is_attacker"], ~ips["flagged"])
    tpr_ip = tp_ip / (tp_ip + fn_ip) if (tp_ip + fn_ip) else 0.0
    fpr_ip = fp_ip / (fp_ip + tn_ip) if (fp_ip + tn_ip) else 0.0

    # ---- event-level confusion matrix (detection selection: 429/401) ----
    tp_ev = count(df["is_attacker"], df["rule_match"])
    fn_ev = count(df["is_attacker"], ~df["rule_match"])
    fp_ev = count(~df["is_attacker"], df["rule_match"])
    tn_ev = count(~df["is_attacker"], ~df["rule_match"])
    tpr_ev = tp_ev / (tp_ev + fn_ev) if (tp_ev + fn_ev) else 0.0
    fpr_ev = fp_ev / (fp_ev + tn_ev) if (fp_ev + tn_ev) else 0.0
    precision_ev = tp_ev / (tp_ev + fp_ev) if (tp_ev + fp_ev) else 0.0

    results = {
        "total_entries": len(df),
        "distinct_ips": int(df["ip"].nunique()),
        "attacker_ips": len(ATTACKER_IPS),
        "legitimate_ips": int(df["ip"].nunique()) - len(ATTACKER_IPS),
        "malicious_entries": int(df["is_attacker"].sum()),
        "legitimate_entries": int((~df["is_attacker"]).sum()),
        "rule_matches_total": int(df["rule_match"].sum()),
        "flagged_ips": int(ips["flagged"].sum()),
        "ip": {"TP": tp_ip, "FN": fn_ip, "FP": fp_ip, "TN": tn_ip,
               "TPR": tpr_ip, "FPR": fpr_ip},
        "event": {"TP": tp_ev, "FN": fn_ev, "FP": fp_ev, "TN": tn_ev,
                  "TPR": tpr_ev, "FPR": fpr_ev, "precision": precision_ev},
        "per_ip": ips,
        "df": df,
    }

    # ---- console report ----
    print("Falcons Sports Club API — Sigma rule FP/TP analysis")
    print("=" * 55)
    print(f"Log entries parsed : {results['total_entries']}")
    print(f"Distinct IPs       : {results['distinct_ips']} "
          f"({results['attacker_ips']} attacker, "
          f"{results['legitimate_ips']} legitimate)")
    print(f"Malicious entries  : {results['malicious_entries']} "
          f"(all from the 3 attacker IPs)")
    print(f"Rule matches 429/401: {results['rule_matches_total']}")
    print(f"IPs flagged by rule : {results['flagged_ips']}")
    print()
    print("IP level (correlation: >=5 x 429/401 from one IP in 60 s):")
    print(f"  TP={tp_ip}  FN={fn_ip}  FP={fp_ip}  TN={tn_ip}")
    print(f"  True Positive Rate  = {tpr_ip:.1%}")
    print(f"  False Positive Rate = {fpr_ip:.1%}")
    print()
    print("Event level (detection selection: one 429/401):")
    print(f"  TP={tp_ev}  FN={fn_ev}  FP={fp_ev}  TN={tn_ev}")
    print(f"  True Positive Rate  = {tpr_ev:.1%}")
    print(f"  False Positive Rate = {fpr_ev:.1%}")
    print(f"  Precision           = {precision_ev:.1%}")
    print()
    print("Per-IP detection table (top by worst 60 s window):")
    print(ips[["ip", "is_attacker", "total_entries", "rule_matches",
               "worst_60s", "flagged"]].head(10).to_string(index=False))

    # ---- chart 1: failed 429/401 requests per attacker IP ----
    atk = ips[ips["is_attacker"]].sort_values("rule_matches", ascending=True)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(atk["ip"], atk["rule_matches"], color="#c0392b")
    for i, (ip, n) in enumerate(zip(atk["ip"], atk["rule_matches"])):
        ax.text(n + 0.4, i, str(n), va="center", fontsize=10)
    ax.set_xlabel("Failed requests matching the rule (HTTP 429 / 401)")
    ax.set_title("Failed requests per attacker IP (Task 1 log, 500 entries)")
    ax.set_xlim(0, max(atk["rule_matches"]) + 3)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "failed_per_attacker_ip.png", dpi=150)
    plt.close(fig)

    # ---- chart 2: confusion matrix (IP level) ----
    cm = [[tp_ip, fn_ip], [fp_ip, tn_ip]]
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
    ax.set_title("Confusion matrix — IP level\n"
                 f"TPR = {tpr_ip:.0%},  FPR = {fpr_ip:.0%}")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    print(f"\nCharts saved to {CHART_DIR}/")
    return results


if __name__ == "__main__":
    main()

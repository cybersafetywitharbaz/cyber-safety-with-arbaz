# SOCSimulator Lab: Quiet Beacon

- **Lab Name:** Quiet Beacon
- **Platform:** SOCSimulator (free tier, real-machine lab)
- **Difficulty:** Intermediate (1h 30m)
- **Status:** SOLVED 2 Dec 2026 — 7/7 tasks, 100% done, +50 XP, "Case closed"
- **Account:** arbazchuahan (Google sign-in, Free plan)

## Scenario

Incident HF-2026-1028-01, opened 08:05 UTC Wed 28 Oct by Sanne Visser: Halvorsen Freight B.V., Rotterdam. ISAC warning of "Tollgate" loader hitting Dutch freight forwarders via fake tax-office mail to finance staff, checking in ~once/minute over plain HTTP and exfiltrating files; at other victims attackers used stolen names/IBANs/BSNs to phone staff about "confirming a new bank account" ahead of the Fri 30 Oct salary run. Evidence: one hour (08:20–09:20 UTC) of office VLAN 10.20.4.0/24 PCAP, reference/assets.csv, and reference/egress-30d.csv (28 Sep–25 Oct baseline).

## Solution

**1. Machine to isolate — HF-WS-114**

10.20.4.114, Eva Lindqvist, Finance-Payroll. It made **63 HTTP GETs (~once/min)** for `/ajax/libs/jquery/3.6.0/jquery.min.js` via DNS name jsassets-cdn.example to **198.51.100.77** — an IP absent from the 30-day egress baseline. Decoys ruled out: HF-DRAFT-044 (10.20.4.44) AutoCAD FlexNet beacons to lic01.halvorsen.example:7070 (180x, every ~20s, legit per assets.csv) and eta.portcall.example etc. used by several hosts.

**2. Resolver sinkhole name — jsassets-cdn.example**

DNS answers from HF-DC01 to 198.51.100.77; 24 DNS queries from HF-WS-114. Note: the HTTP Host header was cdn.jsassets.example — that was REJECTED on submission; that domain is in the baseline (203.0.113.60, 10 office hosts in 30d) and is NOT the sinkhole name. **DNS name ≠ HTTP Host header — sinkhole the DNS name the victim actually resolves.**

**3. Second workstation — HF-WS-120**

10.20.4.120, Joris Bakker, Finance-Payroll. It queried taxportal-nl.example twice and received 198.51.100.77 from HF-DC01; no HTTP/TCP connection from HF-WS-120 to that attacker IP was seen in the PCAP. So HF-WS-120 was exposed to the same malicious DNS answer but did not beacon — isolate and check it, but the active infection is HF-WS-114.

**4. Where data went — cdn-metrics.example**

DNS exfiltration from HF-WS-114 using sequenced encoded subdomains (70 DNS queries incl. duplicates; 67 unique chunks, seq 0–66, final chunk short).

**5. What left — Payroll/exports/loonjournaal_2026-10_definitief.csv**

Rebuild path: DNS names → sort by seq → **deduplicate seq 49, 56 and 62** (duplicates initially caused a gzip CRC/length error and garbled CSV tail) → 7,424-char base32 string → 4,640-byte gzip (clean after dedupe, gzip exit 0) → POSIX tar → CSV (16,355 bytes in the tar).

**6. People Ruth writes to — 117**

The rebuilt CSV (header + 189 data rows; 190 lines) has **117 distinct personeelsnummer, 117 distinct BSN and 117 distinct IBAN**, with exactly 117 "salaris" rows (plus 54 overwerk and 18 reiskosten rows). Sanne Visser is in the file (HF01076), as the scenario states. These 117 people are the ones who must be warned — the attackers have their names, bank accounts and national ID numbers ahead of the salary run.

## Confirmed findings (lab ne verify kiye)

1. Open the case — auto-complete on opening
2. Machine to isolate — HF-WS-114
3. Resolver sinkhole name — jsassets-cdn.example
4. Second workstation — HF-WS-120
5. Where data went — cdn-metrics.example
6. What left — Payroll/exports/loonjournaal_2026-10_definitief.csv
7. People Ruth writes to — 117

Final page: "100% done, 7 of 7 tasks", "Case closed — Found 6 of 6 findings · the machine is off".

## Practical Explanation

- **Baseline is the detector:** the 30-day egress baseline is what made 198.51.100.77 stand out (absent from baseline) and what cleared the decoys (AutoCAD beacons legit, cdn.jsassets.example in baseline with 10 hosts). Without a baseline, every beacon looks the same.
- **Beaconing rhythm gives it away:** ~once/minute, 63 GETs of the same jQuery path — a "quiet beacon" hiding in a normal-looking request. Regular timing + an off-baseline destination = C2 until proven otherwise.
- **DNS exfiltration rebuild needs dedupe:** retransmitted chunks (seq 49, 56, 62) broke the gzip until removed — always deduplicate by sequence number before decoding, and verify with a clean gzip exit code.
- **The real damage is the data, not the malware:** a payroll file with 117 people's BSNs and IBANs left the network — the response is not just "isolate the machine", it is warn those 117 people before the salary-run social-engineering calls start.

## Lessons Learned

- tshark + sort/uniq/awk/grep + python3 base32/gzip/tar is the full pipeline for PCAP → DNS exfiltration → rebuilt file; each step's output must be verified (gzip exit code, CSV row counts) before trusting the result.
- The HTTP Host header and the DNS name are different things — submitting the Host header as the sinkhole name was rejected; the DNS answer chain (HF-DC01 → jsassets-cdn.example → 198.51.100.77) is what the resolver must sinkhole.
- Count distinct identifiers in the rebuilt file (117 personeelsnummer / BSN / IBAN) — the "how many people" answer comes from the data itself, not from a guess.
- Machine time left this month after this lab: 3h22m. One free lab remains: Midnight Upload.

# SAMPLE — Phishing Email Risk Analysis
## Email Risk Analyzer: Local Sample Test Report

> Sample analysis of **fictional sample emails** with a local-only Python tool (Email Risk Analyzer, prepared and tested locally for Workora Cyber Security internship Task 4; not claimed as submitted/completed). No links were opened, no real mailbox was accessed, no real brand account was tested. Brand names appear only as lookalike examples inside the samples.

| Field | Detail |
|---|---|
| Prepared by | Arbaz Ahmed Naveed — Cybersecurity Professional |
| Certifications | Fortinet NSE 1 & NSE 2 Certified |
| Method | Local .eml/text analysis: sender domain, link mismatch, credential requests, urgency, auth headers (SPF/DKIM/DMARC), attachments |
| Safety | Links never clicked; attachments never opened |

## 1. Sample results
| Sample | Score | Verdict |
|---|---|---|
| Legitimate newsletter (example.com) | **0/100** | LOW — no checked indicators found |
| Phishing sample (lookalike sender, IP link, credential + OTP request, `pdf.exe` attachment) | **100/100** | CRITICAL — treat as phishing |
| Suspicious invoice sample (zip attachment, auth softfail/none) | **54/100** | HIGH — verify via official channel |
| Pasted-text lookalike sample (shortener link, password request) | **72/100** | HIGH — do not click or enter credentials |

## 2. Why the phishing sample scored 100/100
- Sender domain `paypa1-verify.example.com` resembles a brand but is not the official domain.
- Link text showed an official-looking address but pointed to a raw IP (`192.0.2.45`, documentation/test range).
- Asked for password + one-time code; urgent suspension wording; generic greeting.
- Reply-To domain differed from sender; SPF, DKIM and DMARC all **fail**.
- Attachment `Account_Statement.pdf.exe` used a double extension to disguise an executable; URL shortener hid the real destination.

**Advice given:** do not click links, do not reply, do not open attachments; report to IT/security and delete.

## 3. How a buyer/team uses this
- Staff forward a suspicious email (headers preserved); analysis returns score, reasons in simple English, and a clear do/don't list.
- SOC triage support: prioritise CRITICAL/HIGH first, check whether others received/clicked, reset credentials + revoke sessions only where interaction is confirmed, block sender/domain/URL at gateway.
- Awareness training: real indicator breakdown teaches staff what to spot next time.

## 4. Limits (honest)
A low score is not a guarantee; a high score is strong evidence, not legal proof. Final decisions use full headers, gateway logs, and user confirmation. The tool does not open links or attachments, so it cannot judge a live payload.

## 5. Proof base
TryHackMe Level 54, 128 rooms, Advent of Cyber 24/24; SOCSimulator 1,310 XP, rank #25, 91.5% accuracy (including phishing investigations); Workora Tasks 1–2 approved 95/100, Task 3 Port Status Checker submitted for review; Email Risk Analyzer local tests above.

# SAMPLE REPORT — Lab Environment
## Linux SSH / Firewall Security Audit

> Sample audit of a fictional lab server: **lab-server.example.local** (Ubuntu training VM). No real server was accessed. Configuration values below are illustrative lab settings.

| Field | Detail |
|---|---|
| Prepared by | Arbaz Ahmed Naveed |
| Role | Cybersecurity Professional |
| Certifications | Fortinet NSE 1 & NSE 2 Certified |
| Focus areas | SOC Operations, Threat Detection, Web Security |
| Audit type | Read-only configuration review — nothing changed on the server |
| Date | 26 December 2026 |

**What you receive in a real order:** a clear hardening report — what is risky, why it matters, and the exact safe settings to apply, in priority order. You or your admin apply changes; I can re-check after remediation.

## 1. Executive Summary
Lab server risk: **High**, driven by password-based SSH with root login allowed and no brute-force protection. **7 findings: 2 High, 3 Medium, 2 Low.** All fixes are standard configuration changes; none require new software purchases. Expected residual risk after fixes and re-check: **Low**.

## 2. Scope & Authorization
Sample scope: SSH daemon settings, firewall rules (UFW), open ports/exposed services, user/sudo accounts, automatic security updates, basic auth-log settings — read-only. **Real-order rule:** audit only servers you own or have written permission to audit. No settings are changed during the audit; no data is copied.

## 3. Findings Summary
| ID | Finding (lab) | Severity |
|---|---|---|
| L-01 | SSH password login enabled, no key-only enforcement | High |
| L-02 | SSH root login permitted (`PermitRootLogin yes`) | High |
| L-03 | No fail2ban / rate limiting on SSH | Medium |
| L-04 | Firewall allows unused ports (e.g. 21 FTP, 3306 MySQL public) | Medium |
| L-05 | Automatic security updates not enabled | Medium |
| L-06 | SSH idle timeout / max auth tries not tightened | Low |
| L-07 | Auth log review/alerting not configured | Low |

## 4. Detailed Findings (condensed sample)
- **L-01 High:** Password login invites guessing. Fix: create key pair, test key login in a second session first, then set `PasswordAuthentication no`, `PubkeyAuthentication yes`, reload SSH, confirm access before closing the old session.
- **L-02 High:** Direct root login removes accountability. Fix: `PermitRootLogin no`; log in as a named admin user and use `sudo`.
- **L-03 Medium:** Unlimited attempts. Fix: install/enable fail2ban for SSH or firewall rate limiting; alert on repeated failures.
- **L-04 Medium:** Public FTP/MySQL widen attack surface. Fix: default-deny inbound, allow only needed ports (SSH, 80/443 if web), bind database to localhost or private network, remove FTP in favour of SFTP.
- **L-05 Medium:** Unpatched services stay exposed. Fix: enable `unattended-upgrades` for security updates, schedule reboot window, monitor failures.
- **L-06 Low:** Long idle sessions. Fix: `ClientAliveInterval 300`, `ClientAliveCountMax 2`, `MaxAuthTries 3`, consider `AllowUsers` for named admins.
- **L-07 Low:** No one sees attacks. Fix: review `/var/log/auth.log`, forward/alert on repeated 4625-style SSH failures (failed password bursts), weekly access review.

## 5. Safe Change Order (real orders)
1. Snapshot/backup config. 2. Add key login and test in a new session. 3. Disable root + password login. 4. Tighten firewall one rule at a time, testing access after each. 5. Enable fail2ban + auto-updates. 6. Re-scan open ports and confirm report closure.

## 6. Disclaimer
SAMPLE REPORT, fictional lab server. Real audit covers agreed scope/time; hardening reduces risk but cannot guarantee a server is free of all weaknesses. Keep backups and test access before closing sessions to avoid lockout.

## 7. About the Auditor
Arbaz Ahmed Naveed — Cybersecurity Professional, Fortinet NSE 1 & NSE 2 Certified. TryHackMe Level 54, 128 rooms, Advent of Cyber 24/24; PortSwigger 264/279 labs; Hack The Box Level 16; SOCSimulator 1,310 XP, rank #25, 91.5% accuracy. Read-only audit, simple-English report, exact settings, re-check option.

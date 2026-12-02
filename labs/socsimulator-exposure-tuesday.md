# SOCSimulator Lab: Exposure Tuesday

- **Lab Name:** Exposure Tuesday
- **Platform:** SOCSimulator (free tier, real-machine lab)
- **Difficulty:** Intermediate (site shows ~90 min / 1h 30m)
- **Status:** SOLVED 2 Dec 2026 — 8/8 tasks, 7/7 findings, +50 XP, "Case closed"
- **Account:** arbazchuahan (Google sign-in, Free plan)

## Scenario

Kestrel ticket KMS-2026-1110-019 for Brightline Plastics Ltd (Leicester). Quarterly internal scan plus a same-day external rescan held 222 critical/high findings. Vendor Larkspur advisory LRK-SA-2026-07 (published 08:00, 10 Nov 2026) reported an unauthenticated arbitrary-file-write in Courier MFT's resumable-upload handler (`/courier/upload/resumable`, double-encoded path traversal into the web root, .jsp execution), affecting Courier MFT 9.2.0–9.4.2, fixed in 9.4.3 (~40 min offline upgrade, no config workaround; upgrade does not remove files already written). Hollis Grant (fractional CISO) needed, before a single 22:00–02:00 maintenance window: what the internet can actually reach, which finding gets the window vs. can wait, whether the appliance was already compromised, and the one firewall change to sign with the rebuild.

Evidence in `~/Desktop/cases` on the lab machine (soc-ws07): BRIGHTLINE-BRIEF.txt, advisory/LRK-SA-2026-07.txt, cmdb.csv, pfSense backup, scan-internal.nessus, scan-external.nessus, 14 days of Apache access/error logs and courier.log rotations.

## Solution

**1. Internet asal mein kya reach kar sakta hai? — 172.16.50.10:8443**

Live NAT forward: wanip:443 -> DMZ_MFT:8443 ("Courier MFT - partner transfers"). CMDB BLP-MFT01 = 172.16.50.10, DMZ. Doosre forwards disabled the (9443 admin) ya restricted; Ewa ka "on 443" sirf external port hai.

**2. Kaunsa critical asal hai? — 298731**

"Larkspur Courier MFT Resumable Upload Handler Arbitrary File Write". External scan (203.0.113.18:443, Courier 9.4.2 build 9.4.2.1187) ne actively prove kiya: Nessus POST `/courier/upload/resumable?chunk=0&name=nessus%252f..%252fnessus_5f3a9c21.txt` returned **201 {"stored":16}** (patched system 403 deta). Apache 9.8, OpenSSL 9.8 aur SAML-bypass 9.1 criticals sirf version/banner-based the — exploit prove nahi hua.

**3. Kaunsa CVSS 10 wait kar sakta hai? — 10.20.10.31**

BLP-HIST01, Ostrander Historian Server <5.2.4 Unauthenticated RCE (CVSS 10.0, Production Engineering). Us ka WAN 5450 forward **DISABLED** hai (per-engineer OpenVPN se replace, alag review), aur koi DMZ filter rule us tak nahi pahunchta. Doosre 10.0s wait nahi kar sakte: Kinnard ERP 10.20.10.12:443 live-forwarded hai, Vaultrix Backup DMZ-reachable hai (Task 7 dekho).

**4. Kya ye pehle se exploit ho chuka tha? — 198.51.100.143**

14-day logs mein pehla accepted (201, not 403/405) traversal POST **05 Nov 2026 02:14:31 UTC**, name=%252e%252e...%252fping%252etxt (python-requests/2.31.0), us ke baad 02:16:02 shell upload usi IP se. Pehle ke matches (jaise 01 Nov GET 405) reject hue the; Dev ka 10 Nov test aur scanner ki knocks baad mein/rejected the.

**5. Peeche kya chhoda gaya? — cache_r7x2.jsp**

Shell `/opt/courier/webapps/courier/static/` mein likhi gayi, double-encoded traversal se, 05 Nov 02:16:02. Us raat ki pehli ping.txt shell nahi thi. Shell access us ke baad 192.0.2.77 se hua (05 Nov 02:31 GET `/courier/static/cache_r7x2.jsp?q=...` with base64 commands: id, uname, ip addr, cat datasource.properties, cat /opt/vaultrix/etc/agent.conf, 10.20.10.1–60 port scan incl. 1433/5450/6106, aur 06 Nov ko 48 MB POST). Plan: 9.4.3 image se rebuild, sirf config restore karo (web root/backups nahi), stored credentials rotate karo.

**6. Blast radius — 10.20.10.40:6106**

BLP-BAK01 Vaultrix Backup Server <12.3.1 Job Listener Unauthenticated Command Injection (CVSS 10.0). DMZ_MFT -> BLP_BAK01 any (order 10) DMZ->LAN_NETS block (order 12) se pehle pass hota hai; DMZ_MFT -> ERP_SQL 1433 EDI rule (order 13) block ke baad hai, is liye wo reachable path nahi. Dev ka "DNS ke ilawa kuch reach nahi kar sakta" ghalat tha.

**7. Hollis jo change sign kare — 1741947213**

TEMP rule "restore test MFT01 -> BAK01 (DP) remove after test" ka tracker. Band karne se kuch nahi tootega: CMDB ke mutabiq backup server agents se nightly images pull karta hai (server khud har agent se connect hota hai), is liye MFT->BAK01 backups/transfers ke liye zaroori nahi.

## Confirmed findings (lab ne verify kiye)

1. Open the case — auto-complete on opening
2. What the internet actually reaches — 172.16.50.10:8443
3. Which critical is real — 298731
4. The CVSS 10 that can wait — 10.20.10.31
5. Has it already been used — 198.51.100.143
6. What was left behind — cache_r7x2.jsp
7. Blast radius — 10.20.10.40:6106
8. The change Hollis signs — 1741947213

Final page: "Case closed — Found 7 of 7 findings · the machine is off", Operation completed Dec 2, 2026.

## Practical Explanation

- **Scan ke 222 findings ≠ 222 real risks:** version/banner-based criticals (Apache 9.8, OpenSSL 9.8) sirf guess the; sirf wohi finding "real" hai jo actively prove hui (Nessus POST ne 201 + stored file diya). External scan se verify karo, phir priority tay karo.
- **Exposure = reachable, sirf vulnerable nahi:** CVSS 10.0 wala Historian wait kar sakta hai kyunke us ka WAN forward disabled hai aur koi DMZ rule us tak nahi pahunchta — jabke kam score wala MFT urgent hai kyunke internet se live-forwarded hai. Firewall + NAT rules hi asal exposure batate hain.
- **Patch ≠ cleanup:** 9.4.3 upgrade vulnerability band karta hai, pehle se likhi hui shell (cache_r7x2.jsp) ko nahi hatata. Compromised appliance ka plan: rebuild from clean image, config only restore, credentials rotate.
- **Firewall rule order matters:** DMZ_MFT -> BAK01 rule (order 10) block (order 12) se pehle pass hota hai — is liye backup server reachable tha. Rule order padhna hi blast radius batata hai.
- **TEMP rules ko remove karo:** "restore test ... remove after test" wala rule reh gaya tha — TEMP rule ka kaam khatam ho to usay band karna hi sahi fix hai.

## Lessons Learned

- Nessus output ko `tools/nessus-csv.py` se, pfSense backup ko `tools/pf-rules.py` se, aur logs ko `zcat` + grep se parse karna — alag sources ko cross-check karne se poori kahani banti hai (scan + firewall + logs + CMDB).
- Double-encoded traversal (`%252e%252e`) ka pehla accepted POST (201) hi compromise ka start tha — 403/405 wale attempts sirf noise the.
- Machine slot note: free tier mein ek waqt mein 1 machine — pichla lab complete hone ke baad bhi us ki machine chal rahi thi, is liye naya lab start karne se pehle purani machine cancel/delete karni pari. (Machine time bacha hua: 4h03m is month.)

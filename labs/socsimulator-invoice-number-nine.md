# SOCSimulator Lab: Invoice Number Nine

- **Lab Name:** Invoice Number Nine
- **Platform:** SOCSimulator (free tier, real-machine lab)
- **Difficulty:** Easy (45m)
- **Status:** SOLVED 2 Dec 2026 — 7/7 tasks, +25 XP, leaderboard #29 this week
- **Account:** arbazchuahan (Google sign-in, Free plan)

## Scenario

Larkspur Provisions ko "Overdue: Invoice NGD-0009" ke naam se Northgate Dairy ki taraf se ek email aayi. SOC lead Emeka Okafor ne case assign kiya; Priya Raman ne report kiya ke us ne invoice kholi, sign-in manga gaya, us ne password type kiya, phir real Northgate site par redirect ho gayi. Lab ka goal: "Find what the mail really is, every mailbox and password it reached, and whether a password was used."

Lab machine: soc-ws07, case files `~/Desktop/cases` mein (brief, reports.csv, reported/*.eml, reference/vendor-master.csv, mail/message-trace-2026-10-29.csv, proxy/access.log, idp/signins-2026-10-29.jsonl).

## Solution

**1. Asli supplier ya nakli? — northqatedairy.example**

Genuine Northgate = `northgatedairy.example`, `accounts@northgatedairy.example` (reference/vendor-master.csv). RPT-41207 aur RPT-41208 ke From/DMARC header.from mein `northgatedairy.example` likha tha, lekin asal sender `ar-team@northqatedairy.example` tha — **q, not g** (lookalike domain). Return-Path `bounce...@bounce.sendpro-mail.example`, Received from `sp-mta07.sendpro-mail.example [203.0.113.58]`, SPF pass sirf sendpro-mail ke liye, DMARC none.

**2. Button kahan jata hai? — www.tidewater-events.example**

Button ka visible text `portal.northgatedairy.example` dikhata tha, lekin HTML href tha `https://www.tidewater-events.example/wp-content/uploads/2026/10/ngd/?inv=0009&r=...` — `r=` base64 recipient hai (cHJhbWFu = praman, bWhhbGU= = mhale).

**3. Har report attack nahi hoti — 198.51.100.20**

RPT-41211 legitimate thi: From `accounts@northgatedairy.example`, SPF/DKIM/DMARC pass (p=reject), Received from `mail.northgatedairy.example [198.51.100.20]`, link `northgate.paybridge.example`. `grep -B2 'by mx1'` se confirm hua ke sirf RPT-41211 DMARC pass karti hai.

**4. Kitni door tak phaila? — 5 delivered mailboxes**

`mail/message-trace-2026-10-29.csv` mein NGD-0009 + northqatedairy par `grep -c Delivered` = **5 Delivered** (praman, tbecker, mhale, dfolau, kwhite), 1 Failed (accounts.payable).

**5. Kis ne aur password diya? — dfolau@larkspur-provisions.example**

`proxy/access.log` mein tidewater/next.php: MX gateway 10.20.0.25 ne links fetch kiye, phir user GETs — praman (10.20.14.31/LP-WS-031), mhale (10.20.14.37), dfolau (10.20.15.12/LP-WS-112) — aur `.../next.php` par POST (4936 bytes) **sirf praman aur dfolau** se aaya. Marcus ne click kiya lekin POST nahi kiya.

**6. Kya password istemal hua? — 198.51.100.143**

`idp/signins-2026-10-29.jsonl`: praman/dfolau ke normal sign-ins MFA hain, 192.0.2.10 se, named devices par. dfolau ka proxy POST ke baad **2026-10-29T09:38:02Z IMAP4 singleFactorAuthentication sign-in, 198.51.100.143 se, koi device name nahi, errorCode 0 (success)** — attacker ne stolen password se IMAP login kiya. praman ki bhi usi IP se failed IMAP attempt thi 09:24:18Z (errorCode 50126).

## Confirmed findings (lab ne verify kiye)

1. Open the case — machine start par complete
2. Supplier or impostor? — northqatedairy.example
3. Where the button goes — www.tidewater-events.example
4. Not every report is the attack — 198.51.100.20
5. How far did it spread? — 5
6. Who else gave it away? — dfolau@larkspur-provisions.example
7. Was the password used? — 198.51.100.143

Final page: "100% done, 7 of 7 tasks", "Case closed".

## Practical Explanation

- **Lookalike domain** (northqatedairy vs northgatedairy) aur **display text vs real href** — phishing ki do classic nishaniyan; header.from par bharosa nahi, Return-Path + Received + DMARC dekho.
- **DMARC p=reject** wali legitimate mail vs **DMARC none** wali spoofed mail — authentication results se farq saaf hota hai.
- **Message trace** batata hai kitne mailboxes tak attack pahuncha; **proxy log** batata hai kis ne click kiya aur kis ne credentials POST kiye; **IdP sign-in log** batata hai password asal mein istemal hua ya nahi (single-factor IMAP, unknown IP, no device = compromise).
- Click karna aur credentials dena alag hain: Marcus ne click kiya lekin password nahi diya — us ka account mehfooz raha.

## Lessons Learned

- Email headers ko layer by layer parho: From, Return-Path, Received, SPF, DKIM, DMARC — ek field kaafi nahi.
- Link par hover/click se pehle asal href check karo; base64 `r=` parameter recipient tracking hota hai.
- Incident mein teen logs milao: mail trace (scope), proxy (clicks + POSTs), IdP (password reuse) — teeno mil kar poori kahani banate hain.
- Legitimate report ko attack samajh kar galat sender block na karo — RPT-41211 asal Northgate thi.

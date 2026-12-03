# SOCSimulator Operation: Who Else Clicked? One Fake Portal, Two Hundred Inboxes

- **Operation Name:** Who Else Clicked? One Fake Portal, Two Hundred Inboxes
- **Platform:** SOCSimulator (free tier, investigation — no machine lab)
- **Difficulty:** Intermediate (1h 30m)
- **Status:** SOLVED 3 Dec 2026 — 11/11 tasks, +50 XP
- **Account:** arbazchuahan (Google sign-in, Free plan)
- **URL:** https://www.socsimulator.com/training-operations/who-else-clicked-aitm-portal-department

## Scenario

Larkfield Logistics ko "Q4 shift rota" ke naam se ek email aayi jo internal roster portal jaisi lagti thi. SOC ko ye pata lagana tha: mail asal mein kahan se aayi, link asal mein kahan le jata hai, kitne logon tak pahuncha, kis ne click kiya, kis ne password type kiya, aur attacker ne compromised accounts se kya kiya. Ye ek AiTM (Adversary-in-the-Middle) phishing case hai — attacker beech mein baith kar login aur MFA bhi relay karta hai.

## Solution

**1. Asli sender kaun hai? — ops-rosterportal.example**

Mail dekhne mein internal roster portal ki taraf se lagti thi, lekin asal sender `rota@ops-rosterportal.example` tha — **ops-rosterportal.example**, jo company ka asal domain nahi hai. SPF/DKIM/DMARC is domain ke liye pass the, is liye mail inbox mein aaram se pahunch gayi — authentication pass hona ye sabit nahi karta ke sender legitimate hai, sirf ye ke domain ka malik mail bhej raha hai.

**2. Link asal mein kahan jata hai? — login.rosterview-share.example**

Button/link `https://ops-rosterportal.example/r/q4-rota` par jata tha, jo redirect kar ke **login.rosterview-share.example** par le jata hai — wahan `/common/oauth2/v2.0/authorize` par asal Microsoft-style sign-in page ka clone tha. Ye AiTM relay hai: user yahan apna password + MFA type karta hai aur attacker beech mein session token chura leta hai.

**3. Mail kis ko forward hui? — callum.fraser@larkfieldlogistics.example**

Mila Karim ne mail forward ki thi: **callum.fraser@larkfieldlogistics.example** ko, subject "FW: Q4 shift rota", **2026-09-22 09:32:59** par. Forward hone se attack ka scope badh gaya — original recipients ke ilawa ek aur mailbox bhi expose hui.

**4. JunkFolder se kis ne click kiya? — ruben.nasser@larkfieldlogistics.example**

**ruben.nasser@larkfieldlogistics.example** ne Junk Folder mein pari hui mail par click kiya. Junk mein jana bhi attack ko nahi rokta — user ne wahan se bhi link khola.

**5. AiTM ka IP kaun sa hai? — 185.238.2.195**

AiTM relay ka IP **185.238.2.195** (Netherlands) hai — Edge browser, unmanaged device. Sab se pehle click karne wali **Hana Raman** thi, **09:11** par. Is IP se aane wale sign-ins normal staff pattern se bilkul alag the (naya country, naya browser, unmanaged device).

**6. Doosra stage kahan se aaya? — ASN 210558**

Attack ke doosre stage ka ASN **210558** hai — IPs **193.26.115.199** aur **193.26.115.210** (Germany, Chrome). Pehla stage (AiTM relay, Netherlands) sirf credentials pakadta hai; doosra stage (Germany) stolen session se asal kaam karta hai — yehi separation attacker ki pehchan hai.

**7. Blocked account bhi password de chuka — liam.whitlock@larkfieldlogistics.example**

**liam.whitlock@larkfieldlogistics.example** ka sign-in block hua (error **53003** — conditional access block), lekin us ka password pehle hi expose ho chuka tha: **09:34:08 par 185.238.2.195 se** aur **09:39:45 par 193.26.115.16 se** attempts aayi. Block hona compromise ko nahi rokta — password reset phir bhi zaroori hai.

**8. Kaun sa device join hua? — DESKTOP-54521F46**

Attacker ne **DESKTOP-54521F46** naam ka device tenant mein join kar liya — **Dana Whitlock** ke naam par, **09:13:04** par, **193.26.115.221** se. Joined device ka matlab hai attacker ke paas persistent access hai, sirf ek session nahi.

**9. Hana Raman ka inbox rule — 09:15:02, 193.26.115.210**

**Hana Raman** ke mailbox mein **09:15:02** par **193.26.115.210** se ek inbox rule banaya gaya jo **payroll/bank wali mail chhupata** hai — classic persistence + fraud ki tayyari. Abhi tak **koi payment nahi bheji gayi**, lekin rule ka maqsad saaf hai: bank/payroll ki mail aage chhupani thi taake fraud chhup sake.

**10. Containment — kya karna hai?**

- 4 compromised accounts (Dana Whitlock, Hana Raman, Bruno Haddad, Freya Griffiths) **aur** blocked-but-exposed Liam Whitlock — sab ke **password reset + sessions revoke** karo
- Joined device **DESKTOP-54521F46 delete** karo
- Hana ke mailbox se **authenticator aur chhupane wala rule remove** karo
- Replay range **block** karo (193.26.115.x / ASN 210558)

**11. Poora funnel — 200 / 194 / 31 / 21 / 6 / 4**

- **200 sent** → **194 reached** (6 deliver nahi hui) → **31 clicked** → **21 visited** (landing page tak pahunche) → **6 typed** (credentials diye) → **4 compromised** (Dana Whitlock, Hana Raman, Bruno Haddad, Freya Griffiths). 2 ne password diya lekin compromise nahi hue (Liam block hua, ek aur fail hua).

## Confirmed findings (lab ne verify kiye)

1. True sender — ops-rosterportal.example (rota@ops-rosterportal.example, SPF/DKIM/DMARC pass)
2. Final landing host — login.rosterview-share.example via https://ops-rosterportal.example/r/q4-rota → /common/oauth2/v2.0/authorize
3. Extra forwarded recipient — callum.fraser@larkfieldlogistics.example (Mila Karim, FW: Q4 shift rota, 2026-09-22 09:32:59)
4. JunkFolder clicker — ruben.nasser@larkfieldlogistics.example
5. AiTM IP — 185.238.2.195 (Netherlands, Edge, unmanaged; earliest clicker Hana Raman 09:11)
6. Second-stage ASN — 210558 (193.26.115.199 / 193.26.115.210, DE, Chrome)
7. Blocked-but-password-exposed — liam.whitlock@larkfieldlogistics.example (error 53003, 09:34:08 from 185.238.2.195 and 09:39:45 from 193.26.115.16)
8. Joined device — DESKTOP-54521F46 (Dana Whitlock, 09:13:04, 193.26.115.221)
9. Hana Raman inbox rule — 09:15:02 from 193.26.115.210, hiding payroll/bank mail, no payment yet sent
10. Containment — revoke/reset the 4 compromised plus the blocked account, delete joined device, remove authenticator and hiding rule, block the replay range
11. Funnel — 200 sent / 194 reached / 31 clicked / 21 visited / 6 typed / 4 compromised (Dana Whitlock, Hana Raman, Bruno Haddad, Freya Griffiths)

Final page: "100% done, 11 of 11 tasks".

## Practical Explanation

- **AiTM phishing** sirf password nahi churaata — relay beech mein baith kar MFA bhi pass kar deta hai, is liye MFA hona kaafi nahi; **phishing-resistant MFA** (FIDO2/passkey) aur conditional access (compliant device, known location) zaroori hain.
- **SPF/DKIM/DMARC pass** ka matlab legitimate sender nahi hota — attacker apna domain bana kar ye sab pass kar sakta hai. Domain ka naam aur brand se match karna dekho, sirf authentication nahi.
- **Forward aur Junk Folder** scope badha dete hain: ek forward hui mail ne naya victim banaya, aur Junk mein pari mail bhi click hui — user training sirf inbox tak mehdood nahi honi chahiye.
- **Do stages, do ASNs** (Netherlands relay → Germany replay) — attacker infrastructure ka pattern hai; sirf pehla IP block karna kaafi nahi, replay range bhi block karo.
- **Inbox rule = persistence**: attacker mailbox mein rule bana kar finance mail chhupata hai taake fraud der se pata chale. Har compromise ke baad **mailbox rules check karna** lazmi hai.
- **Blocked ≠ safe**: Liam ka sign-in block hua (53003) lekin password pehle hi leak ho chuka tha — block hone wale accounts ka bhi password reset karo.

## Lessons Learned

- Phishing ka jawab sirf "link mat kholo" nahi — display domain, redirect chain aur final landing host teeno check karo.
- Funnel numbers (200 → 194 → 31 → 21 → 6 → 4) batate hain ke har stage par kitne log girte hain — awareness training ka asar inhi numbers se naapa jata hai.
- Compromise ke baad teen cheezein lazmi: sessions revoke, joined devices delete, aur mailbox rules/authenticators check — warna attacker wapas aa jata hai.
- IdP sign-in log mein error code, IP, browser aur device ko mila kar dekho — ek field se kuch sabit nahi hota, pattern se hota hai.

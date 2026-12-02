# SOCSimulator Lab: Who Said Yes

- **Lab Name:** Who Said Yes
- **Platform:** SOCSimulator (free tier, real-machine lab)
- **Difficulty:** Easy (55m)
- **Status:** SOLVED 2 Dec 2026 — 8/8 tasks, 100% done, +25 XP, "First blood" notice
- **Account:** arbazchuahan (Google sign-in, Free plan)

## Scenario

Quillfield Freight Systems (Leeds), ticket KMS-2026-1030-007, requester Gwen Oduya. Marek Halloran (mhalloran@quillfield.example, Senior Sales Engineer) ne report kiya: raat 02:00 ke baad us ka phone sign-in requests se buzz kar raha tha, us ne kai dafa "no" kaha, phir band karne ke liye approve kar diya — aur ek naya MFA device add ho gaya. Gwen ne poocha: Marek ke account ke saath kya hua, attacker ne us se kya kiya, kya Ines Calloway (push report mein top par) is mein shaamil thi, aur exactly kya revoke/remove/reset karna hai.

Evidence lab machine (soc-ws12) par `~/Desktop/cases` mein: `idp/system-log.jsonl` (Okta System Log, Thu 07:00–Fri 07:30 UTC) aur `staff-devices.csv` (25 staff).

## Solution

**1. Kitni dafa push kiya gaya? — 14**

Marek ke `user.mfa.okta_verify.deny_push` events 2026-10-30T00:00 se us ke 07:19 email tak = **14 denies** (pichle din ka ek daylight deny mila kar total 15). Ye **MFA fatigue attack** hai — attacker baar baar push bhejta hai jab tak victim thak kar "approve" na kar de.

**2. "Yes" kahan gaya? — AS64511**

Raat ki approval **203.0.113.87, AS64511 Brightspan Hosting B.V., Amsterdam** se aayi, 02:18 UTC. Marek ke normal networks: Pennine Fibre (192.0.2.10, AS64500, Leeds), Tallis Mobile (198.51.100.201, AS64503, Harrogate), Northvale Broadband (198.51.100.20, AS64501, Harrogate) — attacker IP in mein se koi nahi.

**3. Kya Marek hi target tha? — 3 accounts**

Attacker IP 203.0.113.87 se **3 distinct accounts** dikhe: mhalloran (Marek — session start hua), jfairley (Jonah Fairley) aur sdunmore (Sasha Dunmore) — aakhri dono ke session starts FAILURE rahe.

**4. Kya Ines shaamil thi? — QF-LT-0418 (nahi)**

Ines ki shaam ki pushes sab us ke normal IP **198.51.100.27** se aayi thin, Outlook on Mac OS X 14.6 se — 38 pushes, us ke apne laptop ki stuck app. Us ka asset tag **QF-LT-0418** (MacBook Air 13 (M2)). Wo attacker nahi thi. (Pehle "MacBook Air 13 (M2)", "1" aur "198.51.100.27" submit kiye — reject hue; asset tag accept hua.)

**5. Doosra phone — guoIVS0BSAhchwTx12P5**

Attacker ne ek device enroll kiya jiska naam "iPhone" tha lekin platform **ANDROID** tha, enrolled 2026-10-30T02:19:32Z, attacker IP/session se. Marek ka asal phone "Marek's iPhone" hai, iOS, ID guo9xEM43JM8ROFX6hIs. (Sirf "ANDROID" likhna reject hua — device ID chahiye tha.)

**6. Attacker ne kya khola? — Tenant Admin Console**

Attacker session ne Quillfield CRM aur **Tenant Admin Console** khola. Marek ki Thursday sessions mein Tenant Admin Console kabhi use nahi hua — ye attacker ki pehchan hai.

**7. Kya wo wapas aaya? — 203.0.113.191**

Doosri visit **2026-10-30T06:12 UTC, 203.0.113.191, AS64507 Corvane Cloud GmbH, Frankfurt** se — enrolled ANDROID device se MFA success, phir Tenant Admin Console khola.

## Confirmed findings (lab ne verify kiye)

1. Open the case — machine start par complete
2. How hard was he pushed? — 14
3. Where did the yes go? — 64511
4. Was Marek the only target? — 3
5. Is Ines part of it? — QF-LT-0418
6. The second phone — guoIVS0BSAhchwTx12P5
7. What did they open? — Tenant Admin Console
8. Did they come back? — 203.0.113.191

Final page: "100% done, 8 of 8 tasks", "Case closed".

## Practical Explanation

- **MFA fatigue (push bombing):** attacker victim ko lagatar push notifications bhejta hai; victim ghalti se ya thak kar ek dafa approve kar deta hai — aur attacker andar. Bachao: number-matching MFA, push ko sirf trusted device/location se allow karna, aur "approve to make it stop" ki aadat khatam karna.
- **Baseline banao, phir anomaly dhoondo:** Marek ke normal networks/IPs/ASNs aur devices ka baseline (staff-devices.csv + pehle ke sessions) hi attacker IP, naye ANDROID device aur Tenant Admin Console access ko alag karta hai.
- **Har topper mujrim nahi hota:** Ines push count mein top par thi, lekin us ke pushes us ke apne IP/device se the — stuck Outlook app, attack nahi. Evidence ko IP + user-agent + device se cross-check karo, sirf count se faisla na karo.
- **Attacker wapas aata hai:** pehli kamyabi ke baad attacker enrolled device se dobara aaya (06:12 UTC) — is liye sirf password reset kaafi nahi: rogue device remove karo, sessions revoke karo, phir reset karo.

## Lessons Learned

- Okta System Log mein `jq`/`grep`/`sort`/`uniq -c` se eventTypes, session starts, MFA successes aur device enrollments ko pivot karo — attacker IP par pivot karne se poori kahani khulti hai.
- Device ka naam dhoka de sakta hai ("iPhone" naam, ANDROID platform) — platform + enrollment time + session IP dekho.
- Lab ke answers exact format mein chahiye the (AS number, asset tag, device ID) — pehle ki rejected submissions se seekha ke lab kis cheez ko "finding" manta hai.

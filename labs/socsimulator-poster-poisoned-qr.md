# SOCSimulator Operation: Poster with a Poisoned QR — Event Lures and a Sign-in Relay Kit

- **Operation Name:** Poster with a Poisoned QR: Event Lures and a Sign-in Relay Kit
- **Platform:** SOCSimulator (free tier, investigation — no machine lab)
- **Difficulty:** Intermediate (1h 30m)
- **Status:** SOLVED 3 Dec 2026 — 10/10 tasks, +50 XP
- **Account:** arbazchuahan (Google sign-in, Free plan)
- **URL:** https://www.socsimulator.com/training-operations/event-poster-qr-google-relay-kit

## Scenario

Teverin Policy ke staff ko "Roundtable on Europe and Indo-Pacific Supply Chain Security, 6 August" ke naam se ek event invitation aayi, aur office mein lage event posters par QR codes the. Dono — email aur poster — ek hi sign-in relay kit ki taraf le jate the: Google sign-in ka clone jo credentials aur session chura leta hai. SOC ko ye pata lagana tha: mail asal mein kahan se aayi, QR code kahan le jata hai, kis ne sign-in kiya, attacker ne kis file tak pahuncha, aur Monday ke reset ke baad Tuesday ko dobara kaise ghus gaya.

## Solution

**1. Asal sender kaun hai? — tonn9127@gmail.com**

Invitation **tonn9127@gmail.com** se aayi thi — ek aam Gmail address, koi official event domain nahi. Subject: "Invitation: Roundtable on Europe and Indo-Pacific Supply Chain Security, 6 August", bheji gayi **2026-07-27 09:41** par. Gmail se event invite aana pehli nishani thi.

**2. Link asal mein kahan jata hai? — google.natrlyi.com**

Email mein dikhaya gaya link **forms.gle/YE1Gaikx8cbVzSez8** (Google Forms jaisa) tha, lekin asal destination **google.natrlyi.com** tha — **natrlyi, not google**. Ye relay kit ka host hai: Google sign-in page ka clone jo credentials pakad kar asal Google par forward karta hai.

**3. Kitne recipients ne kabhi click nahi kiya? — 5 Inbox recipients**

**5 Inbox recipients** ne mail par kabhi click nahi kiya — wo mehfooz rahe. Click na karna hi is attack se bachne ka sab se asaan tareeqa tha, kyun ke relay kit sirf unhi ko pakadti hai jo sign-in karte hain.

**4. Monday ka victim — mei.lin@teverinpolicy.example**

**Mei Lin** (mei.lin@teverinpolicy.example) Monday ko shikar hui: **login_success 10:33, 192.0.2.214 se** — jab ke us ka normal IP **198.51.100.44** hai. Us ke baad **passkey_enrolled 10:47, usi IP (192.0.2.214) se** — attacker ne us ke account mein **apni passkey enroll kar li**, taake password badalne ke baad bhi andar aa sake. Mei Lin ne usi IP se **3 files download** ki.

**5. Tuesday ka victim — kai.lo@teverinpolicy.example**

**Kai Lo** (kai.lo@teverinpolicy.example) Tuesday ko shikar hua: **login_success 08:54, 192.0.2.217 se**. Alag din, alag IP, wahi kit — attacker ne doosre din doosre victim ko pakda.

**6. Poster ka QR code kahan jata hai? — google.centerhoti.com**

Office poster par lage QR code ka host **google.centerhoti.com** hai — phir wahi trick, **centerhoti, not google**. DNS query **2026-07-28 08:52:06** par **10.44.60.53** se aayi — matlab kisi ne office ke andar se poster ka QR scan kiya tha. Email aur poster — dono raste ek hi kit par khatam hote hain.

**7. Dono identities ke neeche common file — Track2-Brussels-readout-2026-07.docx**

Dono victims ke accounts se ek hi file download hui: **Track2-Brussels-readout-2026-07.docx** — **Mei Lin ne Tuesday 07:16 par 192.0.2.217 se** download ki, aur **Kai Lo ne bhi usi IP (192.0.2.217) se** download ki. Ek hi file, ek hi attacker IP, do identities — ye sabit karta hai ke dono sessions ek hi attacker ke haath mein the.

**8. Task 9 ka jawab — passkey_enrolled**

Monday ko Mei Lin ka **password aur cookies reset** kar diye gaye, lekin Tuesday ko attacker phir andar aa gaya. Kyun? Kyun ke us ne Monday ko **passkey_enrolled** kar li thi — **Tuesday relay entry mein password istemal hi nahi hua**, attacker ne enroll ki hui passkey se sign-in kiya. Password reset passkey ko nahi rokta — yehi is case ki sab se bari seekh hai.

**9. Task 10 ka jawab — C**

Sahi containment (option C): **password aur cookies reset karo, har unrecognised sign-in method (passkeys/authenticators) remove karo, recovery phone/email check karo, kit ke hosts block karo, aur posters utaar do.** Sirf password badalna kaafi nahi — jab tak attacker ki passkey account mein hai, wo wapas aata rahega.

## Confirmed findings (lab ne verify kiye)

1. Actual sender — tonn9127@gmail.com ("Invitation: Roundtable on Europe and Indo-Pacific Supply Chain Security, 6 August", 2026-07-27 09:41)
2. Real link destination — google.natrlyi.com (shown as forms.gle/YE1Gaikx8cbVzSez8)
3. Inbox recipients who never clicked — 5
4. Monday victim — mei.lin@teverinpolicy.example (login_success 10:33 from 192.0.2.214 vs normal 198.51.100.44, passkey_enrolled 10:47 from same IP); downloaded 3 files from 192.0.2.214
5. Tuesday victim — kai.lo@teverinpolicy.example (login_success 08:54 from 192.0.2.217)
6. Poster QR host — google.centerhoti.com (DNS 2026-07-28 08:52:06 from 10.44.60.53)
7. Common file under both identities — Track2-Brussels-readout-2026-07.docx (Mei Lin Tuesday 07:16 from 192.0.2.217, also Kai Lo from 192.0.2.217)
8. Task 9 answer — passkey_enrolled (Tuesday relay entry used no password, so Monday password/cookie reset did not hold)
9. Task 10 answer — C: reset password/cookies, remove every unrecognised sign-in method, check recovery phone/email, block kit hosts and take posters down
10. Attack chain — Gmail invite + poster QR → lookalike Google relay kit → credential theft → attacker-enrolled passkey → persistent access across password reset

Final page: "100% done, 10 of 10 tasks".

## Practical Explanation

- **Lookalike domain** (natrlyi / centerhoti vs google) aur **display text vs real href** — is case mein yehi do nishaniyan thi, bilkul Invoice Number Nine wali phishing jaisi. QR code is se bhi khatarnak hai: user link dekh hi nahi sakta, scan karte hi chala jata hai.
- **Relay kit (AiTM)** password ke saath session bhi chura leti hai — is liye sirf password reset kaafi nahi hota; **sessions/cookies bhi revoke** karne hote hain.
- **Attacker-enrolled passkey** sab se bara sabak hai: passkey phishing-resistant hoti hai jab **user** use karta hai, lekin jab **attacker** khud account mein passkey enroll kar le to wo us ke liye persistent backdoor ban jati hai. Har compromise ke baad **sign-in methods ki list** check karna lazmi hai — sirf password badalna kaafi nahi.
- **Do raste, ek kit**: email link aur poster QR dono ek hi attacker infrastructure par khatam hote the. Ek raste ko band karna kaafi nahi — **dono ko** band karna hota hai (hosts block + posters utaaro).
- **File overlap se attribution**: ek hi file (Track2-Brussels-readout-2026-07.docx) ka do identities se ek hi IP se download hona sabit karta hai ke dono sessions ek hi attacker ke the — yehi correlation incident response mein kaam aata hai.

## Lessons Learned

- QR code scan karne se pehle socho: QR mein chhupa link nazar nahi aata — sirf trusted posters ke QR scan karo, aur sign-in page ka domain check karo.
- Password reset ke baad **hamesha** sign-in methods (passkeys, authenticators, recovery phone/email) check karo — attacker aksar in mein apna tareeqa chhupa kar jata hai.
- Physical aur digital attack ek hi campaign ho sakte hain: poster aur email dono ko ek saath investigate karo.
- Normal IP vs attacker IP ka farq (198.51.100.44 vs 192.0.2.214/217) — IdP log mein baseline janna hi anomaly pakadne ka tareeqa hai.

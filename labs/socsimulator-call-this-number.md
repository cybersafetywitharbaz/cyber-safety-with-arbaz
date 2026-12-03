# SOCSimulator Operation: Call This Number — The Debt-Relief Email With Nothing to Click

- **Operation Name:** Call This Number: The Debt-Relief Email With Nothing to Click
- **Platform:** SOCSimulator (free tier, walkthrough — no machine lab)
- **Difficulty:** Easy (45m)
- **Status:** SOLVED 3 Dec 2026 — 6/6 tasks, +25 XP
- **Account:** arbazchuahan (Google sign-in, Free plan)
- **URL:** https://www.socsimulator.com/training-operations/debt-relief-callback-number-walkthrough

## Scenario

Calder Mesa Insurance ke staff ko "Hardship Relief Program" (debt-relief) ke naam se ek email aayi — is mein **koi link nahi tha, koi attachment nahi thi, sirf ek phone number tha** jise call karne ko kaha gaya tha. Ye vishing hai (voice phishing): victim khud attacker ko call karta hai, aur phone par use baaton mein la kar sensitive maloomat ya file nikalwai jati hai. SOC ko ye pata lagana tha: mail kahan se aayi, number kya hai, kitne logon tak pahuncha, kis ne call ki, kya file bahar gayi, aur attacker ne wapas kab call ki.

## Solution

**1. Sender kaun hai? — peasaeylyi7281@outlook.com**

Mail **peasaeylyi7281@outlook.com** se aayi thi — ek aam Outlook address, sender ka naam **Scarlet Orofino**, subject **"Hardship Relief Program"**. Koi company domain nahi, koi official sender nahi — pehli nishani yehi thi.

**2. Email mein callback number kya hai? — 469-555-0136**

Email mein diya gaya number **469-555-0136** hai. Link ya attachment na hona is mail ko filters se bacha leta hai — na koi malicious URL hai, na koi file — sirf ek number, jo bilkul masoom lagta hai.

**3. Kitne mailboxes tak campaign pahuncha? — 9**

**9 agency mailboxes** ko wahi campaign mila — ye ek targeted attack nahi, ek **mass campaign** thi. 9 mein se jo bhi call karta, wo shikar ban jata.

**4. Sab se lambi outbound call kis ki thi? — deanna.ruiz@caldermesa-insurance.com**

**Deanna Ruiz** (deanna.ruiz@caldermesa-insurance.com) ne **+14695550136** par sab se lambi call ki — **caller +12145550105 se, 1412 seconds (lagbhag 23.5 minute), 2026-08-19** ko. 23 minute ki call ka matlab hai attacker ko poora waqt mila: trust banana, sawal-jawab, aur file mangwana.

**5. Kaun si file bahar gayi? — EarningsStatement_2026-08-14_E10425.pdf**

Call ke baad file bahar gayi: **EarningsStatement_2026-08-14_E10425.pdf** — **outbound mail 2026-08-19 11:06:14** par attacker ke address par bheji gayi, **attachment count 1**. Ye earnings statement hai — salary/financial maloomat, jo agle fraud (loan, identity theft) ke liye istemal ho sakti hai.

**6. Attacker ne wapas kab call ki? — 16:20 UTC, 2026-08-19**

Attacker ne khud bhi wapas call ki: **16:20 UTC, 2026-08-19** par, **caller +14695550136 se Deanna Ruiz ko inbound call**. Pehle victim call karta hai, phir attacker wapas call kar ke pressure daalta hai — ye vishing ka doosra round hota hai, aksar "verification" ya "urgent action" ke bahane.

## Confirmed findings (lab ne verify kiye)

1. Sender — peasaeylyi7281@outlook.com (Scarlet Orofino, "Hardship Relief Program")
2. Callback number in email — 469-555-0136
3. Agency mailboxes that received the same campaign — 9
4. Longest outbound call to +14695550136 — deanna.ruiz@caldermesa-insurance.com, caller +12145550105, 1412s on 2026-08-19
5. File taken / mailed out — EarningsStatement_2026-08-14_E10425.pdf (outbound mail 2026-08-19 11:06:14 to the attacker address, attachment count 1)
6. Attacker callback inbound call — 16:20 UTC on 2026-08-19 (caller +14695550136 to deanna.ruiz)

Final page: "100% done, 6 of 6 tasks".

## Practical Explanation

- **Vishing mein koi link nahi hota** — is liye URL filters, attachment scanners aur sandbox kuch nahi pakadte. Email bilkul saaf lagti hai; attack tab shuru hota hai jab victim **khud call karta hai**. Is ka jawab sirf user awareness hai: kisi bhi email mein diye gaye number par call karne se pehle official website ya directory se number verify karo.
- **Call duration = exposure**: 1412 seconds ki call mein attacker ne trust banaya, sawal pooche, aur file nikalwai. Lambi call hamesha gehra compromise batati hai — chhoti call mein sirf "wrong number" hota hai.
- **Email + phone + file** — teeno logs milao: mail log batata hai campaign kitni badi thi (9 mailboxes), call log batata hai kis ne call ki aur kitni der, mail-out log batata hai kya file gayi. Koi ek log poori kahani nahi batata.
- **Callback bhi attack ka hissa hai**: attacker ka 16:20 par wapas call karna batata hai ke wo victim ko chorna nahi chahta — aksar doosri call mein "abhi ye karo warna" ka pressure hota hai.
- **Earnings statement** jaisi file ka leak seedha financial fraud ki taraf jata hai: salary details se loan applications, tax fraud ya targeted phishing ban sakta hai.

## Lessons Learned

- "Koi link nahi, koi attachment nahi" ka matlab "koi khatra nahi" nahi hota — phone number bhi attack vector hai.
- Official number hamesha official source se verify karo — email mein diya gaya number kabhi bharosa-mand nahi hota.
- Vishing ke baad sirf password reset kaafi nahi — poocho ke call mein kya-kya bataya gaya aur kya file bheji gayi; data leak ka scope call ki lambai se andaza lagao.
- Ek victim mile to poori campaign check karo: 9 mailboxes ko wahi mail mili thi — baaki 8 ko bhi warn karo, sirf ek ko nahi.

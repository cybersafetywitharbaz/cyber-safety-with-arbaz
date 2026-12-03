# TryHackMe — Advent of Cyber 2026, Day 2: "Key Under the Mat" (Password Security)

- **Room:** https://tryhackme.com/room/passwordsecurity-aoc2026-vo0cxhha12
- **Status:** 100% complete, 8/8 questions correct — solved 3 Dec 2026
- **Difficulty:** Easy (Beginner, password security)
- **Points:** 56 + 1 Advent of Cyber Ticket (2 of 24 rooms completed)

## What the room taught

Password security fundamentals: **length beats complexity** — a long passphrase
of four random words is stronger than a short "complex" password. Weak passwords
fall to **credential stuffing** (reusing a leaked password across services),
**keyboard walk patterns** (qwerty, tyuiop), famous-password lists, word+year
patterns and common letter swaps (P@ssw0rd!). Personal details posted publicly
(pets, birth years, teams, hometowns) become guess lists. The fixes: unique
passwords per site, a **password manager** protected by one strong **master
password**, and **MFA** as a second lock.

## How it was solved

Task 2 — What Makes a Password Weak? The room's attack table names the
technique that reuses a leaked password across services as credential
stuffing, and the error behind passwords like qwerty/tyuiop as a keyboard
walk pattern (adjacent-key rows).

Task 3 — A Password Nobody Can Guess. The room states length is the single
most important thing in a password — length is what turns a password into a
passphrase, and four random words beat a short complex one.

Task 4 — Managing Your Passwords. A password manager's vault is unlocked by
one password you can't forget: the master password.

Task 5 — Save Wareville's Passwords (PassSec static site, three games):

**The Break-In** — Following the attacker's checklist (famous-password list,
word + year, common letter swaps): Sunset2019 falls to "a word + a year",
and P@ssw0rd! does not fool it because swaps are on the checklist too.
"river otter maple cloud" (four random words) is the fix. In the survival
test (20/20), the 10 survivors were long random strings
(jL8wQznFtkPa3xR, b3Kx9mQwZaFtrQp, 7yQ$mK2pLxRt9nZ, xhqzvupmertbn,
zprmvqxutbnhskcw) and four-word passphrases (acorn feather quartz willow,
gecko harbor lantern comet, otter maple river cloud, velvet cactus harbor
plum, quiet glacier violin nine). The 10 cracked were Adm1n2020, dolphin,
qwerty123, elephant, Tiger2024, Soccer2019, iloveyou, 123456, P@ssword and
the short random kX9!q.

**The Stalker's Notebook** — Elf Maya's public posts (dog Coco, turning 32,
Tigers, Bristol) build a guess list; her password was C0co1994 (Coco with
O→0 plus birth year 1994). Three more profiles derived by hand, 3/3:
Elf Jake — Bessie2015 (Mustang named Bessie + class of 2015); Elf Priya —
Milo2019 (cat Milo + married 2019); Elf Tom — Tom2011 (his own name +
state-championship year 2011). The safe replacement passphrase shown was
"kettle-harbor-violet-spoon".

**The Spare Key** — Elf Sam reused Sunshine2015 everywhere; the PizzaGo
breach leaked sam.rivera@example.com : Sunshine2015. Credential stuffing
with it broke into MailBox and Snapgram (2 of 4) but not NorthBank or
ShopMart (different passwords there). CloudDrive also reused it but was
saved by a second lock: a guessed 2FA code (123456) failed, and the real
code 482913 went to Elf Sam's own phone. The fix was a password manager
(vault master password set in the game as Crimson-Falcon-River-Stone-42)
with fresh unique passwords for MailBox, Snapgram and PizzaGo; re-running
the attack then broke into 0 of 4 sites.

## Answers

- Technique reusing a leaked password across services — **Credential Stuffing**
- Error behind passwords like qwerty, tyuiop — **keyboard walk pattern**
- Most important password best practice — **Length**
- The password you can't forget with a password manager — **master password**
- Flag (The Break-In) — **THM{Ch3ckl1st_B34ts_H4ck3rs}**
- Flag (The Stalker's Notebook) — **THM{Y0ur_P0st5_4r3_Clu35}**
- Flag (The Spare Key) — **THM{MFA_St0ps_Br34ch3s}**

## Lesson learned

Use long passphrases, never reuse a password, keep no personal details in
passwords, store unique passwords in a manager behind a strong master
password, and turn on MFA everywhere.

# TryHackMe Advent of Cyber 2026 - Day 14: The Pickpocket

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: The Pickpocket
- Room URL: https://tryhackme.com/room/malwareawareness-aoc2026-593d0b1e31
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-14 (Asia/Karachi)
- Topic: Malware Awareness (Easy, 30 min on the room header; Advent card showed 10 min) - "See how an info stealer lifts saved browser passwords, and learn the habits that stop it."
- Result: Room complete - 100%, 11/11 questions answered, 4/4 tasks completed, Streak: 13 days (highest 13), 14 of 24 rooms completed, Tickets: 14/44, Platinum League rank 12 with 168 league points, Capability Score Level 46, Top 8%. Points earned specifically for this room were not displayed on the room, Advent, dashboard, profile or notifications pages, so no figure is claimed here. Advent page verified after completion: Days 1-14 all Completed; Day 15 "Who Turned Out the Lights?" (Network Traffic Analysis) locked until Tue 15 Dec 2026 9:00 PM PKT (4pm GMT).
- Timing disclosure: when the Advent page was opened at about 9:07 PM PKT on 14 Dec 2026 for this scheduled run, Day 14 was already marked Completed and the room already showed 100% with every answer filled in and marked Correct (the dashboard feed showed the account had joined The Pickpocket about 11 minutes earlier). No answer submissions were made in this verification run, and any earlier wrong attempts are unknown. Every task and answer was verified on the room page, and the hands-on lab was re-run independently to obtain the flag live (below).
- Lab machines used (free): Free split-screen lab machine only - Ubuntu-VNC (MalwareAwareness)-YB, IP 10.49.142.200. Connection card: AttackBox Required No, Virtual Machine Required Yes, Split-Screen View Yes. The machine was started for the verification re-run, used, then terminated - the site confirmed "Your machine has been terminated successfully". No AttackBox allowance was used.
- Flag obtained live in the lab terminal during the verification re-run, matching the submitted answer exactly - no walkthrough was consulted.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction

Question 1: I'm ready to help McSkidy understand this malware!
Answer: No answer needed
Status: Correct Answer (verified in room)

### Task 2: What Is Malware?

Question 1: What two words is 'malware' short for?
Answer: Malicious Software
Status: Correct Answer (verified in room)

Question 2: Which type of malware pretends to be a useful or harmless program while hiding something harmful inside? (One word)
Answer: Trojan
Status: Correct Answer (verified in room)

Question 3: Which type of malware quietly watches what you do, such as the keys you type, without you knowing? (One word)
Answer: Spyware
Status: Correct Answer (verified in room)
Note: Types covered in the task: virus, worm, trojan, ransomware, spyware and info stealer.

### Task 3: There's No Such Thing as Free Software

Question 1: According to this task, what should you use instead of your browser to store your passwords? (Two words)
Answer: Password Manager
Status: Correct Answer (verified in room)

Question 2: What is the name of the security habit, often called 'two-step verification,' that requires a second thing besides your password to log in? (Two words, or its three-letter abbreviation)
Answer: Multi-Factor Authentication
Status: Correct Answer (verified in room)

Question 3: The info stealer can read your scrambled browser passwords because the key that unlocks them is kept on the same [ ? ] as the passwords. (One word)
Answer: Computer
Status: Correct Answer (verified in room)
Note: Browser-saved passwords are encrypted, but the decryption key sits on the same computer, so malware running as you can unscramble them.

Question 4: Is a cracked copy of expensive software a safe way to save money? (Yea/Nay)
Answer: Nay
Status: Correct Answer (verified in room)
Note: Info stealers commonly arrive via "free"/cracked software, fake downloads, malicious ads/search results, and email attachments/links.

### Task 4: Catch It in the Act

Question 1: What is the flag hidden among the stolen logins?
Answer: THM{y0ur_br0ws3r_sp1lls_secr3ts}
Status: Correct Answer (verified in room, and re-obtained live in the lab - see Walkthrough)

Question 2: When you pointed the tool at the password manager vault, what did it manage to steal? (One word)
Answer: Nothing
Status: Correct Answer (verified in room, and confirmed live in the lab)

Question 3: I understand what an info stealer is, and I know the habits that stop it!
Answer: No answer needed
Status: Correct Answer (verified in room)

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 while signed in as arbazchuahan at about 9:07 PM PKT on 14 Dec 2026 - the calendar already showed Days 1-14 Completed, with Day 14 "The Pickpocket" (Malware Awareness) done and Day 15 still locked. Opening the Day 14 room showed 100% with "Share your achievement", and all four tasks expanded to answers already marked Correct Answer (listed above). The signed-in account was verified as arbazchuahan via the profile page.

To verify the hands-on part independently rather than trusting the filled-in answers, the free split-screen lab machine was started from Task 1's connection card. Once the Ubuntu desktop booted (IP 10.49.142.200), the Terminal was opened and the Task 4 commands were run exactly as the room describes:

```bash
cd ~/recovered-tool
ls
# peek-passwords.py  peek-passwords.sh

./peek-passwords.sh
# [*] Reading saved logins from the practice browser profile...
# Stolen logins (4): fictional Wareville entries in plain text -
# mail.wareville.thm (holly.evergreen), bank.wareville.thm (e.scrooge),
# forum.wareville.thm (echo), and shop.wareville.thm (b.baubles),
# whose password field contained the flag.
# [+] Done. 4 login(s) stolen in 1.9 seconds.

./peek-passwords.sh --target vault
# [*] Trying to steal from password-manager vault: /home/ubuntu/vault/vanfreezy.kdbx
# [!] The vault is LOCKED.
# [!] It needs a master password that is NOT stored on this machine.
# [!] Nothing was stolen.
```

The first run is the live flag evidence: the recovered info-stealer tool read the practice browser profile and printed four saved logins in plain text in 1.9 seconds, with THM{y0ur_br0ws3r_sp1lls_secr3ts} sitting in one password field. The second run pointed the same tool at the password-manager vault and got nothing, because the vault was locked and its master password is not stored on the machine. That contrast is the whole lesson of the room.

The lab machine was then terminated (site confirmed success), and the Advent page, dashboard and profile were re-checked: Days 1-14 Completed, 14/44 tickets, Platinum League rank 12 with 168 league points, 13-day streak, Capability Score Level 46, Top 8%. Day 15 "Who Turned Out the Lights?" (Network Traffic Analysis) unlocks Tue 15 Dec 2026 9:00 PM PKT.

## Flags / answers
- Task 1 Q1: No answer needed
- Task 2 Q1: Malicious Software
- Task 2 Q2: Trojan
- Task 2 Q3: Spyware
- Task 3 Q1: Password Manager
- Task 3 Q2: Multi-Factor Authentication
- Task 3 Q3: Computer
- Task 3 Q4: Nay
- Task 4 Q1: THM{y0ur_br0ws3r_sp1lls_secr3ts}
- Task 4 Q2: Nothing
- Task 4 Q3: No answer needed

## Lessons learned
- Malware is malicious software - software built to work against you - and the sneakiest kind is the sort you never notice: a trojan pretends to be useful, spyware quietly watches (including keystrokes), and an info stealer quietly lifts data.
- Browser-saved passwords are encrypted, but the key that unscrambles them is kept on the same computer. Malware running as you can therefore read them in plain text in seconds, as the lab tool showed (4 logins in 1.9 seconds).
- Info stealers usually arrive disguised as something you wanted - "free" or cracked software, fake downloads, malicious ads/search results, email attachments. If something valuable is free, ask why; you and your data may be the payment. A cracked copy of expensive software is not a safe way to save money.
- Use a password manager instead of the browser: a locked vault needs a master password that is not stored on the machine, so the same tool stole Nothing from it.
- Switch on multi-factor authentication (two-step verification) so a stolen password alone is not enough to log in, and download only from the maker's site or official app stores.
- Honest caveats from the room: malware can sometimes capture an unlocked vault or master password, or steal logged-in session cookies. These habits reduce risk a lot; they do not make you invincible.

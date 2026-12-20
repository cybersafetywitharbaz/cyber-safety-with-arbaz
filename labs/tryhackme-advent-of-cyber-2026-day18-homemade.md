# TryHackMe Advent of Cyber 2026 - Day 18: Homemade

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Homemade
- Room URL: https://tryhackme.com/room/livingofftheland-aoc2026-c6bd7rx4o6
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-18 (Asia/Karachi)
- Topic: Living Off the Land (Medium, 40 min)
- Result: Room complete - 8/8 graded questions answered, 100%, 18 of 24 Advent rooms completed, 17-day streak and Capability Score Level 53 shown on the Advent calendar. The room banner read "Room completed: 100%" and every answer showed "Correct Answer" when verified in the room on the night of 18 Dec. The room header displayed 508; no separate points-earned or ticket message was visible on that verification visit.
- Lab machines used (free): The room's own free split-screen Windows VM (aoc-day-18-living-off-the-land-v1), with task3-logs, task4-logs and task5-logs evidence files on the desktop. No AttackBox was needed and no credentials were used. The machine was terminated after verification ("Machine terminated successfully") and the room still showed 100% afterwards.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction
- Answer: No answer needed
- Status: Complete (verified in room)

### Task 2: Living Off the Land

Question 1: What is the name of the project that catalogs known Windows LOLBins and their documented abuse techniques?
Answer: LOLBAS
Status: Correct Answer (verified in room)
Note: LOLBAS (Living Off the Land Binaries and Scripts) catalogs signed, trusted Windows binaries and scripts that attackers abuse, along with their documented abuse techniques.

### Task 3: From Phishing to LOTL Execution

Evidence: task3-logs.evtx - Sysmon Event ID 1 (Process Creation) and Event ID 3 (Network Connection). The chain starts with mshta.exe launched after the phishing lure, spawning PowerShell with `-nop -w hidden -enc <Base64>`.

Question 1: What process is the parent of mshta.exe in this attack?
Answer: explorer.exe
Status: Correct Answer (verified in room)
Note: The Sysmon Event 1 record for mshta.exe shows ParentImage explorer.exe - the user launched it from the Windows shell, consistent with opening the phishing lure.

Question 2: What URL does the decoded PowerShell command download from?
Answer: http://179.197.236.7/update.ps1
Status: Correct Answer (verified in room)
Note: Decoding the Base64 blob after `-enc` (Base64, then UTF-16LE text - PowerShell's encoding) gives a command that downloads update.ps1 from the attacker IP 179.197.236.7. The room defangs the address as hxxp://179[.]197[.]236[.]7/update.ps1.

Question 3: What PowerShell alias is used to execute the downloaded code directly in memory?
Answer: IEX
Status: Correct Answer (verified in room)
Note: IEX is the alias for Invoke-Expression. The decoded command runs the downloaded update.ps1 directly in memory instead of saving it to disk first.

### Task 4: Downloading the Malicious Executable

Evidence: task4-logs.evtx - Sysmon Event ID 1 (Process Creation), Event ID 3 (Network Connection) and Event ID 11 (File Creation). The update.ps1 script abuses certutil.exe, a certificate tool, to fetch the second stage. The room also lists bitsadmin.exe, curl.exe and mshta.exe as other download LOLBins.

Question 1: What certutil flag combination is being abused here to download a file instead of caching a certificate?
Answer: -urlcache -split -f
Status: Correct Answer (verified in room)
Note: Read directly from the certutil.exe CommandLine in the Sysmon Event 1 record.

Question 2: Where is the file written to disk as a result of the command?
Answer: C:\Windows\stage2.exe
Status: Correct Answer (verified in room)
Note: The final argument of the certutil command line, confirmed by the Sysmon Event 11 FileCreate for C:\Windows\stage2.exe seconds after the network connection to the attacker IP.

### Task 5: Keeping Access

Evidence: task5-logs.evtx - Sysmon Event ID 1 (Process Creation) on computer WAREVILLE-DSKTP-00, parent process PowerShell running hidden with an encoded command.

Question 1: What native Windows utility is used to establish persistence in this stage?
Answer: schtasks.exe
Status: Correct Answer (verified in room)
Note: The command line creates a scheduled task named "WindowsUpdateCheck" - masquerading as a legitimate Windows Update task - that runs C:\Windows\stage2.exe at every logon (`/sc onlogon`), forced with `/f`.

Question 2: What user context does the scheduled task run as?
Answer: SYSTEM
Status: Correct Answer (verified in room)
Note: The `/ru SYSTEM` switch in the same command line - the most powerful local account on Windows.

The final box in Task 5 was informational (links to further Living Off the Land rooms) and needed no answer.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan - Days 1-18 showed "Completed" (18 of 24), with a 17-day streak and Capability Score Level 53. Day 19 "Battle Plan" was still locked, unlocking Sat 19 Dec at 4pm GMT (9:00 PM PKT).

The room "Homemade" teaches Living Off the Land (LOTL): instead of bringing their own malware tools, attackers abuse signed, trusted Windows binaries - LOLBins, catalogued by the LOLBAS project - so their activity blends in with legitimate system activity.

The three evidence files reconstruct one attack chain from Sysmon logs:

1. Phishing to execution (task3-logs.evtx): mshta.exe runs with explorer.exe as its parent, meaning the user launched it from the shell after the phishing lure. It spawns hidden PowerShell (`-nop -w hidden -enc <Base64>`). Decoding the Base64 (UTF-16LE) reveals IEX (Invoke-Expression) downloading and executing http://179.197.236.7/update.ps1 directly in memory.
2. Downloading stage 2 (task4-logs.evtx): update.ps1 abuses certutil.exe with `-urlcache -split -f` to download the next stage instead of caching a certificate, writing it to C:\Windows\stage2.exe - confirmed by the Sysmon FileCreate event right after the outbound connection.
3. Persistence (task5-logs.evtx): schtasks.exe creates an on-logon scheduled task named "WindowsUpdateCheck" that runs C:\Windows\stage2.exe as SYSTEM, so the attacker keeps access across reboots and logons, under a name that looks like routine Windows maintenance.

After verifying all answers showed "Correct Answer" and the room banner read "Room completed: 100%", the free lab machine was terminated and the room still showed 100%.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: LOLBAS
- Task 3 Q1: explorer.exe
- Task 3 Q2: http://179.197.236.7/update.ps1
- Task 3 Q3: IEX
- Task 4 Q1: -urlcache -split -f
- Task 4 Q2: C:\Windows\stage2.exe
- Task 5 Q1: schtasks.exe
- Task 5 Q2: SYSTEM

## Lessons learned
- Living Off the Land means the attacker's tools are already on the machine: mshta.exe, PowerShell, certutil.exe and schtasks.exe are all legitimate, signed Windows utilities, so defenders cannot rely on tool names or file hashes alone.
- The LOLBAS project is the reference catalog for known LOLBins and their documented abuse techniques - a practical checklist for detection engineering and hunting.
- Parent/child process relationships expose the story: explorer.exe spawning mshta.exe, then hidden encoded PowerShell, is behaviour no normal user workflow produces. Sysmon Event 1 (process creation, with parent and command line) is what makes this visible.
- Encoded PowerShell (`-enc`) is a classic obfuscation step; decoding the Base64 as UTF-16LE reveals the real command, here an in-memory IEX download from an attacker IP.
- certutil.exe downloading an executable with `-urlcache -split -f` is a high-signal detection: a certificate tool has no business fetching .exe files into C:\Windows.
- Persistence hides in plain sight: a scheduled task named "WindowsUpdateCheck" running as SYSTEM at every logon looks like maintenance until you read what it actually executes.
- Detection lesson: flag the behaviour chain - anomalous parents, encoded/hidden PowerShell, LOLBin downloads, suspicious scheduled tasks - not just individual tool names.

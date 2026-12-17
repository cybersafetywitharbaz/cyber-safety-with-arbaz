# TryHackMe Advent of Cyber 2026 - Day 17: Unwrap the Evidence

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Unwrap the Evidence
- Room URL: https://tryhackme.com/room/digitalforensics-aoc2026-0hl4xr6ed8
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-17 (Asia/Karachi)
- Topic: Digital Forensics (Medium, 60 min)
- Result: Room complete - 11/11 questions answered, 100%, 80 points, a ticket earned, 17 of 24 Advent rooms completed, 16-day streak shown on the congratulations page. All answers verified Correct in the room and independently re-derived in a fresh free lab session the same night.
- Lab machines used (free): The room's own free split-screen Ubuntu lab machine (AocDigitalForensics2026v0.1, desktop user ubuntu@tryhackme, evidence file `grid_dump` on the Desktop). No AttackBox was needed, no SSH/direct link, no credentials. Machine terminated after verification.
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Introduction
- Answer: No answer needed (deployment confirmation)
- Status: Correct Answer (verified in room)

### Task 2: Bringing the Evidence Back to Life

Question 1: What does the `file` command report for `grid_dump`?
Answer: data
Status: Correct Answer (verified in room)
Note: `file grid_dump` returned `grid_dump: data` (600,898 bytes) because the header was corrupted.

Question 2: What is the real file type shown by the hex dump?
Answer: JPEG
Status: Correct Answer (verified in room)
Note: `xxd grid_dump | head` showed the first three bytes zeroed, then `e0 00 10 4a 46 49 46 00` ("....JFIF.") and an Exif segment - a JPEG/JFIF with damaged magic bytes.

Question 3: What are the three starting bytes of a JPEG?
Answer: FF D8 FF
Status: Correct Answer (verified in room)
Note: Restoring those bytes made `file` recognise it as JPEG image data, JFIF standard 1.01, 1200x924.

Question 4: What codename is written in the repaired image?
Answer: OPERATION-BLACKOUT
Status: Correct Answer (verified in room)
Note: Red text in the opened photo of a power station, and also the EXIF ImageDescription.

### Task 3: What the File Remembers

Question 1: What capture date/time does the EXIF metadata show?
Answer: 2026:12:15 03:47:22
Status: Correct Answer (verified in room)
Note: `exiftool` Date/Time Original (Create/Modify Date the same). Make: TryHackMe, Model: THM-CAM-2026, Software: GIMP 3.0.4.

Question 2: Which city do the GPS coordinates point to?
Answer: London
Status: Correct Answer (verified in room)
Note: GPS Position 51 deg 30' 26.64" N, 0 deg 7' 40.08" W (51.5074, -0.1278), altitude 15 m.

### Task 4: The Bandits' Hidden Stash

Question 1: What password is hidden inside the file?
Answer: bl4ck0ut
Status: Correct Answer (verified in room)
Note: `strings evidence.jpg` revealed a note saying the vault key is bl4ck0ut.

Question 2: What hidden file type does binwalk find?
Answer: ZIP
Status: Correct Answer (verified in room)
Note: `binwalk evidence.jpg` found a Zip archive at offset 600587 (0x92A0B), encrypted, containing orders.txt.

Question 3: What is the GET Bandits control-server IP in the recovered note?
Answer: 10.10.13.37
Status: Correct Answer (verified in room)

Question 4: What must be disabled to restore power?
Answer: grid lockout
Status: Correct Answer (verified in room)
Note: orders.txt read: "GET Bandits C2 server: 10.10.13.37 | disable grid lockout to restore power"

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan after the Day 17 unlock (9:00 PM PKT). Day 17, "Unwrap the Evidence" (Digital Forensics), was available; joined the room and started its free split-screen lab machine. The evidence file `grid_dump` sat on the Desktop.

```bash
cd ~/Desktop && ls -l && file grid_dump && xxd grid_dump | head
# grid_dump: data  (600898 bytes; first three bytes zeroed, then JFIF/Exif signatures)
```

Repaired the JPEG magic bytes on a copy:

```bash
cp grid_dump evidence.jpg
printf '\xff\xd8\xff' | dd of=evidence.jpg bs=1 seek=0 count=3 conv=notrunc status=none
file evidence.jpg
# JPEG image data, JFIF standard 1.01, Exif Standard, description=OPERATION-BLACKOUT, 1200x924
xdg-open evidence.jpg &
# photo of a power station, red text: OPERATION-BLACKOUT
```

Read the metadata the file remembers:

```bash
exiftool evidence.jpg | grep -Ei 'date|gps|comment|description|software|make|model'
# Date/Time Original: 2026:12:15 03:47:22
# GPS Position: 51 deg 30' 26.64" N, 0 deg 7' 40.08" W  -> London
# Image Description: OPERATION-BLACKOUT
```

Found and opened the hidden stash:

```bash
strings evidence.jpg | grep -Ei 'operation|blackout|bandit'
# GETBandits note: vault key is bl4ck0ut
binwalk evidence.jpg
# 600587  0x92A0B  Zip archive data, encrypted, name: orders.txt
unzip -o -P bl4ck0ut evidence.jpg
cat orders.txt
# GET Bandits C2 server: 10.10.13.37 | disable grid lockout to restore power
```

All 11 answers submitted and marked Correct; room completed at 100%.

## Flags / answers
- Task 1: No answer needed
- Task 2 Q1: data
- Task 2 Q2: JPEG
- Task 2 Q3: FF D8 FF
- Task 2 Q4: OPERATION-BLACKOUT
- Task 3 Q1: 2026:12:15 03:47:22
- Task 3 Q2: London
- Task 4 Q1: bl4ck0ut
- Task 4 Q2: ZIP
- Task 4 Q3: 10.10.13.37
- Task 4 Q4: grid lockout

## Lessons learned
- File signatures (magic bytes) decide how a file is recognised, not its name: a JPEG must start with `FF D8 FF`, and repairing a corrupted header can recover the whole image.
- `file` saying only "data" is a clue, not a dead end - a hex dump (`xxd`) can reveal JFIF/Exif signatures hiding behind damaged bytes.
- EXIF metadata is evidence: timestamps, GPS coordinates and description fields in a photo can place it in time and location, and leak operational details.
- `strings` and `binwalk` are first-line forensics tools for finding hidden text and embedded/appended archives inside a file.
- Steganography-style hiding (a password-protected Zip appended to an image, password hidden as a readable string in the carrier) is a common way attackers and CTFs conceal orders and C2 details.
- Chain small clues in order: header -> image -> metadata -> strings -> binwalk -> archive -> note builds the full evidence trail.

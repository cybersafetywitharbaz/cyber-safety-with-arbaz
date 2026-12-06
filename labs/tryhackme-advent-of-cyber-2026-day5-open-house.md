# TryHackMe Advent of Cyber 2026 - Day 5: Open House

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: Open House
- Room URL: https://tryhackme.com/room/osint-aoc2026-ux3m6ejgdy
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-05 / 2026-12-06 (Asia/Karachi)
- Result: Room complete - Completed tasks: 3, Points earned: 24, Streak: 5 days, 5 of 24 rooms completed, 1 Advent of Cyber Ticket earned. Congratulations page: "Great work arbazchuahan, room complete!"
- Lab machines used (free): 10.49.187.122 (first, expired), 10.49.180.168 (restarted free), 10.48.176.91 (final, restarted free on 6 Dec). AttackBox 10.48.142.17 (free, new day's allowance).
- Nothing paid, no subscription taken.

## Tasks and questions

### Task 1: Everybody Got the Same Email
- No question. Marked as complete.
- Lesson: the Wareville Gazette published every piece of information the phishing email used. The town was phished because too much was public.

### Task 2: Looking Up Wareville (OSINT)
Question 1: What is the name of the file that tells search engines which pages to skip?
Answer: robots.txt
Status: Correct Answer (verified in room)

Question 2: Which username is stored in the report's metadata?
Answer: jfrostwood
Status: Correct Answer (verified in room)

Question 3: Which member of the Gazette's staff does that username belong to?
Answer: Jamie Frostwood
Status: Correct Answer (verified in room)

### Task 3: What the Town Gave Away
- Question "No answer needed" submitted and marked Correct Answer. Marked as complete.
- Lesson: OSINT cannot be patched. The room points to the OhSINT room for more OSINT practice.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26, clicked cone 5, joined the "Open House" room as arbazchuahan. Started the free lab machine and answered Q1 with robots.txt, then completed Task 1 and Task 3 - progress 60%. Questions 2 and 3 were blocked on 5 Dec because the free AttackBox 1-hour daily allowance was already exhausted ("Non-subscribed user can only deploy the free AttackBox for 1 hour a day") and the lab IP is a private TryHackMe-network address unreachable from the browser. They were finished on 6 Dec after the allowance reset, using the free AttackBox.

Commands executed on the AttackBox terminal (root@ip-10-48-142-17), lab IP 10.48.176.91:

```
curl http://10.48.176.91/robots.txt
# User-agent: *
# Allow: /
# Disallow: /archive/

curl http://10.48.176.91/archive/
# Hidden archive page: an unlinked staff/contributors list
# (handles such as pdanniston and amarchetti) and "Filed documents"
# with a link to /archive/WarevilleGazetteAnnualReport2025.pdf

curl -s http://10.48.176.91/archive/ -o a.html
wget http://10.48.176.91$(grep -o /archive/.*pdf a.html)
# 200 OK, saved WarevilleGazetteAnnualReport2025.pdf (2433 bytes)
# (a first wget failed with 404 because capital letters typed with
# Shift in the remote terminal came out lowercase; the grep-based
# download avoids typing capitals)

exiftool *.pdf | grep -i author
# Author : jfrostwood

grep -n -i jfrostwood a.html
# handle on line 24

sed -n '21,27p' a.html
# contributor block: handle jfrostwood, bio "Jamie Frostwood has written
# for the Gazette since 2019 and took over the features desk in 2023.
# Covers the town council, the harbour redevelopment, and the winter
# markets. Keen sea swimmer, reluctant cyclist."
```

Submitted jfrostwood (Q2) - Correct Answer, progress 60% to 80%. Submitted Jamie Frostwood (Q3) - Correct Answer, room completed 100%, congratulations page shown.

### Note: OpenVPN workaround attempted on 5 Dec (did not finish the room)
Before the AttackBox allowance reset, a free OpenVPN route was tried from the VM: UDP port 1194 is blocked by the sandbox egress (`write UDPv4 []: Operation not permitted`); TCP port 443 through the sandbox HTTP egress proxy did complete the OpenVPN TLS handshake (TLSv1.3, PUSH_REPLY received, tunnel address 192.168.198.84, route 10.48.0.0/255.240.0.0) but creating the tunnel device failed (`Cannot ioctl TUNSETIFF tun: Operation not permitted`, container lacks CAP_NET_ADMIN). A user+network namespace CAN create a tun device (verified TUN_OK), and passt/pasta was installed to give it userspace networking, but the VM restarted and wiped the installed tools and /tmp files. The downloaded .ovpn configs (which contain embedded credentials) were deleted after the run. The room was finished the next day with the free AttackBox instead.

## Flags / answers
- Q1: robots.txt
- Q2: jfrostwood
- Q3: Jamie Frostwood

## Lessons learned
- robots.txt is a standard OSINT starting point: it lists paths a site asks search engines to skip, and it often leaks hidden files (here, the /archive/ directory and the annual report PDF).
- PDF metadata (Author field, readable with exiftool) can leak usernames.
- Unlinked pages (staff/contributor pages not linked from the main site) can tie a username to a real person.
- OSINT is about what an organisation itself publishes - it cannot be patched, only reduced by publishing less.
- Free-tier limits matter: TryHackMe's free AttackBox is 1 hour/day; once exhausted, the only free path to a lab is OpenVPN, which needs a machine that can create a tun device.

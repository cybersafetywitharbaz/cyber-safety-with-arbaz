# TryHackMe - Threat Hunting: Foothold

Date: 23 Dec 2026
Result: Room completed (8 tasks, 112 points). Progress went from 11% to 100%.

## What I did
- Continued the room from Task 3 in the Elastic/Kibana lab.
- Used filebeat logs to find the successful SSH authentication on the jumphost.
- Used packetbeat logs to trace the web RCE activity.
- Used winlogbeat/Sysmon events to follow process creation, execution, defence evasion, persistence and C2 activity across WKSTN-1 and WKSTN-2.
- Correlated parent/child process IDs and command lines to build the attack timeline.

## Key lesson
Threat hunting works best by pivoting between log sources: authentication logs show the foothold, network logs show the exploit path, and Sysmon process/registry/network events show what happened next on the endpoint.

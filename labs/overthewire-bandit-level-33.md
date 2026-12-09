# OverTheWire Bandit — Level 33

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / final level
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit33@bandit.labs.overthewire.org -p 2220` (password from Level 32)

## Objective

Log in as `bandit33` — the final level of the Bandit wargame.

## Solution

1. Log in as `bandit33` (password from Level 32) and verify the identity:
   ```
   whoami
   ```
   Output: `bandit33`.
2. List the home directory. It contains the usual dotfiles and a single `README.txt` (430 bytes).
3. Read it:
   ```
   cat README.txt
   ```
   It says: "Congratulations on solving the last level of this game! At this moment, there are no more levels to play in this game."

## Result

Bandit complete — **34/34 levels solved** (Levels 0–33). Login as `bandit33` verified (`whoami` → `bandit33`).

## Practical Explanation

- **The final level is just a login:** after 33 levels of Linux, git, networking and shell escapes, Level 33 has no puzzle of its own — it exists to confirm the previous level's password works and to close the game.
- **Always read the README:** even on a "done" level, the home directory's README is the game's own confirmation that there is nothing further to do.

## Lessons Learned

- Bandit as a whole teaches the Linux fundamentals that every later wargame and real assessment builds on: file permissions, find/grep, pipes, SSH keys, git, and shell behaviour.
- The last stretch (Levels 28–33) was entirely git plus one shell escape — the same skills (branches, tags, history, hooks, force-add, setuid) that show up in real repository audits.
- Intermittent SSH is normal on this game — retry, and refresh the proxy token before each attempt.

## Mitigation

- The skills from this game apply directly to real systems: audit git history, branches and tags for leaked secrets; never rely on `.gitignore` alone; watch setuid binaries; and treat input filters as bypassable.
- Keep practising on the next wargames (Natas for web, Leviathan, Krypton) — Bandit is the foundation, not the finish line.

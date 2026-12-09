# OverTheWire Bandit — Level 32

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / shell escape (uppercase shell)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit32@bandit.labs.overthewire.org -p 2220` (password from Level 31)

## Objective

Log in as `bandit32` and escape the uppercase shell to read the password for `bandit33` from `/etc/bandit_pass/bandit33`.

## Solution

1. Log in as `bandit32` (password from Level 31). Instead of a normal shell, the login lands in the "WELCOME TO THE UPPERCASE SHELL" prompt (`>> `). Every command typed is converted to uppercase before it runs, so `whoami` becomes `WHOAMI` and fails.
2. The shell binary itself (`~/uppershell`) is setuid `bandit33` — it runs with the next level's privileges. Anything it spawns inherits that.
3. Escape with `$0`, which contains no letters, so the uppercase filter leaves it untouched. `$0` expands to the shell's own name and executes it, dropping into a normal shell:
   ```
   >> $0
   $
   ```
4. In the new shell, run the commands normally:
   ```
   whoami
   cat /etc/bandit_pass/bandit33
   ```
   `whoami` returns `bandit33` (the setuid privileges carried over), and the file contains the password for the next level.
5. Log in as `bandit33` to verify (`whoami` → `bandit33`).

## Result

Password for bandit33 verified by logging in as bandit33 (`whoami` → `bandit33`).

## Practical Explanation

- **Input filters that only change case are trivially bypassed:** the filter uppercases letters, but `$0` has no letters at all. Any transformation that leaves some characters untouched leaves an escape route — here, shell metacharacters and variable expansions.
- **Setuid binaries are a privilege boundary:** `uppershell` runs as `bandit33`, so anything it spawns (including the `$0` shell) inherits those privileges. A setuid program that lets the user run arbitrary commands hands over its privileges entirely.
- **Check the binary's ownership and permissions first:** `ls -la` showed `uppershell` as `-rwsr-x--- bandit33 bandit32` — the `s` in the owner-execute position is the giveaway that it runs as its owner.

## Lessons Learned

- When a shell mangles your input, look for characters the filter does not touch — `$0`, `$*`, backticks and other expansions often survive.
- `ls -la` in the home directory is always worth doing first: the setuid binary was sitting there in plain sight.
- The escape does not need to be clever — the simplest shell expansion that the filter cannot alter is enough.

## Mitigation

- Never give a setuid binary the ability to execute user-controlled input; if a helper must run privileged, keep it minimal and never spawn a shell from it.
- Prefer sudo with tightly scoped commands over setuid binaries, and audit setuid files regularly (`find / -perm -4000`).
- Input filtering is not a security boundary — validate and escape at the point of use, and assume any filter can be bypassed.

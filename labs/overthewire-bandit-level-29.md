# OverTheWire Bandit — Level 29

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / git (branches)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit29@bandit.labs.overthewire.org -p 2220` (password from Level 28)

## Objective

Clone the git repository at `ssh://bandit29-git@localhost:2220/home/bandit29-git/repo` from the local machine (not the game server) and find the password for the next level. The password for user `bandit29-git` is the same as for `bandit29`.

## Solution

1. Log in as `bandit29` (password from Level 28). The home directory is empty — the repository is the whole level.
2. Clone from the local machine (the VM) through the egress-proxy tunnel, using the same wrapper approach as Level 28 (`GIT_SSH_COMMAND=/tmp/gitssh.sh` with an `expect` driver for the password prompt):
   ```
   GIT_SSH_COMMAND=/tmp/gitssh.sh git clone ssh://bandit29-git@bandit.labs.overthewire.org:2220/home/bandit29-git/repo /tmp/b29repo
   ```
   (SSH is intermittent right now — "Connection timed out during banner exchange" roughly 2 in 3 attempts. Refresh `/tmp/proxy_auth.txt` from the `https_proxy` variable immediately before each attempt and retry until the clone succeeds.)
3. The `master` branch README says `<no passwords in production!>`. The real password is on another branch, so list the branches and read the file at each remote branch (read-only blob display — never `git log -p`):
   ```
   git branch -a
   git show origin/dev:README.md
   ```
   Branches: `master`, `origin/dev`, `origin/sploits-dev`. The `dev` branch README contains the real password; `sploits-dev` also says `<no passwords in production!>`.
4. Read the password from the `dev` branch README and log in as `bandit30` to verify (`whoami` → `bandit30`).

## Result

Password for bandit30: `jq9Dfg2rXsfYsWMgFuKlXhphjdH7USgX` — verified by logging in as bandit30 (`whoami` → `bandit30`).

## Practical Explanation

- **Secrets hide in branches, not just history:** the `master` branch was clean, but the `dev` branch still carried the password. Checking only the default branch misses secrets committed to feature or development branches.
- **"No passwords in production" is a branch claim, not a repo fact:** the same README on different branches said different things. Always enumerate all branches (`git branch -a`) and inspect each one.
- **Read-only inspection:** `git branch` and `git show <branch>:<file>` only list names and display stored blobs. They do not check anything out and do not run hooks — but the cloned content was still flagged by an execution-risk check, so Arbaz's explicit plain-words approval ("Haan, git branch aur git show kar lo", 9 Dec 2026 15:29 PKT) was obtained before running them on this repo.

## Lessons Learned

- When the default branch is clean, check every branch: `git branch -a` first, then `git show` on each remote branch.
- Clone first, look at the files: the answer is in the repository, not on the game server (the server even blocks cloning from localhost to conserve resources).
- Intermittent SSH is normal here — retry, and refresh the proxy token before each attempt.

## Mitigation

- Never commit passwords, keys or tokens to git — use environment variables or a secrets manager, and rotate anything that was ever committed.
- Audit every branch, not just `master`/`main`: stale development branches are a common place for leaked secrets to survive.
- Delete merged or abandoned branches, and scan repositories for secrets across all branches and history.

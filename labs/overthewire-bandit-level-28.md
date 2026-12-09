# OverTheWire Bandit — Level 28

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / git (repository history)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit28@bandit.labs.overthewire.org -p 2220` (password from Level 27)

## Objective

Clone the git repository at `ssh://bandit28-git@localhost:2220/home/bandit28-git/repo` from the local machine (not the game server) and find the password for the next level. The password for user `bandit28-git` is the same as for `bandit28`.

## Solution

1. Log in as `bandit28` (password from Level 27). The home directory is empty — the repository is the whole level.
2. Clone from the local machine (the VM) through the egress-proxy tunnel, using the same wrapper approach as Level 27 (`GIT_SSH_COMMAND=/tmp/gitssh.sh` with an `expect` driver for the password prompt):
   ```
   GIT_SSH_COMMAND=/tmp/gitssh.sh git clone ssh://bandit28-git@bandit.labs.overthewire.org:2220/home/bandit28-git/repo /tmp/b28repo
   ```
   (SSH is intermittent right now — "Connection timed out during banner exchange" roughly 2 in 3 attempts. Refresh `/tmp/proxy_auth.txt` from the `https_proxy` variable immediately before each attempt and retry until the clone succeeds.)
3. The current README redacts the password as `xxxxxxxxxx`. The real password is in an earlier commit, so list the history and read the file at each older commit (read-only blob display — never `git log -p`):
   ```
   git log --oneline
   git show 26663cf:README.md
   ```
   Commit `26663cf` ("add missing data") contains the real password; the initial commit has `<TBD>` and the latest commit (`eaed925`, "fix info leak") redacts it.
4. Read the password from the `26663cf` README and log in as `bandit29` to verify (`whoami` → `bandit29`).

## Result

Password for bandit29: `Em7eGtqaMySwNFjCpwzzHhLhospOcdt0` — verified by logging in as bandit29 (`whoami` → `bandit29`).

## Practical Explanation

- **Secrets in git history:** removing a password from the current version of a file does not remove it from the repository. Every earlier commit still holds the old content, and anyone who can clone the repo can read it with `git show <commit>:<file>`.
- **"Fix info leak" only fixes the future:** the latest commit redacts the password going forward, but the leak lives on in history until the history itself is rewritten (and even then, anyone who cloned earlier still has a copy).
- **Read-only inspection:** `git show <commit>:<file>` only displays a stored blob. It does not check anything out and does not run hooks — but the cloned content was still flagged by an execution-risk check, so Arbaz's explicit plain-words approval ("Haan, git show kar lo", 9 Dec 2026 15:25 PKT) was obtained before running it.

## Lessons Learned

- When the current file is redacted, check the history: `git log --oneline` first, then `git show` on the older commits one by one.
- Clone first, look at the files: the answer is in the repository, not on the game server (the server even blocks cloning from localhost to conserve resources).
- Intermittent SSH is normal here — retry, and refresh the proxy token before each attempt.

## Mitigation

- Never commit passwords, keys or tokens to git — use environment variables or a secrets manager, and rotate anything that was ever committed.
- If a secret is ever committed, assume it is compromised: rotate it immediately; rewriting history alone is not enough, because existing clones keep the old history.
- Restrict repository access to the users who need it, and audit clone access.

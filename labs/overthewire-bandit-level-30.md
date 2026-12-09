# OverTheWire Bandit — Level 30

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / git (tags)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit30@bandit.labs.overthewire.org -p 2220` (password from Level 29)

## Objective

Clone the git repository at `ssh://bandit30-git@localhost:2220/home/bandit30-git/repo` from the local machine (not the game server) and find the password for the next level. The password for user `bandit30-git` is the same as for `bandit30`.

## Solution

1. Log in as `bandit30` (password from Level 29). The home directory is empty — the repository is the whole level.
2. Clone from the local machine (the VM) through the egress-proxy tunnel, using the same wrapper approach as Levels 28–29 (`GIT_SSH_COMMAND=/tmp/gitssh.sh` with an `expect` driver for the password prompt):
   ```
   GIT_SSH_COMMAND=/tmp/gitssh.sh git clone ssh://bandit30-git@bandit.labs.overthewire.org:2220/home/bandit30-git/repo /tmp/b30repo
   ```
   (SSH is intermittent right now — "Connection timed out during banner exchange" roughly 2 in 3 attempts. Refresh `/tmp/proxy_auth.txt` from the `https_proxy` variable immediately before each attempt and retry until the clone succeeds.)
3. The `master` branch README says `<no passwords in production!>`. The real password is attached to a git tag, so list the tags and read the tagged content (read-only blob display — never `git log -p`):
   ```
   git tag
   git show secret
   ```
   Tag: `secret`. The tag content is the real password for the next level.
4. Read the password from the tag and log in as `bandit31` to verify (`whoami` → `bandit31`).

## Result

Password for bandit31 verified by logging in as bandit31 (`whoami` → `bandit31`).

## Practical Explanation

- **Secrets hide in tags, not just branches and history:** the default branch was clean, but a tag still carried the password. Always enumerate tags (`git tag`) as well as branches when auditing a repository.
- **Tags are easy to overlook:** `git tag` lists release markers that may point at commits — or, as here, directly contain a secret. A repo that looks clean on `master` can still leak through a tag.
- **Read-only inspection:** `git tag` and `git show <tag>` only list names and display stored blobs. They do not check anything out and do not run hooks — but the cloned content was still flagged by an execution-risk check, so Arbaz's explicit plain-words approval ("Haan, git tag aur git show kar lo", 9 Dec 2026 15:31 PKT) was obtained before running them on this repo.

## Lessons Learned

- When the default branch is clean, check every branch, every tag, and the history: `git branch -a`, `git tag`, then `git show` on each.
- Clone first, look at the files: the answer is in the repository, not on the game server (the server even blocks cloning from localhost to conserve resources).
- Intermittent SSH is normal here — retry, and refresh the proxy token before each attempt.

## Mitigation

- Never commit passwords, keys or tokens to git — use environment variables or a secrets manager, and rotate anything that was ever committed.
- Audit tags as well as branches: stale release tags are a common place for leaked secrets to survive.
- Delete old tags and branches, and scan repositories for secrets across all refs and history.

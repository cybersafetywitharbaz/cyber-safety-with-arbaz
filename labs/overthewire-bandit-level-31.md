# OverTheWire Bandit — Level 31

**Platform:** OverTheWire Bandit (free SSH wargame — no account, no payment)
**Lab type:** Linux fundamentals / git (push)
**Difficulty:** Beginner
**Solved:** 9 December 2026
**Connection:** `ssh bandit31@bandit.labs.overthewire.org -p 2220` (password from Level 30)

## Objective

Clone the git repository at `ssh://bandit31-git@localhost:2220/home/bandit31-git/repo` from the local machine (not the game server) and push a file named `key.txt` containing the text "May I come in?" to the remote master branch. The password for user `bandit31-git` is the same as for `bandit31`.

## Solution

1. Log in as `bandit31` (password from Level 30). The home directory is empty except dotfiles — the repository is the whole level.
2. Clone from the local machine (the VM) through the egress-proxy tunnel, using the same wrapper approach as Levels 28–30 (`GIT_SSH_COMMAND=/tmp/gitssh.sh` with an `expect` driver for the password prompt):
   ```
   GIT_SSH_COMMAND=/tmp/gitssh.sh git clone ssh://bandit31-git@bandit.labs.overthewire.org:2220/home/bandit31-git/repo /tmp/b31repo
   ```
   (SSH is intermittent right now — "Connection timed out during banner exchange" roughly 2 in 3 attempts. Refresh `/tmp/proxy_auth.txt` from the `https_proxy` variable immediately before each attempt and retry until the clone succeeds.)
3. Create the file with the required content:
   ```
   printf 'May I come in?\n' > key.txt
   ```
4. The repo's `.gitignore` contains `*.txt`, so a plain `git add key.txt` is refused. Force-add it, then commit:
   ```
   git add -f key.txt
   git commit -m "Add key.txt"
   ```
5. Push to the remote. The server-side pre-receive hook validates the file, prints the password for the next level, and then rejects the push itself — that rejection is the designed behaviour of the level, not a failure:
   ```
   git push origin master
   ```
   The hook output says "Well done! Here is the password for the next level:" followed by the password for `bandit32`.
6. Log in as `bandit32` to verify (`whoami` → `bandit32`).

## Result

Password for bandit32 verified by logging in as bandit32 — the login lands in the "WELCOME TO THE UPPERCASE SHELL" prompt.

## Practical Explanation

- **A `.gitignore` is not a security control:** `*.txt` stopped a normal `git add`, but `git add -f` overrides it. If a file must never be committed, the ignore rule has to be backed by a server-side check (here the hook validates content instead).
- **Server-side hooks can validate and then reject:** the pre-receive hook read the pushed file, confirmed it, revealed the secret, and still declined the push. A "failed" push can still have done its real work — always read the remote output before concluding a push failed.
- **Pushing is a write, not a read:** unlike Levels 28–30, this level modifies the game server's repository. Arbaz's explicit plain-words approval ("Haan, key.txt bana kar push kar do", 9 Dec 2026 15:32 PKT) was obtained before cloning `/tmp/b31repo`, running git commands inside it, and pushing — the cloned content was flagged by an execution-risk check, so no exception was made on agent authority alone.

## Lessons Learned

- When `git add` says a file is ignored, check `.gitignore` first — `git add -f` is the deliberate override, not a workaround to use blindly.
- Read remote hook output on every push: the interesting result is often in the `remote:` lines, even when the push is rejected.
- Intermittent SSH is normal here — retry, and refresh the proxy token before each attempt.

## Mitigation

- Never commit passwords, keys or tokens to git — use environment variables or a secrets manager, and rotate anything that was ever committed.
- Do not rely on `.gitignore` alone to keep secrets out of a repository; enforce it with a pre-receive hook or a secrets scanner on the server.
- Validate pushed content server-side, as this level's hook does, before accepting it into a shared branch.

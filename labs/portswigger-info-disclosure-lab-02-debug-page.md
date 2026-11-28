# Information Disclosure Lab 2 — Information Disclosure on Debug Page

- **Lab Name:** Information disclosure on debug page
- **Vulnerability Type:** Information disclosure (debug page / phpinfo)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a9e00820354a88d804d08e9002f00d6.web-security-academy.net/`

1. The home page HTML contains a comment pointing at the debug page:
   `/cgi-bin/phpinfo.php`.
2. `GET /cgi-bin/phpinfo.php` renders the PHP environment, including the
   application's `SECRET_KEY`.
3. Submitted the fresh key via `POST /submitSolution`
   (form-urlencoded `answer=<key>`) → `200 {"correct":true}`.
4. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance): `1xlksh7hdkytlfd9o0cr0cxyf38gyjsm`
- The 27 Nov answer (`uhhpneun00559ggk4xdyj0a0gval5t7m`) was rejected on
  fresh instances in batch A — the SECRET_KEY is a **per-instance value**.

## Retry history

- The batch B1 driver's first attempt failed twice: a regex bug captured
  trailing HTML (`/cgi-bin/phpinfo.php>Debug</a>`) from the home-page
  comment, and then a severe PortSwigger edge outage (up-windows of a few
  seconds every ~10 minutes, `curl` returning 000 / empty replies) stalled
  every fetch for ~12 minutes.
- An opportunistic fetcher (probe the edge continuously, fetch the instant
  an up-window appears) caught a window at 22:55:46 UTC and completed the
  fetch + submit in seconds.

## Practical Explanation

A debug endpoint (`phpinfo.php`) left reachable in production leaks
server configuration and application secrets. Anyone who finds the link
(in an HTML comment, in this lab) can read the framework secret key and
use it to forge sessions or tokens. Fix: disable/remove debug pages in
production and never link them from public pages.

## Lessons Learned

- HTML comments are recon gold: they often name hidden or debug paths.
- When the target edge flaps, poll continuously and strike in the
  up-window instead of retrying on a fixed schedule.
- Per-instance secrets must always be re-derived on the fresh instance;
  a stored value from an old instance is worthless.

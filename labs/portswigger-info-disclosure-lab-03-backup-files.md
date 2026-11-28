# Information Disclosure Lab 3 — Source Code Disclosure via Backup Files

- **Lab Name:** Source code disclosure via backup files
- **Vulnerability Type:** Information disclosure (backup file exposure)
- **Difficulty:** Apprentice
- **Status:** SOLVED 29 Nov 2026 (banner verified)

## Solution (re-derived on a fresh instance — Batch B1, 29 Nov 2026)

Fresh instance launched 03:23–03:29 PKT:
`https://0a6200900301f42382824213009200ed.web-security-academy.net/`

1. `GET /robots.txt` → `Disallow: /backup`.
2. `GET /backup/ProductTemplate.java.bak` (200, 1667 bytes) returns the
   Java source of `ProductTemplate`. Its `readObject()` builds a database
   connection with hardcoded credentials:
   `ConnectionBuilder.from("org.postgresql.Driver", "postgresql",
   "localhost", 5432, "postgres", "postgres", "<db-password>")`.
3. Submitted the fresh database password via `POST /submitSolution`
   (form-urlencoded `answer=<password>`) → `200 {"correct":true}`.
4. Fresh `GET /` shows "Congratulations, you solved the lab!" — banner verified.

- Fresh answer (this instance): `4psy6liw7jzuil9u8pe7hpem9wyphm5e`
- The 27 Nov answer (`b0serljfgwcea36wco1d97h3mtigke9g`) was a different
  per-instance value and does not transfer.

## Retry history

The batch B1 driver's first attempt fetched the `.bak` file but its
password regexes missed the value (the password sits as a bare string
argument in `ConnectionBuilder.from(...)`, not behind a `password =`
assignment). The opportunistic fetcher caught an edge up-window, printed
the full file, and the password was visible in the connection call.

## Practical Explanation

Backup files (`.bak`, `.old`, `~`) left on the web server are served as
static files. This one contained production source code with a hardcoded
database password. Fix: never deploy backup files to the web root, block
them at the server, and keep credentials out of source code entirely.

## Lessons Learned

- `robots.txt` doesn't just hide paths — it advertises them.
- When a regex misses, print the whole file: the secret was in plain
  sight as a function argument, not a named assignment.
- Secrets in source code are per-instance here; always re-derive.

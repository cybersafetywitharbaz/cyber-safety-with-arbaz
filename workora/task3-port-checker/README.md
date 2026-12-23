# Port Status Checker

**Author:** Arbaz Ahmed Naveed
**Role:** Cyber Security Intern at Workora
**Intern ID:** WKR-DEC26TOJAN27-4514
**Task:** Workora Task 3 — Port Status Checker

A small Python tool that checks whether a TCP port on a host is **open** or
**closed**, using Python's built-in `socket` library. No external packages
are needed.

## What is a port?

An IP address identifies a computer on a network. A **port** identifies a
specific service or application running on that computer. Ports are numbers
from 0 to 65535. Well-known examples:

| Port | Service | Use |
|------|---------|-----|
| 21   | FTP     | File transfer |
| 22   | SSH     | Secure remote login |
| 25   | SMTP    | Sending email |
| 53   | DNS     | Domain name lookup |
| 80   | HTTP    | Websites (unencrypted) |
| 443  | HTTPS   | Websites (encrypted) |
| 445  | SMB     | Windows file sharing |
| 3306 | MySQL   | Database |
| 3389 | RDP     | Windows remote desktop |
| 8080 | HTTP-Alt| Alternate web port |

Knowing which ports are open helps a defender confirm that only needed
services are exposed. Every unnecessary open port is extra attack surface.

## How TCP connection works (simple)

TCP is a connection-based protocol. Before data is sent, the two sides do a
**three-way handshake**:

1. **SYN** — the client says "I want to connect."
2. **SYN-ACK** — the server replies "Okay, I am listening."
3. **ACK** — the client confirms, and the connection is established.

This tool uses `socket.connect_ex()` to attempt that connection:

- If the handshake succeeds, the port is reported **OPEN**.
- If the connection is refused or times out, the port is reported **CLOSED**.

A timeout is set on every attempt so the tool never hangs waiting forever,
and errors (for example an unresolvable hostname) are handled gracefully
with a clear message instead of a crash.

## Usage

Check a single port on your own machine:

```bash
python3 port_status_checker.py --host 127.0.0.1 --port 80
```

Check the list of common ports on localhost:

```bash
python3 port_status_checker.py --common
```

Run the safe built-in demo (starts a temporary listener on localhost,
checks it as OPEN, checks a closed port, then stops the listener):

```bash
python3 port_status_checker.py --demo
```

Options:

- `--host` — host to check (default `127.0.0.1`)
- `--port` — single port number, 1–65535
- `--common` — check the common ports list
- `--timeout` — connection timeout in seconds (default `2.0`)
- `--demo` — localhost-only demo mode

## Sample output

Real output from a localhost test is saved in `sample-output.txt`.

## Ethics — read this first

Only check **localhost** or systems you **own** or have **written permission**
to test. Checking ports on other people's systems without permission can be
illegal and can get your connection or accounts blocked. This tool was built
and tested only against `127.0.0.1` (localhost).

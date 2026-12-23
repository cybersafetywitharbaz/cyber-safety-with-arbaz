#!/usr/bin/env python3
"""
Port Status Checker
Author: Arbaz Ahmed Naveed
Cyber Security Intern at Workora | Intern ID: WKR-DEC26TOJAN27-4514

A small Python tool that checks whether a TCP port is open or closed
using the socket library. It tries to open a TCP connection with a
timeout and reports the result.

ETHICS: Only check localhost or systems you own / have written
permission to test. Checking ports on other people's systems without
permission can be illegal.
"""

import argparse
import socket
import sys

# Well-known ports and the services that commonly use them.
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Alt",
}


def check_port(host: str, port: int, timeout: float = 2.0) -> bool:
    """Return True if a TCP connection to host:port succeeds."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return result == 0
    except socket.gaierror:
        print(f"[!] Could not resolve host: {host}")
        return False
    except OSError as exc:
        print(f"[!] Error checking {host}:{port} -> {exc}")
        return False


def report(host: str, port: int, timeout: float) -> bool:
    service = COMMON_PORTS.get(port, "unknown service")
    is_open = check_port(host, port, timeout)
    status = "OPEN" if is_open else "CLOSED"
    print(f"{host}:{port:<6} ({service:<12}) -> {status}")
    return is_open


def run_demo() -> None:
    """Localhost-only demo: start a temporary listener, then check it."""
    print("Demo mode: localhost only (127.0.0.1)")
    print("-" * 50)

    # Start a temporary TCP listener on an automatically chosen port.
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(1)
    open_port = listener.getsockname()[1]
    print(f"Temporary listener started on 127.0.0.1:{open_port}")

    try:
        report("127.0.0.1", open_port, timeout=2.0)   # expected OPEN
        report("127.0.0.1", 9, timeout=2.0)           # expected CLOSED
        report("127.0.0.1", 22, timeout=1.0)
        report("127.0.0.1", 80, timeout=1.0)
        report("127.0.0.1", 443, timeout=1.0)
    finally:
        listener.close()
        print("Temporary listener stopped.")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check whether TCP ports are open or closed. "
                    "Only test localhost or systems you own / have permission for."
    )
    parser.add_argument("--host", default="127.0.0.1",
                        help="Host to check (default: 127.0.0.1)")
    parser.add_argument("--port", type=int,
                        help="Single port number to check (1-65535)")
    parser.add_argument("--common", action="store_true",
                        help="Check the list of common ports")
    parser.add_argument("--timeout", type=float, default=2.0,
                        help="Connection timeout in seconds (default: 2.0)")
    parser.add_argument("--demo", action="store_true",
                        help="Run a safe localhost demo with a temporary listener")
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return 0

    if args.port is not None and not (1 <= args.port <= 65535):
        print("[!] Port must be between 1 and 65535.")
        return 1

    print(f"Checking host: {args.host}")
    print("Reminder: only test systems you own or have permission to test.")
    print("-" * 50)

    if args.common:
        for port in sorted(COMMON_PORTS):
            report(args.host, port, args.timeout)
    elif args.port is not None:
        report(args.host, args.port, args.timeout)
    else:
        parser.print_help()
        print("\nExample: python3 port_status_checker.py --host 127.0.0.1 --port 80")
        print("         python3 port_status_checker.py --common")
        print("         python3 port_status_checker.py --demo")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

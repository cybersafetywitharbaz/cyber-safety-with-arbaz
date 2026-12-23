#!/usr/bin/env python3
"""
Password Strength Checker
Workora Cyber Security Internship - Task 2

Author: Arbaz Ahmed Naveed
Role: Cyber Security Intern at Workora
Intern ID: WKR-DEC26TOJAN27-4514

Checks a password for length, character variety, common-password
membership, repeated/sequential patterns and estimated entropy, then
gives a score, a strength label and practical improvement suggestions.

Usage:
    python3 password_strength_checker.py           # hidden prompt
    python3 password_strength_checker.py --demo    # sample passwords only

The password you type is never printed, saved or sent anywhere.
"""

import argparse
import getpass
import math
import re
import sys

# Small built-in list of very common passwords (public knowledge).
# A real production checker would use a much larger breach corpus.
COMMON_PASSWORDS = {
    "123456", "123456789", "12345", "12345678", "1234567", "1234567890",
    "password", "password1", "password123", "qwerty", "qwerty123",
    "abc123", "111111", "123123", "admin", "letmein", "welcome",
    "monkey", "dragon", "football", "baseball", "iloveyou", "sunshine",
    "master", "shadow", "superman", "batman", "login", "princess",
    "solo", "starwars", "freedom", "whatever", "trustno1", "pakistan",
    "karachi", "cricket", "allah", "786786", "112233", "121212",
    "000000", "654321", "666666", "7777777", "888888", "qwertyuiop",
    "1q2w3e4r", "zxcvbnm", "asdfghjkl", "passw0rd", "p@ssw0rd",
    "changeme", "secret", "computer", "internet", "samsung",
}

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789",
             "qwertyuiop", "asdfghjkl", "zxcvbnm"]


def character_pool_size(password):
    """Size of the character set the password draws from."""
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", password):
        pool += 33  # printable symbols and space
    return pool


def entropy_bits(password):
    """Estimated entropy: length x log2(pool size)."""
    pool = character_pool_size(password)
    if pool == 0:
        return 0.0
    return len(password) * math.log2(pool)


def has_sequence(password, run=4):
    """True if the password contains a keyboard/alphabet run like abcd."""
    lowered = password.lower()
    for seq in SEQUENCES:
        for i in range(len(seq) - run + 1):
            if seq[i:i + run] in lowered or seq[i:i + run][::-1] in lowered:
                return True
    return False


def has_repeats(password):
    """True if one character repeats 3+ times in a row, e.g. aaa."""
    return re.search(r"(.)\1\1", password) is not None


def check_password(password):
    """Return (score 0-100, label, checks dict, suggestions list)."""
    checks = {
        "At least 12 characters": len(password) >= 12,
        "At least 8 characters": len(password) >= 8,
        "Uppercase letter (A-Z)": bool(re.search(r"[A-Z]", password)),
        "Lowercase letter (a-z)": bool(re.search(r"[a-z]", password)),
        "Digit (0-9)": bool(re.search(r"[0-9]", password)),
        "Symbol (!@#$...)": bool(re.search(r"[^A-Za-z0-9]", password)),
        "Not a common password": password.lower() not in COMMON_PASSWORDS,
        "No repeated characters (aaa)": not has_repeats(password),
        "No sequences (abcd / 1234)": not has_sequence(password),
    }

    score = 0
    # Length is the single biggest factor.
    if len(password) >= 16:
        score += 35
    elif len(password) >= 12:
        score += 28
    elif len(password) >= 8:
        score += 18
    elif len(password) >= 6:
        score += 8

    # Character variety.
    for key in ("Uppercase letter (A-Z)", "Lowercase letter (a-z)",
                "Digit (0-9)", "Symbol (!@#$...)"):
        if checks[key]:
            score += 10

    # Hygiene bonuses / penalties.
    if checks["Not a common password"]:
        score += 15
    else:
        score -= 40
    if checks["No repeated characters (aaa)"]:
        score += 5
    if checks["No sequences (abcd / 1234)"]:
        score += 5

    score = max(0, min(100, score))

    if score >= 85:
        label = "Very Strong"
    elif score >= 70:
        label = "Strong"
    elif score >= 50:
        label = "Medium"
    elif score >= 30:
        label = "Weak"
    else:
        label = "Very Weak"

    suggestions = []
    if not checks["At least 12 characters"]:
        suggestions.append("Use at least 12 characters - longer is stronger.")
    if not checks["Uppercase letter (A-Z)"]:
        suggestions.append("Add an uppercase letter (A-Z).")
    if not checks["Lowercase letter (a-z)"]:
        suggestions.append("Add a lowercase letter (a-z).")
    if not checks["Digit (0-9)"]:
        suggestions.append("Add a digit (0-9).")
    if not checks["Symbol (!@#$...)"]:
        suggestions.append("Add a symbol such as ! @ # $ %.")
    if not checks["Not a common password"]:
        suggestions.append("This is a very common password - never use it.")
    if not checks["No repeated characters (aaa)"]:
        suggestions.append("Avoid repeating the same character (aaa, 111).")
    if not checks["No sequences (abcd / 1234)"]:
        suggestions.append("Avoid sequences like abcd, 1234 or qwerty.")
    if not suggestions:
        suggestions.append("Good password. Keep it unique for every account "
                           "and enable two-factor authentication (2FA).")

    return score, label, checks, suggestions


def report(password, show_password=False):
    score, label, checks, suggestions = check_password(password)
    bits = entropy_bits(password)
    bar_filled = score // 5
    bar = "#" * bar_filled + "-" * (20 - bar_filled)

    print("-" * 52)
    if show_password:
        print(f"Sample password : {password}")
    print(f"Length          : {len(password)} characters")
    print(f"Entropy estimate: {bits:.1f} bits")
    print(f"Score           : {score}/100  [{bar}]")
    print(f"Strength        : {label}")
    print("Checks:")
    for name, passed in checks.items():
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}")
    print("Suggestions:")
    for tip in suggestions:
        print(f"  - {tip}")
    print("-" * 52)


DEMO_PASSWORDS = [
    "123456",
    "password",
    "Cricket2026",
    "Karachi#2026",
    "Tr7!mQ9#vX2$pL8&",
    "correct horse battery staple",
]


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check how strong a password is (nothing is stored).")
    parser.add_argument("--demo", action="store_true",
                        help="run with built-in sample passwords")
    args = parser.parse_args(argv)

    print("Password Strength Checker")
    print("Workora Cyber Security Internship - Task 2")
    print("Author: Arbaz Ahmed Naveed, Cyber Security Intern at Workora")
    print()

    if args.demo:
        print("Demo mode - sample passwords only, never use these for real:")
        for sample in DEMO_PASSWORDS:
            report(sample, show_password=True)
        return 0

    try:
        password = getpass.getpass("Enter password to check (hidden): ")
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled.")
        return 1
    if not password:
        print("No password entered.")
        return 1
    report(password)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Password Strength Checker

**Workora Cyber Security Internship - Task 2**

Author: **Arbaz Ahmed Naveed**, Cyber Security Intern at Workora
Intern ID: WKR-DEC26TOJAN27-4514

A clean, original Python command-line tool that checks how strong a
password is and explains how to make it stronger. The password you type
is hidden while typing, and it is never printed, saved or sent anywhere.

## Features

- Length checks (8+ and 12+ characters)
- Character variety checks: uppercase, lowercase, digits, symbols
- Common-password list check (built-in list of very common passwords)
- Repeated character detection (aaa, 111)
- Sequence detection (abcd, 1234, qwerty)
- Entropy estimate in bits
- Score out of 100 with a strength label
  (Very Weak / Weak / Medium / Strong / Very Strong)
- Clear improvement suggestions for every failed check
- Hidden password input using `getpass`
- `--demo` mode with sample passwords only (never use samples for real)

## How to Run

Requires Python 3. No external libraries.

Check your own password (input stays hidden):

```bash
python3 password_strength_checker.py
```

Run the built-in demo with sample passwords:

```bash
python3 password_strength_checker.py --demo
```

## Sample Output

From `--demo` mode (full output saved in `sample-output.txt`):

```text
Sample password : 123456
Length          : 6 characters
Entropy estimate: 19.9 bits
Score           : 0/100  [--------------------]
Strength        : Very Weak
Checks:
  [FAIL] At least 12 characters
  [FAIL] Not a common password
  [FAIL] No sequences (abcd / 1234)
Suggestions:
  - Use at least 12 characters - longer is stronger.
  - This is a very common password - never use it.
  - Avoid sequences like abcd, 1234 or qwerty.
----------------------------------------------------
Sample password : Tr7!mQ9#vX2$pL8&
Length          : 16 characters
Entropy estimate: 105.1 bits
Score           : 100/100  [####################]
Strength        : Very Strong
Checks:
  [PASS] At least 12 characters
  [PASS] Uppercase letter (A-Z)
  [PASS] Lowercase letter (a-z)
  [PASS] Digit (0-9)
  [PASS] Symbol (!@#$...)
  [PASS] Not a common password
  [PASS] No repeated characters (aaa)
  [PASS] No sequences (abcd / 1234)
Suggestions:
  - Good password. Keep it unique for every account and enable
    two-factor authentication (2FA).
```

Demo scores summary:

| Sample | Score | Strength |
|---|---|---|
| `123456` | 0/100 | Very Weak |
| `password` | 0/100 | Very Weak |
| `Cricket2026` | 73/100 | Strong |
| `Karachi#2026` | 93/100 | Very Strong |
| `Tr7!mQ9#vX2$pL8&` | 100/100 | Very Strong |
| `correct horse battery staple` | 80/100 | Strong |

## How the Score Works

- Length gives up to 35 points (16+ characters earns the most).
- Each character type present (uppercase, lowercase, digit, symbol)
  gives 10 points.
- Not being a common password gives 15 points; a common password
  loses 40 points.
- No repeated characters and no sequences give 5 points each.
- Entropy is estimated as `length x log2(character pool size)`.

## Security Notes

- Never reuse one password on many accounts.
- A long passphrase is easier to remember and hard to crack.
- Turn on two-factor authentication (2FA) wherever it is offered.
- Never share your password or one-time codes with anyone.

## Files

- `password_strength_checker.py` - the tool
- `README.md` - this file
- `sample-output.txt` - captured `--demo` output

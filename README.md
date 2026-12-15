
# Password Strength Checker

## Project Description
Password Strength Checker is a Python-based cybersecurity project that checks password strength and provides suggestions to improve password security.

## Features
- Checks password length (minimum 12 characters).
- Checks uppercase and lowercase letters.
- Checks numeric digits.
- Checks special characters.
- Identifies common passwords.
- Detects repeated characters.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions for improving password security.
- Uses getpass to hide password input.
- Does not display or save the entered password.

## Technologies Used
- Python 3.14.11
- getpass module
- string module

## How to Run

1. Install Python 3.
2. Open PowerShell in the project folder.
3. Run the following command:

   py .\password_checker.py

4. Enter a test password when prompted.
5. View the strength result and suggestions.

## Password Strength Scoring



The program checks seven rules:
1. Minimum 12 characters.
2. At least one lowercase letter.
3. At least one uppercase letter.
4. At least one digit.
5. At least one special character.
6. Not a common password.
7. No three consecutive identical characters.

Each passed rule adds one point.

- Strong: 7 points, with at least 12 characters and not a common password.
- Medium: 4 to 6 points, unless the password is common.
- Weak: 0 to 3 points, or a common password.

## Test Results

| Test Password | Expected Result |
|---|---|
| password123 | Weak |
| 123456 | Weak |
| qwerty | Weak |
| hello123 | Medium |
| Rithu@2026 | Medium |
| Secure#Tiger2026 | Strong |

## Security Note
Passwords are entered using getpass. The program does not print or save the entered password.

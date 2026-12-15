
import getpass
import string

COMMON_PASSWORDS = {
    "password", "password123", "123456",
    "12345678", "qwerty", "admin",
    "welcome", "iloveyou"
}


def check_password(password):
    score = 0
    feedback = []

    # 1. Check password length
    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    # 2. Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # 3. Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # 4. Check digits
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # 5. Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # 6. Check common passwords
    if password.lower() not in COMMON_PASSWORDS:
        score += 1
    else:
        feedback.append("Avoid common passwords.")

    # 7. Check repeated characters
    repeated = any(
        password[i] == password[i + 1] == password[i + 2]
        for i in range(len(password) - 2)
    )

    if not repeated:
        score += 1
    else:
        feedback.append("Avoid repeating the same character 3 or more times.")

    # Determine password strength
    if score >= 6 and len(password) >= 12:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score, feedback


def main():
    print("=" * 40)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 40)

    password = getpass.getpass("Enter your password: ")

    strength, score, feedback = check_password(password)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 7")

    if feedback:
        print("\nSuggestions to improve:")
        for suggestion in feedback:
            print("-", suggestion)
    else:
        print("\nExcellent! Your password passed all checks.")

    print("\nYour password was not displayed or saved.")


if __name__ == "__main__":
    main()

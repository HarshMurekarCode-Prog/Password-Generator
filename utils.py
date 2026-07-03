import secrets
import string


# -----------------------------
# Character Sets
# -----------------------------
UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
NUMBERS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/|"


SIMILAR = "O0Il1"
AMBIGUOUS = "{}[]()/\\'\"`~,;:.<>"


# -----------------------------
# Password Generator
# -----------------------------
def generate_password(
    length=12,
    uppercase=True,
    lowercase=True,
    numbers=True,
    symbols=True,
    exclude_similar=False,
    exclude_ambiguous=False
):
    characters = ""

    if uppercase:
        characters += UPPERCASE

    if lowercase:
        characters += LOWERCASE

    if numbers:
        characters += NUMBERS

    if symbols:
        characters += SYMBOLS

    if exclude_similar:
        for ch in SIMILAR:
            characters = characters.replace(ch, "")

    if exclude_ambiguous:
        for ch in AMBIGUOUS:
            characters = characters.replace(ch, "")

    if not characters:
        raise ValueError("Select at least one character type.")

    password = "".join(secrets.choice(characters) for _ in range(length))

    return password


# -----------------------------
# Password Strength Checker
# -----------------------------
def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in SYMBOLS for c in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


# -----------------------------
# Generate Multiple Passwords
# -----------------------------
def generate_multiple(count, **kwargs):
    passwords = []

    for _ in range(count):
        passwords.append(generate_password(**kwargs))

    return passwords


# -----------------------------
# Password Statistics
# -----------------------------
def password_statistics(password):
    stats = {
        "Length": len(password),
        "Uppercase": sum(c.isupper() for c in password),
        "Lowercase": sum(c.islower() for c in password),
        "Numbers": sum(c.isdigit() for c in password),
        "Symbols": sum(c in SYMBOLS for c in password),
    }

    return stats


# -----------------------------
# Random Username Generator
# -----------------------------
def random_username(length=10):
    chars = string.ascii_lowercase + string.digits
    return "".join(secrets.choice(chars) for _ in range(length))


# -----------------------------
# PIN Generator
# -----------------------------
def generate_pin(length=4):
    return "".join(secrets.choice(NUMBERS) for _ in range(length))


# -----------------------------
# Test
# -----------------------------
if __name__ == "__main__":
    pwd = generate_password(
        length=16,
        uppercase=True,
        lowercase=True,
        numbers=True,
        symbols=True
    )

    print("Password:", pwd)
    print("Strength:", check_strength(pwd))
    print("Statistics:", password_statistics(pwd))
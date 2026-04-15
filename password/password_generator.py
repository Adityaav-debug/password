pyth# password_generator.py

import string
import secrets

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (8–64): "))
            if 8 <= length <= 64:
                return length
            else:
                print("❌ Length must be between 8 and 64.")
        except ValueError:
            print("❌ Please enter a valid number.")

def get_yes_no(prompt):
    while True:
        choice = input(prompt + " (y/n): ").lower()
        if choice in ['y', 'n']:
            return choice == 'y'
        else:
            print("❌ Please enter 'y' or 'n'.")

def build_character_pool(include_lower, include_upper, include_digits, include_symbols):
    pool = ""
    guaranteed_chars = []

    if include_lower:
        pool += string.ascii_lowercase
        guaranteed_chars.append(secrets.choice(string.ascii_lowercase))

    if include_upper:
        pool += string.ascii_uppercase
        guaranteed_chars.append(secrets.choice(string.ascii_uppercase))

    if include_digits:
        pool += string.digits
        guaranteed_chars.append(secrets.choice(string.digits))

    if include_symbols:
        pool += string.punctuation
        guaranteed_chars.append(secrets.choice(string.punctuation))

    return pool, guaranteed_chars

def generate_password(length, pool, guaranteed_chars):
    remaining_length = length - len(guaranteed_chars)

    password_chars = guaranteed_chars.copy()

    for _ in range(remaining_length):
        password_chars.append(secrets.choice(pool))

    # Shuffle to avoid predictable placement
    secrets.SystemRandom().shuffle(password_chars)

    return ''.join(password_chars)

def main():
    print("🔐 Secure Password Generator\n")

    length = get_password_length()

    include_lower = get_yes_no("Include lowercase letters?")
    include_upper = get_yes_no("Include uppercase letters?")
    include_digits = get_yes_no("Include digits?")
    include_symbols = get_yes_no("Include special symbols?")

    if not (include_lower or include_upper or include_digits or include_symbols):
        print("❌ Error: At least one character type must be selected.")
        return

    pool, guaranteed_chars = build_character_pool(
        include_lower, include_upper, include_digits, include_symbols
    )

    password = generate_password(length, pool, guaranteed_chars)

    print("\n✅ Generated Secure Password:")
    print(password)

if __name__ == "__main__":
    main()
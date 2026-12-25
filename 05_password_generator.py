"""Generate a random password using Python's secure secrets module."""

import secrets
import string

def generate_password(length):
    if length < 8:
        raise ValueError("Choose a length of at least 8 characters.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))

def main():
    try:
        length = int(input("Password length (minimum 8): "))
        print("Generated password:", generate_password(length))
        print("Store it in a trusted password manager; do not share it.")
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()

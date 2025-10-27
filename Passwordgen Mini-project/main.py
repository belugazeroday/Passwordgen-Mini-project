import random
import string
from cryptography.fernet import Fernet

# -----------------------------
# KEY MANAGEMENT
# -----------------------------
def generate_key():
    """Generate encryption key (only once)."""
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
    print("Encryption key generated and saved as 'key.key'")

def load_key():
    """Load existing encryption key."""
    return open("key.key", "rb").read()

# -----------------------------
# PASSWORD GENERATOR
# -----------------------------
def generate_password(length):
    """Generate password that contains both letters and numbers/specials."""
    if length < 5 or length > 32:
        print("Password length must be between 5 and 32 characters.")
        return None

    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?/"

    # Ensure password has at least one letter and one special/number
    all_chars = letters + numbers + symbols
    password = random.choice(letters) + random.choice(numbers + symbols)
    password += ''.join(random.choices(all_chars, k=length - 2))

    password_list = list(password)
    random.shuffle(password_list)
    return ''.join(password_list)

# -----------------------------
# SAVE PASSWORD (ENCRYPTED)
# -----------------------------
def save_password(note, password):
    key = load_key()
    fernet = Fernet(key)
    encrypted = fernet.encrypt(password.encode())

    with open("passwords.txt", "a") as file:
        file.write(f"{note}: {encrypted.decode()}\n")
    print(f"Password for '{note}' saved securely!")

# -----------------------------
# VIEW PASSWORDS
# -----------------------------
def view_passwords():
    key = load_key()
    fernet = Fernet(key)

    try:
        with open("passwords.txt", "r") as file:
            for line in file.readlines():
                note, enc_pass = line.strip().split(": ")
                decrypted = fernet.decrypt(enc_pass.encode()).decode()
                print(f"{note}: {decrypted}")
    except FileNotFoundError:
        print("No passwords saved yet!")

# -----------------------------
# MAIN PROGRAM
# -----------------------------
def main():
    try:
        load_key()
    except FileNotFoundError:
        generate_key()

    while True:
        mode = input("\nWould you like to add or view passwords? (add/view/quit): ").lower()
        if mode == "quit":
            print("Goodbye 👋")
            break
        elif mode == "add":
            note = input("Describe this password (e.g. 'Google Account'): ")
            try:
                length = int(input("How many characters should it have (5–32)? "))
                password = generate_password(length)
                if password:
                    print(f"Generated password: {password}")
                    save_password(note, password)
            except ValueError:
                print("Please enter a valid number.")
        elif mode == "view":
            view_passwords()
        else:
            print("Invalid option. Type 'add', 'view', or 'quit'.")

if __name__ == "__main__":
    main()

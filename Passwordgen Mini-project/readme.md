![Python](https://img.shields.io/badge/Python-3.11-blue)
![Encryption](https://img.shields.io/badge/Encrypted-Yes-green)
![Clipboard](https://img.shields.io/badge/Copied%20to%20Clipboard-Automatically-orange)


# Secure Password Generator

A Python-based password generator that creates strong, random passwords, automatically copies them to your clipboard using `pyperclip`, and securely encrypts them using `cryptography`.  
It also stores the encrypted passwords in a text file, ensuring that your credentials are safely backed up.

---

## Features
- Generate strong passwords (5–32 characters)
- Must include both letters and numbers/special characters
- Automatically copies the generated password to clipboard (via `pyperclip`)
- Encrypts all saved passwords using the Fernet symmetric encryption method
- Allows you to view passwords (decrypted safely)
- Saves a note/description for each password (e.g. *“Google Account”*)

---

## 🛠 Requirements
Before running the project, install these dependencies:

```bash
pip install cryptography pyperclip

-- How to Run

Clone or download the repository.

Open a terminal in the project folder.

Run the program:

python main.py


Choose between:

add → to generate and save a password

view → to decrypt and view saved passwords

quit → to exit the app
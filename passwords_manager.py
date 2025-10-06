# Make sure you have the cryptography package installed:
# pip install cryptography

from cryptography.fernet import Fernet

# --------- Key utilities ----------
def write_key():
    """Generate a new key and save it into 'key.key' (binary)."""
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    """Load the key from 'key.key' (binary) and return it."""
    with open("key.key", "rb") as key_file:
        return key_file.read()

# Ensure key exists (generate once if missing)
try:
    key = load_key()
except FileNotFoundError:
    write_key()
    key = load_key()

fer = Fernet(key)  # initialize Fernet with the key

# --------- Core functions ----------
def add():
    """Add an account name + encrypted password to passwords.txt"""
    name = input("Account name: ")
    pwd = input("Password: ")

    # encrypt the password (bytes in, bytes out), then decode to string to store
    encrypted_pwd = fer.encrypt(pwd.encode()).decode()

    # append "AccountName|EncryptedPassword" as a new line
    with open("passwords.txt", "a") as f:
        f.write(name + "|" + encrypted_pwd + "\n")

def view():
    """Read passwords.txt, decrypt each stored password, and print them."""
    try:
        with open("passwords.txt", "r") as f:
            for line in f.readlines():
                data = line.rstrip()             # remove trailing newline
                if not data:
                    continue
                user, encrypted = data.split("|")
                # decrypt: encoded string -> bytes -> decrypt -> text
                decrypted = fer.decrypt(encrypted.encode()).decode()
                print(f"User: {user} | Password: {decrypted}")
    except FileNotFoundError:
        print("No passwords saved yet.")

# --------- Main loop ----------
def main():
    while True:
        mode = input("Would you like to add a new password or view existing ones? (add/view) or 'q' to quit: ").lower()
        if mode == "q":
            break
        elif mode == "add":
            add()
        elif mode == "view":
            view()
        else:
            print("Invalid mode. Try 'add', 'view', or 'q'.")

if __name__ == "__main__":
    main()

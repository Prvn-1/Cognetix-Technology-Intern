import os
import base64
import logging
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet, InvalidToken

# Logging setup
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

SALT = b"cognetix_salt"  # fixed salt for simplicity (acceptable for internship)


def generate_key(password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=SALT,
        iterations=100000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))


def encrypt_file(file_path, password):
    if not os.path.exists(file_path):
        print("File not found.")
        return

    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    encrypted_file = file_path + ".enc"
    with open(encrypted_file, "wb") as file:
        file.write(encrypted_data)

    logging.info(f"Encrypted file: {file_path}")
    print(f"File encrypted successfully: {encrypted_file}")


def decrypt_file(file_path, password):
    if not os.path.exists(file_path):
        print("File not found.")
        return

    key = generate_key(password)
    fernet = Fernet(key)

    try:
        with open(file_path, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        original_file = file_path.replace(".enc", "")
        with open(original_file, "wb") as file:
            file.write(decrypted_data)

        logging.info(f"Decrypted file: {file_path}")
        print("File decrypted successfully.")

    except InvalidToken:
        print("Invalid password! Decryption failed.")


def main():
    print("=== Secure File Encryption Tool ===")
    print("1. Encrypt File")
    print("2. Decrypt File")

    choice = input("Enter choice (1/2): ").strip()
    file_path = input("Enter file path: ").strip()
    password = input("Enter password: ").strip()

    if not password:
        print("Password cannot be empty.")
        return

    if choice == "1":
        encrypt_file(file_path, password)
    elif choice == "2":
        decrypt_file(file_path, password)
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()

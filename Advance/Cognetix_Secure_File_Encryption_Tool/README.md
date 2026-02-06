# Secure File Encryption Tool

A Python CLI tool to securely encrypt and decrypt files using AES encryption.

## Features
- AES-based file encryption and decryption
- Password-based encryption key
- Handles invalid passwords gracefully
- Optional logging of operations

## Technologies Used
- Python
- cryptography library (AES, PBKDF2)

## How to Run
1. Install dependency:
   pip install cryptography
2. Run the script:
   python file_encryptor.py
3. Choose encrypt or decrypt
4. Enter file path and password

## Notes
- Encrypted files are saved with .enc extension
- Use the same password for decryption

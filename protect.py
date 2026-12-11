import os
import hashlib
import base64
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

def get_key(password, salt):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000)
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def get_hash(filename):
    with open(filename, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

def encrypt_file(filename, password):
    salt = os.urandom(16)
    key = get_key(password, salt)
    fernet = Fernet(key)
    with open(filename, 'rb') as f:
        data = f.read()
    encrypted = fernet.encrypt(data)
    with open(filename + ".locked", 'wb') as f:
        f.write(salt + encrypted)
    print(f"Encrypted! Saved as {filename}.locked")
    print(f"Original SHA-256: {get_hash(filename)}")

def decrypt_file(filename, password):
    with open(filename, 'rb') as f:
        content = f.read()
    salt = content[:16]
    encrypted = content[16:]
    key = get_key(password, salt)
    fernet = Fernet(key)
    try:
        decrypted = fernet.decrypt(encrypted)
    except InvalidToken:
        print("ERROR: Wrong password! No file created.")
        return
    original_name = filename.replace(".locked", "")
    out_name = "decrypted_" + original_name
    with open(out_name, 'wb') as f:
        f.write(decrypted)
    print(f"Decrypted! Saved as {out_name}")
    print(f"Decrypted SHA-256: {get_hash(out_name)}")
    print("Compare this hash with original hash - they must match!")

print("=== File Protection Utility ===")
print("1. Encrypt")
print("2. Decrypt")
choice = input("Choose (1/2): ")
filename = input("Enter file name: ")
password = input("Enter password: ")

if choice == "1":
    encrypt_file(filename, password)
elif choice == "2":
    decrypt_file(filename, password)
else:
    print("Invalid choice!")

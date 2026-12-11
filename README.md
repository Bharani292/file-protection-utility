# File Protection Utility
Lock and unlock your files using a password.

## How it works
- Password is NEVER stored. Only Salt is stored (first 16 bytes of .locked file)
- Password + Salt -> PBKDF2 -> Strong Key -> Fernet Encryption
- Wrong password gives ERROR, no file is created (InvalidToken)
- Decrypted file SHA-256 hash must match Original file SHA-256 hash

## How to Run
pip install cryptography
python protect.py

## Testing
1. Test with test.txt (text file)
2. Test with any image (.jpg / .png)
3. Note Original SHA-256, Decrypt pannitu Decrypted SHA-256 compare pannu - same-a irukanum
4. Wrong password kuduthu paaru - ERROR varanum, file create aagathu

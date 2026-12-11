import os

def lock_file(filename, password):
    with open(filename, 'rb') as f:
        data = f.read()
    
    # Simple XOR lock using password
    key = password.encode()
    locked = bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
    
    with open(filename + ".locked", 'wb') as f:
        f.write(locked)
    print(f"{filename} locked successfully! Saved as {filename}.locked")

def unlock_file(filename, password):
    with open(filename, 'rb') as f:
        data = f.read()
    
    key = password.encode()
    unlocked = bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
    
    original_name = filename.replace(".locked", "")
    with open("unlocked_" + original_name, 'wb') as f:
        f.write(unlocked)
    print(f"{filename} unlocked successfully! Saved as unlocked_{original_name}")

print("=== File Protection Utility ===")
print("1. Lock File")
print("2. Unlock File")
choice = input("Choose (1/2): ")

filename = input("Enter file name: ")
password = input("Enter password: ")

if choice == "1":
    lock_file(filename, password)
elif choice == "2":
    unlock_file(filename, password)
else:
    print("Invalid choice!")

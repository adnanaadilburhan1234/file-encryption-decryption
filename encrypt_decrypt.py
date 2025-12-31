from cryptography.fernet import Fernet
import os

# Step 1: Generate Key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Encryption key generated and saved as 'secret.key'")

# Step 2: Load Key
def load_key():
    return open("secret.key", "rb").read()

# Step 3: Encrypt a File
def encrypt_file(filename, key):
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' does not exist.")
        return
    f = Fernet(key)
    with open(filename, "rb") as file:
        data = file.read()
    encrypted = f.encrypt(data)
    encrypted_file = filename + ".encrypted"
    with open(encrypted_file, "wb") as file:
        file.write(encrypted)
    print(f"[+] {filename} encrypted successfully → {encrypted_file}")

# Step 4: Decrypt a File
def decrypt_file(encrypted_file, key):
    if not os.path.exists(encrypted_file):
        print(f"Error: File '{encrypted_file}' does not exist.")
        return
    f = Fernet(key)
    with open(encrypted_file, "rb") as file:
        data = file.read()
    try:
        decrypted = f.decrypt(data)
    except:
        print("Error: Decryption failed. Wrong key or corrupted file.")
        return
    new_file = encrypted_file.replace(".encrypted", ".decrypted")
    with open(new_file, "wb") as file:
        file.write(decrypted)
    print(f"[+] {encrypted_file} decrypted successfully → {new_file}")

# ====== MAIN PROGRAM ======
if __name__ == "__main__":
    # Automatically generate key if not exists
    if not os.path.exists("secret.key"):
        print("[*] No encryption key found. Generating new key...")
        generate_key()

    key = load_key()

    action = input("Encrypt or Decrypt file? (e/d): ").lower()
    filename = input("Enter file name with extension: ")

    if action == "e":
        encrypt_file(filename, key)
    elif action == "d":
        decrypt_file(filename, key)
    else:
        print("Invalid option! Please enter 'e' for encrypt or 'd' for decrypt.")

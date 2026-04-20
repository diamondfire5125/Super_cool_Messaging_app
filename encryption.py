from cryptography.fernet import Fernet
import os

if not os.path.exists("key.key"):
    with open("key.key", "wb") as f:
        key = Fernet.generate_key()
        f.write(key)
else:
    with open("key.key", "rb") as f:
        key = f.read()

fernet = Fernet(key)

def encrypt_message(message):
    
    return fernet.encrypt(message.encode())

def decrypt_message(message):
    
    return fernet.decrypt(message).decode()
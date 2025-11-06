from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# Function to ensure 8-byte (64-bit) key
def prepare_key(key_str):
    key = key_str.encode("utf-8")
    if len(key) < 8:
        key = key.ljust(8, b'0')  # pad if shorter
    elif len(key) > 8:
        key = key[:8]  # truncate if longer
    return key

# User inputs
plaintext = input("Enter plaintext: ")
key_str = input("Enter 8-character key: ")  # must be 8 chars for DES
key = prepare_key(key_str)

# Create cipher in ECB mode
cipher = DES.new(key, DES.MODE_ECB)

# Encrypt
padded_text = pad(plaintext.encode("utf-8"), DES.block_size)
ciphertext = cipher.encrypt(padded_text)
print("Ciphertext (hex):", ciphertext.hex())

# Decrypt
decipher = DES.new(key, DES.MODE_ECB)
decrypted_text = unpad(decipher.decrypt(ciphertext), DES.block_size).decode("utf-8")
print("Decrypted plaintext:", decrypted_text)

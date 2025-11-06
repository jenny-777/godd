# aes_demo.py
import os
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# ---------- Utilities ----------
BLOCK_SIZE = 16

def pkcs7_pad(data: bytes) -> bytes:
    pad_len = BLOCK_SIZE - (len(data) % BLOCK_SIZE)
    return data + bytes([pad_len]) * pad_len

def pkcs7_unpad(data: bytes) -> bytes:
    if not data or len(data) % BLOCK_SIZE != 0:
        raise ValueError("Invalid padded data.")
    pad_len = data[-1]
    if pad_len < 1 or pad_len > BLOCK_SIZE:
        raise ValueError("Invalid padding length.")
    if data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("Invalid padding bytes.")
    return data[:-pad_len]

def derive_key_from_passphrase(passphrase: str, key_size_bits: int = 256) -> bytes:
    # Simple derivation (for demo). For production use PBKDF2 / scrypt / Argon2.
    h = hashlib.sha256(passphrase.encode('utf-8')).digest()
    if key_size_bits == 128:
        return h[:16]
    elif key_size_bits == 192:
        return h[:24]
    elif key_size_bits == 256:
        return h
    else:
        raise ValueError("Unsupported key size; choose 128/192/256")

# ---------- AES-CBC encryption/decryption ----------
def aes_cbc_encrypt(plaintext: bytes, key: bytes) -> bytes:
    iv = get_random_bytes(16)  # 128-bit IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ct = cipher.encrypt(pkcs7_pad(plaintext))
    # Store as IV || ciphertext
    return iv + ct

def aes_cbc_decrypt(iv_and_ciphertext: bytes, key: bytes) -> bytes:
    if len(iv_and_ciphertext) < 16:
        raise ValueError("Ciphertext too short.")
    iv = iv_and_ciphertext[:16]
    ct = iv_and_ciphertext[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt_padded = cipher.decrypt(ct)
    return pkcs7_unpad(pt_padded)

# ---------- File helpers ----------
def encrypt_file(in_path: str, out_path: str, key: bytes):
    with open(in_path, 'rb') as f:
        plaintext = f.read()
    iv_ct = aes_cbc_encrypt(plaintext, key)
    with open(out_path, 'wb') as f:
        f.write(iv_ct)

def decrypt_file(in_path: str, out_path: str, key: bytes):
    with open(in_path, 'rb') as f:
        iv_ct = f.read()
    plaintext = aes_cbc_decrypt(iv_ct, key)
    with open(out_path, 'wb') as f:
        f.write(plaintext)

# ---------- Demo ----------
if __name__ == "__main__":
    passphrase = "my strong passphrase"
    key = derive_key_from_passphrase(passphrase, key_size_bits=256)  # AES-256

    message = b"Hello! This is a secret message that we're encrypting with AES."
    print("Original:", message)

    iv_ct = aes_cbc_encrypt(message, key)
    print("Ciphertext (hex):", iv_ct.hex())

    recovered = aes_cbc_decrypt(iv_ct, key)
    print("Decrypted:", recovered)

    assert recovered == message
    print("Success: decrypted message matches original.")

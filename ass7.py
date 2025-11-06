# rsa_demo.py
import random
from sympy import isprime

# --- Step 1: Generate large prime numbers ---
def generate_large_prime(bits=8):
    while True:
        num = random.getrandbits(bits)
        if isprime(num):
            return num

# --- Step 2: Compute GCD ---
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# --- Step 3: Compute modular inverse (d = e^-1 mod phi) ---
def mod_inverse(e, phi):
    def egcd(a, b):
        if a == 0:
            return (b, 0, 1)
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)
    g, x, y = egcd(e, phi)
    if g != 1:
        raise Exception('No modular inverse')
    return x % phi

# --- Step 4: RSA key generation ---
def generate_keys(bits=8):
    p = generate_large_prime(bits)
    q = generate_large_prime(bits)
    while q == p:
        q = generate_large_prime(bits)
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose e
    e = random.randrange(2, phi)
    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)

    # Compute d
    d = mod_inverse(e, phi)
    return ((e, n), (d, n))

# --- Step 5: Encryption ---
def encrypt(plaintext, public_key):
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in plaintext]
    return cipher

# --- Step 6: Decryption ---
def decrypt(ciphertext, private_key):
    d, n = private_key
    plain = [chr(pow(char, d, n)) for char in ciphertext]
    return ''.join(plain)

# --- Step 7: Demo ---
if __name__ == "__main__":
    public_key, private_key = generate_keys(bits=8)
    print("Public Key:", public_key)
    print("Private Key:", private_key)

    message = "HELLO"
    print("\nOriginal Message:", message)

    cipher = encrypt(message, public_key)
    print("Encrypted:", cipher)

    decrypted = decrypt(cipher, private_key)
    print("Decrypted:", decrypted)

    if message == decrypted:
        print("\nSUCCESS: RSA encryption/decryption works correctly!")
    else:
        print("\nERROR: Mismatch found.")

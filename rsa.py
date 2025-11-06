#!/usr/bin/env python3
"""
Pure Python RSA Digital Signature (educational)
Implements key generation, signing, and verification.
Uses only Python standard library (hashlib, random).
"""

import hashlib
import random

# --- Helper functions for RSA math ---

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def modinv(a, m):
    """Modular inverse using extended Euclidean algorithm."""
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise ValueError("No modular inverse")
    return x % m

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        g, y, x = extended_gcd(b % a, a)
        return g, x - (b // a) * y, y

def is_probable_prime(n, k=5):
    """Miller-Rabin primality test."""
    if n < 2:
        return False
    # small primes
    for p in [2,3,5,7,11,13,17,19,23,29]:
        if n % p == 0:
            return n == p
    # write n-1 = 2^r * d
    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1
    # witness loop
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits=512):
    """Generate a probable prime of specified bit length."""
    while True:
        p = random.getrandbits(bits)
        p |= (1 << bits - 1) | 1  # ensure correct bit length & odd
        if is_probable_prime(p):
            return p

# --- RSA key generation ---

def generate_rsa_keypair(bits=1024):
    """Generate RSA public/private key pair."""
    e = 65537
    # generate two distinct primes
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    while p == q:
        q = generate_prime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)
    if gcd(e, phi) != 1:
        # regenerate
        return generate_rsa_keypair(bits)
    d = modinv(e, phi)
    return (e, n), (d, n)

# --- Signing and verification ---

def hash_message(message: bytes) -> int:
    """Return integer representation of SHA-256 hash."""
    h = hashlib.sha256(message).digest()
    return int.from_bytes(h, byteorder='big')

def sign(message: str, private_key: tuple) -> int:
    """Sign message with private key (d, n). Returns signature as integer."""
    d, n = private_key
    h = hash_message(message.encode('utf-8'))
    signature = pow(h, d, n)
    return signature

def verify(message: str, signature: int, public_key: tuple) -> bool:
    """Verify signature with public key (e, n)."""
    e, n = public_key
    h = hash_message(message.encode('utf-8'))
    h_from_sig = pow(signature, e, n)
    return h == h_from_sig

# --- Demo usage ---

def main():
    print("Generating RSA keys (this may take a few seconds)...")
    public_key, private_key = generate_rsa_keypair(512)  # smaller for speed in demo
    print("Public key (e, n):", public_key)
    print("Private key (d, n):", private_key)

    msg = input("Enter message to sign: ")
    sig = sign(msg, private_key)
    print("Signature (integer):", sig)

    valid = verify(msg, sig, public_key)
    print("Signature valid:", valid)

    # show tampering check
    tampered = msg + "!"
    print("Tampered message valid?:", verify(tampered, sig, public_key))

if __name__ == "__main__":
    main()

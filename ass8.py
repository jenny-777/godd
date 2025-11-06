# diffie_hellman.py
import random

def diffie_hellman_key_exchange():
    # Step 1: Choose a large prime number p and primitive root g
    p = 23        # small prime for demo; use 2048-bit primes in practice
    g = 5         # primitive root modulo p

    print(f"Publicly known values:\nPrime (p): {p}\nPrimitive Root (g): {g}\n")

    # Step 2: Private keys for Alice and Bob
    a = random.randint(2, p-2)   # Alice's private key
    b = random.randint(2, p-2)   # Bob's private key

    print(f"Alice's private key (a): {a}")
    print(f"Bob's private key (b): {b}\n")

    # Step 3: Public keys
    A = pow(g, a, p)  # A = g^a mod p
    B = pow(g, b, p)  # B = g^b mod p

    print(f"Alice's public key (A): {A}")
    print(f"Bob's public key (B): {B}\n")

    # Step 4: Shared secret computation
    K_alice = pow(B, a, p)
    K_bob = pow(A, b, p)

    print(f"Alice's computed shared secret: {K_alice}")
    print(f"Bob's computed shared secret: {K_bob}\n")

    # Step 5: Verification
    if K_alice == K_bob:
        print("SUCCESS: Shared secret established successfully!")
    else:
        print("ERROR: Shared keys do not match.")

    # Optional attacker simulation
    print("\nEve (attacker) sees only:")
    print(f"p = {p}, g = {g}, A = {A}, B = {B}")
    print("Without 'a' or 'b', Eve cannot compute the shared secret.")

if __name__ == "__main__":
    diffie_hellman_key_exchange()

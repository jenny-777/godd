# Extended Euclidean Algorithm for modular inverse
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y

def mod_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None  # inverse does not exist
    return x % m

# Chinese Remainder Theorem implementation
def chinese_remainder(a, n):
    N = 1
    for ni in n:
        N *= ni  # product of all moduli

    result = 0
    for ai, ni in zip(a, n):
        Ni = N // ni
        inv = mod_inverse(Ni, ni)
        result += ai * Ni * inv

    return result % N

# Example
a = [2, 3, 2]      # Remainders
n = [3, 5, 7]      # Moduli (pairwise coprime)
x = chinese_remainder(a, n)
print(f"Solution x = {x}")  # Expected: 23

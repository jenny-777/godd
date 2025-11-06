# Euclidean Algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Extended Euclidean Algorithm
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y

# Modular Inverse using Extended Euclidean Algorithm
def mod_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None  # Inverse doesn't exist
    else:
        return x % m

# Example Run
a, b = 252, 105
print("GCD of", a, "and", b, ":", gcd(a, b))

g, x, y = extended_gcd(a, b)
print(f"Extended GCD results: gcd = {g}, x = {x}, y = {y}")
print(f"Check Bézout: {a}*{x} + {b}*{y} = {a*x + b*y}")

m = 26
inv = mod_inverse(7, m)
print("Modular inverse of 7 mod 26:", inv)

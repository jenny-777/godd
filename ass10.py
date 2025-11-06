# digital_signature_dsa.py
from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.utils import Prehashed
from cryptography.exceptions import InvalidSignature

# Step 1: Key Generation
private_key = dsa.generate_private_key(key_size=1024)
public_key = private_key.public_key()

# Step 2: Message to be signed
message = b"Digital Signature Lab Experiment"
print("Original Message:", message.decode())

# Step 3: Signing the message
signature = private_key.sign(
    message,
    hashes.SHA256()
)

print("\nDigital Signature (hex):", signature.hex())

# Step 4: Verification (Valid message)
try:
    public_key.verify(signature, message, hashes.SHA256())
    print("Verification Successful: Signature is VALID ")
except InvalidSignature:
    print("Verification Failed ")

# Step 5: Tampering the message
tampered_message = b"Digital Signature Lab Experiments"  # changed last letter
print("\nTampered Message:", tampered_message.decode())

# Step 6: Verification (Tampered message)
try:
    public_key.verify(signature, tampered_message, hashes.SHA256())
    print("Verification Successful: Signature is VALID ")
except InvalidSignature:
    print("Verification Failed: Signature is INVALID")

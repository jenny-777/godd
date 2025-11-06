# sha1_demo.py
import hashlib

def compute_sha1(text):
    # Convert string to bytes
    message_bytes = text.encode('utf-8')
    # Compute SHA-1 digest
    sha1_hash = hashlib.sha1(message_bytes).hexdigest()
    return sha1_hash

if __name__ == "__main__":
    print("---- SHA-1 Message Digest Demo ----")
    text = input("Enter a message: ")

    digest = compute_sha1(text)
    print(f"\nOriginal Text: {text}")
    print(f"SHA-1 Digest : {digest}")

    # Demonstrate avalanche effect
    modified_text = text + "!"  # small change in input
    modified_digest = compute_sha1(modified_text)
    print("\nModified Text :", modified_text)
    print("Modified Digest:", modified_digest)

    # Show difference
    if digest != modified_digest:
        print("\nObservation: Even a small change in input drastically changes the SHA-1 hash value.")

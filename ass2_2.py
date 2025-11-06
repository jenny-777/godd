def create_order(key):
    order = sorted(list(key))
    return [order.index(k) + 1 for k in key]

def row_column_encrypt(plaintext, key):
    key_len = len(key)
    order = create_order(key)

    # Remove spaces and pad plaintext to fill matrix
    plaintext = plaintext.replace(" ", "")
    rows = len(plaintext) // key_len + (len(plaintext) % key_len != 0)
    matrix = [['X'] * key_len for _ in range(rows)]  # Padding with X

    # Fill matrix row-wise
    index = 0
    for r in range(rows):
        for c in range(key_len):
            if index < len(plaintext):
                matrix[r][c] = plaintext[index]
                index += 1

    # Read columns in order of key
    ciphertext = ""
    for num in range(1, key_len + 1):
        col = order.index(num)
        for r in range(rows):
            ciphertext += matrix[r][col]

    return ciphertext

def row_column_decrypt(ciphertext, key):
    key_len = len(key)
    order = create_order(key)

    rows = len(ciphertext) // key_len
    matrix = [[''] * key_len for _ in range(rows)]

    # Fill matrix column-wise by order
    index = 0
    for num in range(1, key_len + 1):
        col = order.index(num)
        for r in range(rows):
            matrix[r][col] = ciphertext[index]
            index += 1

    # Read matrix row-wise
    plaintext = ""
    for r in range(rows):
        for c in range(key_len):
            plaintext += matrix[r][c]

    return plaintext.rstrip('X')

# Example:
plaintext = "nothing but this"
key = "ZEBRA"

ciphertext = row_column_encrypt(plaintext, key)
print ("Encrypted:", ciphertext)

decrypted = row_column_decrypt (ciphertext, key)
print("Decrypted:", decrypted)

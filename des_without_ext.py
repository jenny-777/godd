#!/usr/bin/env python3
"""
Pure-Python DES implementation (ECB mode) with PKCS#7 padding.
No external libraries required.
"""

from typing import List

# --- DES tables (standard) ---
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9,  1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9,  49, 17, 57, 25
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10,11,12,13,
    12,13,14,15,16,17,
    16,17,18,19,20,21,
    20,21,22,23,24,25,
    24,25,26,27,28,29,
    28,29,30,31,32,1
]

S_BOXES = [
    # S1
    [
        [14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
        [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
        [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
        [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13],
    ],
    # S2
    [
        [15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
        [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
        [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
        [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9],
    ],
    # S3
    [
        [10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
        [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
        [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
        [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12],
    ],
    # S4
    [
        [7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
        [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
        [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
        [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14],
    ],
    # S5
    [
        [2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
        [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
        [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
        [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3],
    ],
    # S6
    [
        [12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
        [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
        [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
        [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13],
    ],
    # S7
    [
        [4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
        [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
        [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
        [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12],
    ],
    # S8
    [
        [13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
        [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
        [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
        [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11],
    ]
]

P = [
    16,7,20,21,29,12,28,17,
    1,15,23,26,5,18,31,10,
    2,8,24,14,32,27,3,9,
    19,13,30,6,22,11,4,25
]

PC1 = [
    57,49,41,33,25,17,9,
    1,58,50,42,34,26,18,
    10,2,59,51,43,35,27,
    19,11,3,60,52,44,36,
    63,55,47,39,31,23,15,
    7,62,54,46,38,30,22,
    14,6,61,53,45,37,29,
    21,13,5,28,20,12,4
]

PC2 = [
    14,17,11,24,1,5,
    3,28,15,6,21,10,
    23,19,12,4,26,8,
    16,7,27,20,13,2,
    41,52,31,37,47,55,
    30,40,51,45,33,48,
    44,49,39,56,34,53,
    46,42,50,36,29,32
]

SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2,
          1, 2, 2, 2, 2, 2, 2, 1]


# --- Helper bit operations ---

def int_bits_len(x: int) -> int:
    return x.bit_length()

def permute(block: int, block_len: int, table: List[int]) -> int:
    """Permute bits of block (length block_len) according to table (1-based positions).
       Returns new int where bit 1 is MSB of block_len."""
    out = 0
    for pos in table:
        # take bit at position pos (1-based, MSB=1)
        bit_index = block_len - pos
        bit = (block >> bit_index) & 1
        out = (out << 1) | bit
    return out

def left_rotate(val: int, bits: int, width: int) -> int:
    """Left rotate 'val' of 'width' bits by 'bits' positions."""
    bits %= width
    return ((val << bits) & ((1 << width) - 1)) | (val >> (width - bits))

def split_bits(x: int, left_len: int, right_len: int):
    left = x >> right_len
    right = x & ((1 << right_len) - 1)
    return left, right


# --- Key schedule ---

def generate_subkeys(key64: int) -> List[int]:
    """Given 64-bit key (as int), generate 16 48-bit subkeys."""
    # apply PC-1 -> 56 bits
    key56 = permute(key64, 64, PC1)  # 56-bit
    # split to C and D, each 28 bits
    C = key56 >> 28
    D = key56 & ((1 << 28) - 1)
    subkeys = []
    for shift in SHIFTS:
        C = left_rotate(C, shift, 28)
        D = left_rotate(D, shift, 28)
        combined = (C << 28) | D  # 56 bits
        K = permute(combined, 56, PC2)  # 48-bit subkey
        subkeys.append(K)
    return subkeys


# --- The DES round function ---

def sbox_substitution(s_in: int) -> int:
    """s_in is 48-bit int; apply 8 S-boxes -> return 32-bit int."""
    out = 0
    for i in range(8):
        # take top 6 bits for this S-box (MSB-first)
        shift = (7 - i) * 6
        six = (s_in >> shift) & 0x3F  # 6 bits
        row = ((six & 0x20) >> 4) | (six & 0x01)  # bits 6 and 1 -> row (0..3)
        col = (six >> 1) & 0x0F  # middle 4 bits
        s_val = S_BOXES[i][row][col] & 0x0F
        out = (out << 4) | s_val
    return out

def feistel(R: int, subkey: int) -> int:
    """R is 32-bit, subkey is 48-bit. Returns 32-bit result."""
    # expand 32->48
    expanded = permute(R, 32, E)
    x = expanded ^ subkey
    s_out = sbox_substitution(x)  # 32-bit
    p_out = permute(s_out, 32, P)
    return p_out


# --- Encrypt / Decrypt single 64-bit block ---

def des_encrypt_block(block64: int, subkeys: List[int]) -> int:
    """Encrypt 64-bit block with provided subkeys (list of 16, for encryption order)."""
    ip = permute(block64, 64, IP)
    L, R = split_bits(ip, 32, 32)
    for k in subkeys:
        L, R = R, L ^ feistel(R, k)
    # After 16 rounds swap L and R (they are currently R_last, L_last)
    preoutput = (R << 32) | L
    cipher = permute(preoutput, 64, FP)
    return cipher

def des_decrypt_block(block64: int, subkeys: List[int]) -> int:
    """Decrypt block: same as encrypt but subkeys reversed."""
    return des_encrypt_block(block64, list(reversed(subkeys)))


# --- Utilities for bytes/ints and padding ---

def bytes_to_int(b: bytes) -> int:
    return int.from_bytes(b, byteorder='big')

def int_to_bytes(i: int, length: int) -> bytes:
    return i.to_bytes(length, byteorder='big')

def pkcs7_pad(data: bytes, block_size: int = 8) -> bytes:
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len]) * pad_len

def pkcs7_unpad(data: bytes, block_size: int = 8) -> bytes:
    if not data or len(data) % block_size != 0:
        raise ValueError("Invalid padded data length")
    pad_len = data[-1]
    if pad_len < 1 or pad_len > block_size:
        raise ValueError("Invalid padding")
    if data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("Invalid padding bytes")
    return data[:-pad_len]


# --- Public API: encrypt/decrypt in ECB mode ---

def prepare_key(key_str: str) -> bytes:
    """Return exactly 8-byte key. If shorter -> pad with ASCII '0', if longer -> truncate."""
    k = key_str.encode('utf-8')
    if len(k) < 8:
        k = k.ljust(8, b'0')
    elif len(k) > 8:
        k = k[:8]
    return k

def des_encrypt_ecb(plaintext: bytes, key8: bytes) -> bytes:
    """ECB encryption with PKCS#7 padding. Returns ciphertext bytes."""
    if len(key8) != 8:
        raise ValueError("Key must be 8 bytes long")
    key64 = bytes_to_int(key8)
    subkeys = generate_subkeys(key64)
    padded = pkcs7_pad(plaintext, 8)
    out = bytearray()
    for i in range(0, len(padded), 8):
        block = padded[i:i+8]
        block_int = bytes_to_int(block)
        enc_int = des_encrypt_block(block_int, subkeys)
        out += int_to_bytes(enc_int, 8)
    return bytes(out)

def des_decrypt_ecb(ciphertext: bytes, key8: bytes) -> bytes:
    """ECB decryption with PKCS#7 unpadding. Returns plaintext bytes."""
    if len(key8) != 8:
        raise ValueError("Key must be 8 bytes long")
    if len(ciphertext) % 8 != 0:
        raise ValueError("Ciphertext length must be multiple of 8")
    key64 = bytes_to_int(key8)
    subkeys = generate_subkeys(key64)
    out = bytearray()
    for i in range(0, len(ciphertext), 8):
        block = ciphertext[i:i+8]
        block_int = bytes_to_int(block)
        dec_int = des_decrypt_block(block_int, subkeys)
        out += int_to_bytes(dec_int, 8)
    return pkcs7_unpad(bytes(out), 8)


# --- Example usage (interactive) ---

def main():
    try:
        plaintext = input("Enter plaintext: ")
        key_str = input("Enter 8-character key: ")
        key = prepare_key(key_str)
        ciphertext = des_encrypt_ecb(plaintext.encode('utf-8'), key)
        print("Ciphertext (hex):", ciphertext.hex())
        decrypted = des_decrypt_ecb(ciphertext, key).decode('utf-8', errors='replace')
        print("Decrypted plaintext:", decrypted)
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()

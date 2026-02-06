"""
ROT13 Cipher Implementation
"""

def encrypt(plaintext):
    """
    Rotates text by 13 positions.
    Applying it twice decrypts the text.
    """
    result = []
    for char in plaintext:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - ord('a') + 13) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            result.append(chr((ord(char) - ord('A') + 13) % 26 + ord('A')))
        else:
            result.append(char)
    return "".join(result)

def decrypt(ciphertext):
    """
    ROT13 is its own inverse.
    """
    return encrypt(ciphertext)

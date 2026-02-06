"""
Caesar cipher implementation
Educational implementation for CRYPTEXA
"""

def encrypt(plaintext, shift):
    """
    Encrypt plaintext using Caesar cipher
    
    Args:
        plaintext (str): Text to encrypt
        shift (int): Shift value (0-25)
    
    Returns:
        str: Encrypted ciphertext
    
    Raises:
        ValueError: If shift is not in range 0-25
    """
    # Validate shift value
    if not isinstance(shift, int) or shift < 0 or shift > 25:
        raise ValueError("Shift must be an integer between 0 and 25")
    
    ciphertext = []
    
    for char in plaintext:
        if char.isupper():
            # Encrypt uppercase letters
            shifted = (ord(char) - ord('A') + shift) % 26
            ciphertext.append(chr(shifted + ord('A')))
        elif char.islower():
            # Encrypt lowercase letters
            shifted = (ord(char) - ord('a') + shift) % 26
            ciphertext.append(chr(shifted + ord('a')))
        else:
            # Preserve non-alphabetic characters
            ciphertext.append(char)
    
    return ''.join(ciphertext)


def decrypt(ciphertext, shift):
    """
    Decrypt ciphertext using Caesar cipher
    
    Args:
        ciphertext (str): Text to decrypt
        shift (int): Shift value (0-25)
    
    Returns:
        str: Decrypted plaintext
    
    Raises:
        ValueError: If shift is not in range 0-25
    """
    # Decryption is encryption with negative shift
    if not isinstance(shift, int) or shift < 0 or shift > 25:
        raise ValueError("Shift must be an integer between 0 and 25")
    
    return encrypt(ciphertext, -shift)

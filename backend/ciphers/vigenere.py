"""
Vigenère Cipher Implementation
"""
import string

def encrypt(plaintext, key):
    """
    Encrypt plaintext using Vigenère Cipher
    
    Args:
        plaintext (str): Text to encrypt
        key (str): Keyword for encryption
        
    Returns:
        str: Encrypted ciphertext
    """
    if not key or not key.isalpha():
        raise ValueError("Key must contain only alphabetic characters")
        
    key = key.upper()
    key_length = len(key)
    key_as_int = [ord(i) for i in key]
    ciphertext = []
    
    key_index = 0
    for char in plaintext:
        if char.isalpha():
            shift = key_as_int[key_index % key_length] - ord('A')
            if char.isupper():
                ciphertext.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                ciphertext.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            key_index += 1
        else:
            ciphertext.append(char)
            
    return "".join(ciphertext)

def decrypt(ciphertext, key):
    """
    Decrypt ciphertext using Vigenère Cipher
    
    Args:
        ciphertext (str): Text to decrypt
        key (str): Keyword used for encryption
        
    Returns:
        str: Decrypted plaintext
    """
    if not key or not key.isalpha():
        raise ValueError("Key must contain only alphabetic characters")
        
    key = key.upper()
    key_length = len(key)
    key_as_int = [ord(i) for i in key]
    plaintext = []
    
    key_index = 0
    for char in ciphertext:
        if char.isalpha():
            shift = key_as_int[key_index % key_length] - ord('A')
            if char.isupper():
                plaintext.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
            else:
                plaintext.append(chr((ord(char) - ord('a') - shift) % 26 + ord('a')))
            key_index += 1
        else:
            plaintext.append(char)
            
    return "".join(plaintext)

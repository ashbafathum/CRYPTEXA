"""
Monoalphabetic Substitution Cipher Implementation
"""
import random
import string

def encrypt(plaintext, key):
    """
    Encrypt plaintext using Monoalphabetic Substitution
    
    Args:
        plaintext (str): Text to encrypt
        key (str): 26-letter substitution alphabet
        
    Returns:
        str: Encrypted ciphertext
    """
    if not _validate_key(key):
        raise ValueError("Key must be a permutation of 26 unique alphabetic characters")
    
    key = key.upper()
    alphabet = string.ascii_uppercase
    table = str.maketrans(alphabet + alphabet.lower(), key + key.lower())
    
    return plaintext.translate(table)

def decrypt(ciphertext, key):
    """
    Decrypt ciphertext using Monoalphabetic Substitution
    
    Args:
        ciphertext (str): Text to decrypt
        key (str): 26-letter substitution alphabet used for encryption
        
    Returns:
        str: Decrypted plaintext
    """
    if not _validate_key(key):
        raise ValueError("Key must be a permutation of 26 unique alphabetic characters")
        
    key = key.upper()
    alphabet = string.ascii_uppercase
    # Reverse translation: key -> alphabet
    table = str.maketrans(key + key.lower(), alphabet + alphabet.lower())
    
    return ciphertext.translate(table)

def generate_key():
    """Generates a random 26-letter key"""
    alphabet = list(string.ascii_uppercase)
    random.shuffle(alphabet)
    return ''.join(alphabet)

def _validate_key(key):
    """Checks if key is a valid 26-letter permutation"""
    if not key or len(key) != 26:
        return False
    return sorted(list(set(key.upper()))) == list(string.ascii_uppercase)

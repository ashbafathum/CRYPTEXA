"""
Keyspace estimator for CRYPTEXA
Estimates the size of the key space for different ciphers
"""

def estimate_keyspace(cipher_name):
    """
    Estimate keyspace size for a given cipher
    
    Args:
        cipher_name (str): Name of the cipher
    
    Returns:
        int: Number of possible keys
    """
    keyspace_map = {
        'caesar': 25,  # 25 non-trivial shifts (excluding 0)
        'rot13': 1,    # Fixed rotation
        'vigenere': None,  # Depends on key length
        'playfair': None,  # Very large
        'monoalphabetic': 403291461126605635584000000,  # 26!
        'rail_fence': None  # Depends on number of rails
    }
    
    cipher_key = cipher_name.lower().replace('-', '_').replace(' ', '_')
    return keyspace_map.get(cipher_key, None)


def get_keyspace_description(cipher_name):
    """
    Get human-readable description of keyspace
    
    Args:
        cipher_name (str): Name of the cipher
    
    Returns:
        str: Description of keyspace
    """
    keyspace = estimate_keyspace(cipher_name)
    
    if keyspace is None:
        return "Variable keyspace (depends on parameters)"
    elif keyspace == 1:
        return "1 key (fixed cipher)"
    elif keyspace < 100:
        return f"{keyspace} possible keys (very small keyspace)"
    elif keyspace < 1000000:
        return f"{keyspace:,} possible keys (small keyspace)"
    else:
        return f"{keyspace:,} possible keys (large keyspace)"

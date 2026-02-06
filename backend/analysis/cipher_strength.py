"""
Cipher strength evaluation module for CRYPTEXA
Evaluates overall cipher strength and attack feasibility
(Renamed from strength_evaluator.py for clarity)
"""

from backend.analysis.keyspace_estimator import estimate_keyspace, get_keyspace_description
from backend.analysis.entropy_calculator import calculate_letter_entropy


def evaluate_strength(cipher_name, ciphertext=None):
    """
    Evaluate overall cipher strength
    
    Args:
        cipher_name (str): Name of the cipher
        ciphertext (str, optional): Ciphertext to analyze
    
    Returns:
        dict: Strength evaluation with attack feasibility
    """
    keyspace = estimate_keyspace(cipher_name)
    keyspace_desc = get_keyspace_description(cipher_name)
    
    # Determine attack feasibility
    attack_feasibility = get_attack_feasibility(cipher_name, keyspace)
    
    result = {
        'cipher': cipher_name,
        'keyspace': keyspace,
        'keyspace_description': keyspace_desc,
        'attack_feasibility': attack_feasibility,
        'strength_rating': get_strength_rating(keyspace)
    }
    
    # Add entropy if ciphertext provided
    if ciphertext:
        entropy = calculate_letter_entropy(ciphertext)
        result['entropy'] = round(entropy, 2)
    
    return result


def get_attack_feasibility(cipher_name, keyspace):
    """
    Get attack feasibility description
    
    Args:
        cipher_name (str): Name of the cipher
        keyspace (int): Size of keyspace
    
    Returns:
        str: Attack feasibility description
    """
    cipher_lower = cipher_name.lower()
    
    if cipher_lower == 'caesar':
        return "Highly vulnerable to brute-force attack. All 25 keys can be tested in seconds. Frequency analysis also effective."
    elif cipher_lower == 'rot13':
        return "No security - fixed rotation of 13. Trivially reversible."
    elif keyspace and keyspace < 100:
        return f"Vulnerable to brute-force attack ({keyspace} keys can be tested quickly)."
    elif keyspace and keyspace < 1000000:
        return f"Susceptible to brute-force with moderate computing power ({keyspace:,} keys)."
    else:
        return "Large keyspace makes brute-force impractical, but other attacks may be possible."


def get_strength_rating(keyspace):
    """
    Get strength rating (1-5 scale)
    
    Args:
        keyspace (int): Size of keyspace
    
    Returns:
        int: Strength rating (1=very weak, 5=very strong)
    """
    if keyspace is None:
        return 3  # Variable
    elif keyspace < 100:
        return 1  # Very weak
    elif keyspace < 10000:
        return 2  # Weak
    elif keyspace < 1000000:
        return 3  # Moderate
    elif keyspace < 1000000000:
        return 4  # Strong
    else:
        return 5  # Very strong


def compare_ciphers(cipher_list):
    """
    Compare strength of multiple ciphers
    
    Args:
        cipher_list (list): List of cipher names
    
    Returns:
        list: List of strength evaluations, sorted by strength
    """
    evaluations = [evaluate_strength(cipher) for cipher in cipher_list]
    return sorted(evaluations, key=lambda x: x.get('keyspace', 0) or 0, reverse=True)

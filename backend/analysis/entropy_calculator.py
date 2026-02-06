"""
Shannon entropy calculator for CRYPTEXA
Measures randomness/information content in text
"""

import math
from collections import Counter


def calculate_entropy(text):
    """
    Calculate Shannon entropy of text
    
    Args:
        text (str): Text to analyze
    
    Returns:
        float: Entropy in bits per character
    """
    if not text:
        return 0.0
    
    # Count character frequencies
    char_counts = Counter(text)
    text_length = len(text)
    
    # Calculate entropy: H = -Σ(p(x) * log2(p(x)))
    entropy = 0.0
    for count in char_counts.values():
        probability = count / text_length
        if probability > 0:
            entropy -= probability * math.log2(probability)
    
    return entropy


def calculate_letter_entropy(text):
    """
    Calculate entropy considering only letters (case-insensitive)
    
    Args:
        text (str): Text to analyze
    
    Returns:
        float: Entropy in bits per letter
    """
    # Extract only letters
    letters = ''.join(char.upper() for char in text if char.isalpha())
    
    if not letters:
        return 0.0
    
    return calculate_entropy(letters)

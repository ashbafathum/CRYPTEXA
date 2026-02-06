"""
Frequency analysis module for CRYPTEXA
Analyzes letter frequency distribution in text
"""

def analyze_frequency(text):
    """
    Analyze letter frequency in text
    
    Args:
        text (str): Text to analyze
    
    Returns:
        dict: Dictionary with letter counts (A-Z)
    """
    # Initialize frequency dictionary for A-Z
    frequency = {chr(i): 0 for i in range(ord('A'), ord('Z') + 1)}
    
    # Count letters (case-insensitive)
    for char in text.upper():
        if char.isalpha():
            frequency[char] += 1
    
    return frequency


def calculate_chi_squared(text):
    """
    Calculate chi-squared statistic for English text
    
    Args:
        text (str): Text to analyze
    
    Returns:
        float: Chi-squared statistic
    """
    # English letter frequencies (approximate)
    english_freq = {
        'A': 8.2, 'B': 1.5, 'C': 2.8, 'D': 4.3, 'E': 12.7, 'F': 2.2,
        'G': 2.0, 'H': 6.1, 'I': 7.0, 'J': 0.15, 'K': 0.77, 'L': 4.0,
        'M': 2.4, 'N': 6.7, 'O': 7.5, 'P': 1.9, 'Q': 0.095, 'R': 6.0,
        'S': 6.3, 'T': 9.1, 'U': 2.8, 'V': 0.98, 'W': 2.4, 'X': 0.15,
        'Y': 2.0, 'Z': 0.074
    }
    
    observed = analyze_frequency(text)
    total = sum(observed.values())
    
    if total == 0:
        return 0.0
    
    chi_squared = 0.0
    for letter in observed:
        expected = (english_freq[letter] / 100) * total
        if expected > 0:
            chi_squared += ((observed[letter] - expected) ** 2) / expected
    
    return chi_squared

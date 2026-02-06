"""
Rail Fence Cipher Implementation
"""

def encrypt(plaintext, rails):
    """
    Encrypt plaintext using Rail Fence Cipher
    
    Args:
        plaintext (str): Text to encrypt
        rails (int): Number of rails
        
    Returns:
        str: Encrypted ciphertext
    """
    try:
        rails = int(rails)
    except ValueError:
        raise ValueError("Rails must be an integer")
        
    if rails < 2:
        return plaintext
        
    # Filter text to remove spaces/punctuation for cleaner output?
    # Requirement says "preserve non-alphabetic", but Rail Fence usually works on the full string or filters.
    # We will operate on the full string for consistency with "preserve characters" rule.
    
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for char in plaintext:
        fence[rail].append(char)
        rail += direction
        
        if rail == rails - 1 or rail == 0:
            direction = -direction
            
    return "".join(["".join(rail) for rail in fence])

def decrypt(ciphertext, rails):
    """
    Decrypt ciphertext using Rail Fence Cipher
    """
    try:
        rails = int(rails)
    except ValueError:
        raise ValueError("Rails must be an integer")

    if rails < 2:
        return ciphertext
        
    fence = [['\n' for _ in range(len(ciphertext))] for _ in range(rails)]
    direction = None
    row, col = 0, 0
    
    # Mark the diagonal spots with a placeholder
    for i in range(len(ciphertext)):
        if row == 0:
            direction = True
        if row == rails - 1:
            direction = False
            
        fence[row][col] = '*'
        col += 1
        
        if direction:
            row += 1
        else:
            row -= 1
            
    # Fill the fence with ciphertext characters
    index = 0
    for r in range(rails):
        for c in range(len(ciphertext)):
            if fence[r][c] == '*' and index < len(ciphertext):
                fence[r][c] = ciphertext[index]
                index += 1
                
    # Read off the zig-zag
    result = []
    row, col = 0, 0
    for i in range(len(ciphertext)):
        if row == 0:
            direction = True
        if row == rails - 1:
            direction = False
            
        if fence[row][col] != '\n':
            result.append(fence[row][col])
            col += 1
            
        if direction:
            row += 1
        else:
            row -= 1
            
    return "".join(result)

"""
Playfair Cipher Implementation
"""

def encrypt(plaintext, key):
    """
    Encrypt plaintext using Playfair Cipher
    """
    matrix = _create_matrix(key)
    digraphs = _prepare_text(plaintext)
    ciphertext = []
    
    for pair in digraphs:
        r1, c1 = _find_position(matrix, pair[0])
        r2, c2 = _find_position(matrix, pair[1])
        
        if r1 == r2: # Same row
            ciphertext.append(matrix[r1][(c1 + 1) % 5])
            ciphertext.append(matrix[r2][(c2 + 1) % 5])
        elif c1 == c2: # Same column
            ciphertext.append(matrix[(r1 + 1) % 5][c1])
            ciphertext.append(matrix[(r2 + 1) % 5][c2])
        else: # Rectangle
            ciphertext.append(matrix[r1][c2])
            ciphertext.append(matrix[r2][c1])
            
    return "".join(ciphertext)

def decrypt(ciphertext, key):
    """
    Decrypt ciphertext using Playfair Cipher
    """
    matrix = _create_matrix(key)
    # Ciphertext length should be even for Playfair
    # We process it as digraphs directly
    processed_cipher = "".join([c.upper() for c in ciphertext if c.isalpha()])
    digraphs = [processed_cipher[i:i+2] for i in range(0, len(processed_cipher), 2)]
    
    plaintext = []
    
    for pair in digraphs:
        if len(pair) != 2: break
        r1, c1 = _find_position(matrix, pair[0])
        r2, c2 = _find_position(matrix, pair[1])
        
        if r1 == r2: # Same row
            plaintext.append(matrix[r1][(c1 - 1) % 5])
            plaintext.append(matrix[r2][(c2 - 1) % 5])
        elif c1 == c2: # Same column
            plaintext.append(matrix[(r1 - 1) % 5][c1])
            plaintext.append(matrix[(r2 - 1) % 5][c2])
        else: # Rectangle
            plaintext.append(matrix[r1][c2])
            plaintext.append(matrix[r2][c1])
            
    return "".join(plaintext)

def _create_matrix(key):
    """Creates 5x5 key matrix (combining I/J)"""
    key = "".join([c.upper() for c in key if c.isalpha()])
    key = key.replace("J", "I")
    
    matrix = []
    seen = set()
    
    # Add key characters
    for char in key:
        if char not in seen:
            seen.add(char)
            matrix.append(char)
            
    # Add remaining alphabet
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in seen:
            matrix.append(char)
            
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def _find_position(matrix, char):
    """Finds row and column of a character"""
    if char == "J": char = "I"
    for r, row in enumerate(matrix):
        if char in row:
            return r, row.index(char)
    return -1, -1

def _prepare_text(text):
    """Prepares text for Playfair (digraphs, padding)"""
    text = "".join([c.upper() for c in text if c.isalpha()])
    text = text.replace("J", "I")
    
    digraphs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"
        
        if a == b:
            digraphs.append(a + "X")
            i += 1
        else:
            digraphs.append(a + b)
            i += 2
            
    if len(digraphs[-1]) == 1:
        digraphs[-1] += "X"
        
    return digraphs

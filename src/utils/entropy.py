
import re
import math
import string

def estimate_entropy(password):
    """To calculate the entropy of the generated password"""

    charset = 0
    n = len(password)

    if re.search(r"(?=.*[a-z])", password):
        charset += 26
    
    if re.search(r"(?=.*[A-Z])", password):
        charset += 26

    if re.search(r"(?=.*\d)", password):
        charset += 10

    if re.search(r"(?=.*[^a-zA-Z0-9])", password):
        charset += len(string.ascii_letters)

    if charset == 0:
        return 0

    entropy = n * math.log2(charset) #Entropy = Size * Log2(Sharset)

    return entropy

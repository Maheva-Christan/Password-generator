
import secrets
from src.utils import quit_program, clear_all
from src.constants import EQUIVALENCE, ADDITIONAL_CHARS


def generate_secret_sentence():
    """To generate a secure password from a sentence"""

    password = ""

    while True:
        sentence = input("--> ")

        if sentence.strip().upper() == "\\EXIT":
            quit_program()
        
        if sentence.strip().upper() == "\\RETURN":
            return "RETURN"
        
        if sentence.strip().upper() == "\\CLEAR":
            clear_all()
            continue

        else:
            break

    if len(sentence) < 8:
        diff = 8 - len(sentence)

        extension = "".join(secrets.choice(ADDITIONAL_CHARS) for _ in range(int((diff / 2) + 1)))

        sentence = extension + sentence + extension

    for letter in sentence:
        if letter.lower() in EQUIVALENCE:
            password += secrets.choice(EQUIVALENCE[letter.lower()])
            
        else:
            password += letter
    
    return password


import os
import secrets
from src.utils import quit_program

def generate_passphrase():
    """To generate a passphrase from a wordlist"""

    if not os.path.exists("data/passphrase_wordlist.txt"):
        print("\nThe file passphrase_wordlist.txt is missing, please add it to the program directory")
        quit_program()

    try:
        with open("data/passphrase_wordlist.txt", "r", encoding="utf-8") as file:
            list_passphare = file.read().splitlines()
    
    except UnicodeDecodeError:
        with open("data/passphrase_wordlist.txt", "r", encoding="latin-1") as file:
            list_passphare = file.read().splitlines()

    while True:
        try:
            word_number = int(input("[NUMBER]--> "))

            if word_number > 0:
                break
            else:
                print(f"Can't generate passphrase with {word_number} number of word")
        
        except ValueError:
            print("Wrong entry, try again")

    s_passphrase = set()
    for _ in range(word_number):
        s_passphrase.add(secrets.choice(list_passphare))
    
    while len(s_passphrase) < word_number:
        diff = word_number - len(s_passphrase)
        for _ in range(diff):
            s_passphrase.add(secrets.choice(list_passphare))
        
        if len(s_passphrase) == word_number:
            break
    
    passphrase = "-".join(word.capitalize() for word in s_passphrase)

    return passphrase


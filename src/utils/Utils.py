
import sys
import os
import string

def quit_program():
    """to quit properly the program"""
    print("\nThanks for using this program")
    sys.exit()


def clear_all():
    """to clean the terminal"""
    os.system("cls" if os.name == "nt" else "clear")


def entry(possible_entry):
    """Ask the user for an input among allowed choices"""

    prompt = "/".join(possible_entry)

    choice = input("[" + prompt + "]--> ")

    while choice.strip().upper() not in possible_entry:
        print("Wrong entry, try again")
        choice = input("[" + prompt + "]--> ")
    
    return choice.strip().upper()

def exclude_ambiguous_chars():
    """To exclude ambigus characters"""
    
    print("\nWould you want to exclude ambiguous characters: | 1 i l 0 O o")
    choice = entry(["Y", "N"])

    if choice == "Y":

        letters = ""
        digits = ""
        punctuation = ""
        
        lett = string.ascii_letters
        dig = string.digits
        punc = string.punctuation

        to_exlude = ["|", "i", "l", "0", "O", "o"]

        for ch in lett:
            if ch not in to_exlude:
                letters += ch
        
        for ch in dig:
            if ch not in to_exlude:
                digits += ch
        
        for ch in punc:
            if ch not in to_exlude:
                punctuation += ch
        
        characters = [letters, digits, punctuation]
    
    else:
        characters = [string.ascii_letters, string.digits, string.punctuation]
    
    return characters


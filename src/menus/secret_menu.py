
from src.generators import generate_secret_sentence
from src.utils import estimate_entropy

def secret_sentence_menu(history):
    """To generate a password from a secret sentence"""

    print("\nEnter the sentence for the password")
    print("Type \\exit : to quit , \\return : to return to the main menu , \\clear : to clean the terminal")

    while True:
        password = generate_secret_sentence()

        if password == "RETURN":
            return

        history.append(f"Secret Sentence  :  {password}")
        print(f"\nPassword: {password}")
        print(f"Entropy: {estimate_entropy(password)}")

        print()

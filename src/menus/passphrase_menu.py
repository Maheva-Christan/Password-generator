
from src.generators import generate_passphrase
from src.utils import clear_all, quit_program, entry, estimate_entropy

def manage_passphrase_menu(history):
    """To generate a passphrase from a wordlist"""

    print("\nEnter the number of words that will be present in passphrase")

    while True:
        passphrase = generate_passphrase()
        history.append(f"Passphrase       :  {passphrase}")
        print(f"\nPassword: {passphrase}")
        print(f"Entropy: {estimate_entropy(passphrase)}")

        while True:
            print("\nWould your want to continue to generate or stop now[Y:continue/N:stop/C:clear the terminal/R:Return to main menu]")
            again = entry(["Y", "N", "C", "R"])

            if again == "Y":
                break

            elif again == "R":
                return
            
            elif again == "C":
                clear_all()
                        
            else:
                quit_program()

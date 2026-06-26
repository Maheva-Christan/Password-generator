
from src.utils import entry, clear_all, quit_program, exclude_ambiguous_chars
from src.generators import generation_completly_random, generate_model_random

def random_password_menu(history):
    """To generate a random password"""

    print("\nDo you want to specify a model or let the generation completly randomness")
    print("1) Specify a model")
    print("2) Let the generation completly randomness")
    print("3) Exit")

    is_random = entry(["1", "2", "3"])

    characters = exclude_ambiguous_chars()

    if is_random == "2":
        print("\nHow many password do you want to generate[default:1]")

        while True:
            r_history = generation_completly_random(characters)

            for psswd in r_history:
                history.append(f"Random password  :  {psswd}")
                    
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
            
    elif is_random == "3":
        quit_program()
            
    elif is_random == "1":
        print("\nPlease enter here a model or let it empty for a random output")
        print("L:Letters")
        print("D:Digits")
        print("S:Symbols")
        print("Example:LLLSDDSL  ==> mXr$64#P")

        while True:
            r_history = generate_model_random(characters)

            for psswd in r_history:
                history.append(f"Random password  :  {psswd}")
            
            while True:
                print("\nWould your want to continue to generate or stop now[Y:continue/N:stop/C:clear/R:Return to main menu]")
                again = entry(["Y", "N", "C", "R"])

                if again == "Y":
                    break

                elif again == "R":
                    return

                elif again == "C":
                    clear_all()
                        
                else:
                    quit_program()

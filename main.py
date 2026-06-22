
import string
import sys
import secrets

def entry(possible_entry):
    """Ask the user for an input among allowed choices"""
    prompt = "/".join(possible_entry)

    choice = input("[" + prompt + "]--> ")

    while choice.strip().upper() not in possible_entry:
        print("Wrong entry, try again")
        choice = input("[" + prompt + "]--> ")
    
    return choice.strip().upper()


def generate_random_password(characters, size):
    """To generate random password from given characters"""
    password = "".join(secrets.choice(characters) for _ in range(size))
    
    return password


def generate_secret_sentence():
    """To generate a secure password from a sentence"""
    sentence = input("--> ")

    equivalence = {
                    "a":["4", "@", "A"], "b":["B", "8", "b"], "c":["(","[", "{", "C"], "d":[")", "]", "}", "D"],
                    "e": ["e", "3", "E"], "f":["f", "F"], "g":["9", "g", "G"], "h":["h", "H"], "i":["1", "i", "I"],
                    "j":["j", "J", "7"], "k":["k", "K"], "l":["l", "L", "|"],"m":["m", "M"], "n":["#", "n", "N"],
                    "o":["o", "0", "O"], "p":["p", "P"], "q":["Q", "q"], "r":["R", "r", "2"], "s":["5", "$", "S"],
                    "t":["T", "t", "7"], "u":["u", "U"], "v":["v", "V"], "w":["w", "W"], "x":["x", "X"], "y":["Y", "y"],
                    "z":["z", "Z"], " ":[".", ";", "-", "_", "*"]
                    }
    
    password = ""

    additional = "vsA#I80Xxo-&+=!%/\\"

    if sentence.strip().upper() == "\\EXIT":
        quit_program()

    if len(sentence) < 8:
        diff = 8 - len(password)

        extension = "".join(secrets.choice(additional) for _ in range(int((diff / 2) + 1)))

        sentence = extension + sentence + extension

    for letter in sentence:
        if letter.lower() in equivalence:
            password += secrets.choice(equivalence[letter.lower()])
            
        else:
            password += letter
    
    return password


def choose_type_characters():
    
    characters = ""
    print("\n=================================")
    print("Now, it's time to choose the characters presents in the password")
    print("Would you want to add letters into the password [Y/N]")
    
    choice = entry(["Y", "N"])
    
    if choice == "Y":
        characters += string.ascii_letters

    print("\nWould you want to add digits into the password [Y/N]")

    choice = entry(["Y", "N"])
    
    if choice == "Y":
        characters += string.digits
    
    print("\nWould you want to add punctuation into the password [Y/N]")

    choice = entry(["Y", "N"])
    
    if choice == "Y":
        characters += string.punctuation

    if characters == "":
        print("There is no characters in the password, quitting...")
        quit_program()   

    return characters


def quit_program():
    """to quit properly the program"""
    print("Thanks for using this program")
    sys.exit()


if __name__ == "__main__":
    print("WELCOME! This program generate a secure password of your choice\n")

    try:
        print("Which type of password would you want")
        print("1) Random password")
        print("2) A secret sentence")
        print("3) Exit")

        choice = entry(["1", "2", "3"])
        
        if choice == "3":
            quit_program()
        
        elif choice == "1":
            characters = choose_type_characters()

            print("\n=================================")
            print("Would you want to precise the size of the password[Y/N]:")
            ask_size = entry(["Y", "N"])

            if ask_size == "Y":
                while True:
                    try:
                        size = int(input("[size]--> "))

                        if size > 0:
                            break
                        
                        elif size <= 0:
                            print("Can't generate password with this size")
                    
                    except ValueError:
                        print("Wrong Entry")
        elif choice == "2":
            print("\nEnter the sentence for the password")

        while True:
            if choice == "1":
                if ask_size == "N":
                    min_size = 8
                    max_size = 15
                    size = secrets.randbelow(max_size - min_size + 1) + min_size

                password = generate_random_password(characters, size)

                print(f"\npassword: {password}")
                
                print("\nWould your want to continue to generate or stop now[Y:continue/N:stop]")
                again = entry(["Y", "N"])

                if again == "Y":
                    continue
                
                else:
                    quit_program()
                
            elif choice == "2":
                password = generate_secret_sentence()
                print(f"\npassword: {password}")
                print()
    
    except KeyboardInterrupt:
        quit_program()
    
    except Exception as e:
        print("\nAn error occured: ", e)

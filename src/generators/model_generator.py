
import re
import secrets
from src.utils import estimate_entropy

def generate_model_random(characters):
    """To generate a password from a model"""

    model = input("[Model]--> ")

    while True:
        if re.match(r"^[ldsLDS]+$", model):
            break
        
        elif model.strip() == "":
            break

        else:
            invalid = ", ".join(re.findall(r"[^ldsLDS]", model))
            print(f"This model contains invalid character(s): {invalid}. Please reenter the full correct model")

        model = input("--> ")
                

    def generate_the_password(model):

        if model.strip() == "":
            min_size = 8
            max_size = 15
            size = secrets.randbelow(max_size - min_size + 1) + min_size

            all_characters = characters[0] + characters[1] + characters[2]

            password = "".join(secrets.choice(all_characters) for _ in range(size))

        else:
            password = ""

            for character in model:
                if character.strip().upper() == "L":
                    password += secrets.choice(characters[0])
                
                elif character.strip().upper() == "D":
                    password += secrets.choice(characters[1])
                
                elif character.strip().upper() == "S":
                    password += secrets.choice(characters[2])
        
        return password
    
    print("\nHow many password do you want to generate[default:1]")

    while True:
        try:
            number = input("[Number]--> ")

            if number.strip() == "":
                number = 1
            
            else:
                number = int(number)

            if number <= 0:
                print(f"Can't generate {number} password")        
                continue

            else:
                break
        
        except ValueError:
            print("Entry contains wrong character")

    r_history = []
    i = 0
    while i < number:
        password = generate_the_password(model)

        r_history.append(password)
        print(f"\nPassword {i + 1}: {password}")
        print(f"Entropy: {estimate_entropy(password)}")

        i += 1

    return r_history


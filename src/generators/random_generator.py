
import secrets
from src.utils import estimate_entropy

def generation_completly_random(characters):
    """To generate a password completly random"""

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
        min_size = 8
        max_size = 15

        size = secrets.randbelow(max_size - min_size + 1) + min_size

        all_characters = characters[0] + characters[1] + characters[2]

        password = "".join(secrets.choice(all_characters) for _ in range(size))

        r_history.append(password)
        print(f"\nPassword {i + 1}: {password}")
        print(f"Entropy: {estimate_entropy(password)}")

        i += 1

    return r_history

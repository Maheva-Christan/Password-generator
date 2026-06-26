
import os
import time
from .Utils import entry

def save_file(history):

    file_name = time.strftime("Backup_%Y-%m-%d_%H-%M-%S.txt")

    path = "Backup/" + file_name

    print()
    if not os.path.exists("Backup"):
        print("The directory 'Backup' is missing in the current folder, it will be created")
        os.mkdir("Backup")

    with open(path, "w", encoding="utf-8") as file:
        for line in history:
            file.write(f"- {line}\n")
    
    print(f"File saved correctly on {path}")


def show_history(history):
    """To show the history of the current session"""

    if not history:
        print("\nThe history is yet empty for this session")

    else:
        print("\nThe history saved from this session:")
        for psswd in history:
            print(f"- {psswd}")

        print("\nDo you want to save the history in a text file")
        print("\nY:Yes, N:No, E:Clear the history")
        choice = entry(["Y", "N", "E"])

        if choice == "Y":
            save_file(history)
        
        elif choice == "E":
            history.clear()
            print("\nHistory cleared successfully")
        
        return

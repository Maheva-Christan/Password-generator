
from src.utils import entry, quit_program, clear_all, show_history
from src.menus import manage_passphrase_menu, random_password_menu, secret_sentence_menu

def main(history):
    """Main function of the program"""

    while True:
        print("\nWhich type of password would you want")
        print("1) Random password")
        print("2) A secret sentence")
        print("3) Passphrase")
        print("4) History")
        print("5) Clear the history")
        print("6) Clear the terminal")
        print("7) Exit")

        choice = entry(["1", "2", "3", "4", "5", "6", "7"])
            
        if choice == "7":
            quit_program()
        
        elif choice == "6":
            clear_all()
        
        elif choice == "5":
            history.clear()
            print("History cleared successfully")

        elif choice == "1":
            random_password_menu(history)

        elif choice == "2":
            secret_sentence_menu(history)
        
        elif choice == "4":
            show_history(history)
        
        elif choice == "3":
            manage_passphrase_menu(history)


if __name__ == "__main__":

    history = []

    print("WELCOME! This program generate a secure password of your choice")

    try:
        main(history)
    
    except KeyboardInterrupt:
        quit_program()
    
    except Exception as e:
        print("\nAn error occured: ", e)
        quit_program()

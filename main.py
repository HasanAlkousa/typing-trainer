"""
Main file for the programm
"""
import typing1
def main():
    """
    Main function to manage the user selections.
    """
    stop = False
    while not stop:
        print("1) Train easy ")
        print("2) Train medium ")
        print("3) Train hard ")
        print("4) See Highscore ")
        print("q) To quit ")
        choice = input("--> ")

        if choice == "q":
            print("Bye, bye - and welcome back anytime!")
            stop = True

        elif choice == "1":
            current_file = 'easy.txt'
            typing1.compare_string(current_file, "easy")

        elif choice == "2":
            current_file = 'medium.txt'
            typing1.compare_string(current_file, "medium")

        elif choice == "3":
            current_file = 'hard.txt'
            typing1.compare_string(current_file, "hard")
            
        elif choice == "4":
            typing1.show_highscores()

        else:
            print("That is not a valid choice. You can only choose from the menu.")
            
        if not stop:
            input("\nPress enter to continue...")

if __name__ == "__main__":
    main()

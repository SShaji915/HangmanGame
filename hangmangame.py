
#hangman game
import random

#possible words a user can guess, the program randomly chooses them
allwords = ("children", "extracurricular", "pineapple", "coconut", "quick", "waltz", "track")

#the drawings which occur after each incorrect guess
losing_art = {0: ("     ",
                  "     ",
                  "     "), 
            1: ("  🤗 ",
                "     ",
                "     "), 
            2: ("  🤗 ",
                "   | ",
                "     "), 
            3: ("  🤗  ",
                "💪|   ",
                "     "), 
            4: ("  🤗  ",
                "💪| 💪",
                "      "), 
            5: ("  🤗  ",
                "💪| 💪",
                "  🦵   "), 
            6: ("  🤗  ",
                "💪| 💪 ",
                "  🦵🦵 ")}

#for each incorrect guess, the program will iterate and print each key in losing_art

def show_picture(incorrect_guess):
    for line in losing_art[incorrect_guess]:
        print(line)

#this function gives the user a hint, showing the spaces of the word and whether a guess was correct, if the guess is correct it will show up as well
def show_letters(letters_dashes):
    print(" ".join(letters_dashes))
def show_finalkey(correct_answer):
    print(" ".join(correct_answer))
 
#this is the main program that keeps the variables and counters organized, it contains the answer, guessed letters, and calls the other functions we defined before 

#this function also includes cases such as guessing an incorrect letter, guessing a correct letter, invalid inputs and winning and losing.
def program():
    correct_answer = random.choice(allwords).upper()
    letterhint = ["_"] * len(correct_answer)
    wrongguesses = 0
    guessedletters = set()
    
    program_running = True
    print("Ready to play hangman?")

    while program_running:
        guess = input("Enter a letter.").upper()

        if len(guess) != 1:
            print("Enter only a single letter.")
            continue

        if guess in guessedletters:
            print(f"You already guessed {guess}.")
            continue 
        else:
            guessedletters.add(guess)
            
        if guess in correct_answer:
            for n in range(len(correct_answer)):
                if correct_answer[n] == guess:
                    letterhint[n] = guess
        else:
            wrongguesses = wrongguesses + 1
        
        show_picture(wrongguesses)
        show_letters(letterhint)

        if "_" not in letterhint:
            show_finalkey(correct_answer)
            print("Yay! You won!")
            program_running = False

        if wrongguesses >= len(losing_art) - 1:
            show_picture(wrongguesses)
            show_finalkey(correct_answer)
            print("You lost! Play again!")
            program_running = False
        
if __name__ == "__main__":
    program()
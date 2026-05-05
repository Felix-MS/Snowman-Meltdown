import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def display_game_state(mistakes, secret_word, guessed_letters):
    """Shows the current stage and the secret word with underscores for unguessed letters."""
    print(STAGES[mistakes])
    
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("Word: " + display_word.strip())
    print(f"Mistakes: {mistakes}")

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1
    
    print("Welcome to Snowman Meltdown!")

    while mistakes < max_mistakes:
        display_game_state(mistakes, secret_word, guessed_letters)
        
        # Check if won
        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You saved the snowman!")
            return

        guess = input("Guess a letter: ").lower()
        
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.")
            continue
            
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'.")
            continue
            
        guessed_letters.append(guess)
        
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            mistakes += 1
            print(f"Sorry, '{guess}' is not in the word.")
            
    # Final state after loop
    display_game_state(mistakes, secret_word, guessed_letters)
    if all(letter in guessed_letters for letter in secret_word):
         print("Congratulations! You saved the snowman!")
    else:
        print("Oh no! The snowman has melted.")
        print(f"The word was: {secret_word}")

if __name__ == "__main__":
    play_game()

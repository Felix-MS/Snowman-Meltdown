import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def display_game_state(mistakes, secret_word, guessed_letters):
    """Shows the current stage and the secret word with underscores for unguessed letters."""
    print("\n" + "="*30)
    print(STAGES[mistakes])
    
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("Word: " + display_word.strip())
    print(f"Mistakes: {mistakes}/{len(STAGES)-1}")
    print("Guessed letters: " + ", ".join(guessed_letters))
    print("="*30 + "\n")

def play_game():
    while True:
        secret_word = get_random_word()
        guessed_letters = []
        mistakes = 0
        max_mistakes = len(STAGES) - 1
        
        print("\nWelcome to Snowman Meltdown!")

        while mistakes < max_mistakes:
            display_game_state(mistakes, secret_word, guessed_letters)
            
            # Check if won
            if all(letter in guessed_letters for letter in secret_word):
                print("Congratulations! You saved the snowman!")
                break

            guess = input("Guess a letter: ").lower().strip()
            
            if not guess.isalpha() or len(guess) != 1:
                print("Invalid input. Please enter a single alphabetical letter.")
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
                
        if mistakes >= max_mistakes:
            display_game_state(mistakes, secret_word, guessed_letters)
            print("Oh no! The snowman has melted.")
            print(f"The word was: {secret_word}")
        
        replay = input("\nWould you like to play again? (y/n): ").lower().strip()
        if replay != 'y':
            print("Thanks for playing Snowman Meltdown! Goodbye.")
            break

if __name__ == "__main__":
    play_game()

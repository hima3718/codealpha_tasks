import random

def hangman_game():
    """
    This function runs a simple text-based Hangman game.
    """
    # --- 1. Game Setup ---
    # A small, predefined list of words.
    words = ["python", "java", "swift", "kotlin", "ruby"]
    
    # Randomly select a word from the list for the player to guess.
    secret_word = random.choice(words)
    
    # Initialize game state variables.
    guesses_left = 6
    guessed_letters = [] # A list to store the letters the user has guessed.
    
    # Create a list of underscores to represent the hidden word.
    display_word = ["_"] * len(secret_word)
    
    print("--- Welcome to Hangman! ---")
    print("I'm thinking of a word. Can you guess it?")
    
    # --- 2. Main Game Loop ---
    # The loop continues as long as the player has guesses left and hasn't won.
    while guesses_left > 0:
        # Display the current state of the game.
        print("\n" + "="*30)
        print(f"Word: {' '.join(display_word)}")
        print(f"You have {guesses_left} incorrect guesses left.")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        # --- 3. Player Input ---
        guess = input("Guess a letter: ").lower()
        
        # --- 4. Input Validation & Processing ---
        # Check if the input is a single letter and hasn't been guessed before.
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You've already tried that letter. Guess another one!")
            continue
            
        # Add the new guess to our list of guessed letters.
        guessed_letters.append(guess)
        
        # --- 5. Check the Guess ---
        if guess in secret_word:
            print(f"✅ Good guess! '{guess}' is in the word.")
            # Update the display_word to show the correctly guessed letter.
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    display_word[i] = guess
        else:
            print(f"❌ Sorry, '{guess}' is not in the word.")
            # Decrement the number of guesses left for an incorrect guess.
            guesses_left -= 1
            
        # --- 6. Win Condition Check ---
        # If there are no more underscores, the player has guessed all the letters.
        if "_" not in display_word:
            print("\n" + "="*30)
            print(f"🎉 Congratulations! You guessed the word: '{secret_word}'")
            return # Exit the function, ending the game.

    # --- 7. Loss Condition ---
    # This code runs only if the while loop finishes (i.e., guesses_left reaches 0).
    print("\n" + "="*30)
    print("☠️ Game Over! You ran out of guesses.")
    print(f"The secret word was: '{secret_word}'")

# --- Start the game ---
if __name__ == "__main__":
    hangman_game()
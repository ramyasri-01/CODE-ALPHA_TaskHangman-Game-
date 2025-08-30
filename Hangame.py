import random  # Step 1: Import the random module
# Step 2: Create a list of 5 predefined words
word_list = ['vs code', 'pycharm', 'notepad++']

# Step 3: Randomly choose one word from the list
word_to_guess = random.choice(word_list)

# Step 4: Initialize game state
guessed_letters = []  # To store letters the player has guessed
incorrect_guesses = 0  # Count of wrong guesses
max_incorrect = 6  # Maximum allowed incorrect guesses

# Step 5: Create a hidden version of the word using underscores
display_word = ['_' for _ in word_to_guess]

# Step 6: Greet the player
print("🎮 Welcome to Hangman!")
print("Try to guess the word, one letter at a time.")
print(f"You have {max_incorrect} incorrect guesses allowed.\n")

# Step 7: Start the game loop
while incorrect_guesses < max_incorrect and '_' in display_word:
    print("Word: " + ' '.join(display_word))  # Show the current word with guessed letters
    print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
    
    guess = input("Enter a letter: ").lower()  # Step 8: Get user input and convert to lowercase

    # Step 9: Input validation
    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single alphabet letter.")
        continue

    # Step 10: Check if the letter was already guessed
    if guess in guessed_letters:
        print("🔁 You already guessed that letter.")
        continue

    # Step 11: Add guess to guessed letters
    guessed_letters.append(guess)

    # Step 12: Check if the guess is correct
    if guess in word_to_guess:
        print("✅ Good guess!")
        # Reveal the letter(s) in the word
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                display_word[i] = guess
    else:
        print("❌ Wrong guess.")
        incorrect_guesses += 1

# Step 13: Game ends - show result
if '_' not in display_word:
    print("\n🎉 You won! The word was:", word_to_guess)
else:
    print("\n💀 You lost. The word was:", word_to_guess)

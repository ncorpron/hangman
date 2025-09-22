import random

word_list = ["aardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
print(f"The chosen word is {chosen_word}")

# Create a placeholder with the same number of blanks as the chosen_word
display = []
for _ in range(len(chosen_word)):
  display += "_"
print(display)

# Hangman ASCII art stages
stages = [
    """
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
      |
      |
      |
      |
========="""
]


game_over = False
lives = 6
guessed_letters = []  # Initialize the list to store guessed letters

while not game_over:
  guess = input("Guess a letter: ").lower()

  # Check if the guessed letter is already in the guessed_letters list
  if guess in guessed_letters:
    print(f"You've already guessed '{guess}'. Try another letter.")
    continue # Skip the rest of the loop and ask for a new guess

  # If the letter is not in guessed_letters, add it
  guessed_letters.append(guess)

  # Check if the guessed letter is in the chosen word and update the display
  if guess in chosen_word:
    for position in range(len(chosen_word)):
      letter = chosen_word[position]
      if letter == guess:
        display[position] = letter
  else:
    # Add this block to check if the guess is wrong and decrease lives
    lives -= 1
    print(f"Wrong guess. You have {lives} lives left.")
    if lives == 0:
      game_over = True
      print("You lose.")

  print(display)
  print(stages[lives]) # Display the Hangman stage based on lives

  # Check if the user has won
  if "_" not in display:
    game_over = True
    print("You win!")

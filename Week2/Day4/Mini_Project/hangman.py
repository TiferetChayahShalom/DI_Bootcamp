import random

# List of words
wordslist = [
	"correction", "childish", "beach", "python",
	"assertive", "interference", "complete",
	"share", "credit card", "rush", "south"
]

# Choose a random word
word = random.choice(wordslist)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
max_attempts = 6
wrong_attempts = 0

# Hangman drawing stages
hangman = [
	"""
	   -----
	   |   |
		   |
		   |
		   |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
		   |
		   |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
	   |   |
		   |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
	  /|   |
		   |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
	  /|\\  |
		   |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
	  /|\\  |
	  /    |
		   |
	=========
	""",
	"""
	   -----
	   |   |
	   O   |
	  /|\\  |
	  / \\  |
		   |
	=========
	"""
]

print("Welcome to Hangman!")

# Main game loop
while wrong_attempts < max_attempts:
	# Display hangman
	print(hangman[wrong_attempts])

	# Display hidden word
	hidden_word = ""
	for letter in word:
		if letter == " ":
			hidden_word += " "
		elif letter in guessed_letters:
			hidden_word += letter
		else:
			hidden_word += "*"

	print("Word:", hidden_word)
	print("Guessed letters:", guessed_letters)
	print("Attempts remaining:", max_attempts - wrong_attempts)

	# Check if player has won
	if "*" not in hidden_word:
		print("Congratulations! You guessed the word!")
		break

	# Ask player for a letter
	guess = input("Guess a letter: ").lower().strip()

	# Validate input
	if len(guess) != 1 or not guess.isalpha():
		print("Please enter one letter only.")
		continue

	# Check repeated guesses
	if guess in guessed_letters:
		print("You already guessed that letter. Try again!")
		continue

	guessed_letters.append(guess)

	# Check if letter is in the word
	if guess in word:
		print("Correct guess!")
	else:
		print("Wrong guess!")
		wrong_attempts += 1
else:
	print(hangman[wrong_attempts])
	print("Game over! You lost.")
	print("The correct word was:", word)

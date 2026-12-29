import random

games_won = 0
games_lost = 0

while True:
	computer_number = random.randint(1, 9)

	guess = input("Guess a number from 1 to 9, or type 'q' to quit: ")

	if guess.lower() == 'q':
		break

	if not guess.isdigit() or not 1 <= int(guess) <= 9:
		print("Please enter a number between 1 and 9.")
		continue

	guess = int(guess)

	if guess == computer_number:
		print("Winner!")
		games_won += 1
	else:
		print("Better luck next time!")
		print("The correct number was:", computer_number)
		games_lost += 1

print("\nGame Summary")
print("Games won:", games_won)
print("Games lost:", games_lost)

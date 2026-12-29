import random

# 1. Ask the user for input
user_string = input("Enter a string exactly 10 characters long: ")

# 2. Check the length
if len(user_string) < 10:
	print("String not long enough.")
elif len(user_string) > 10:
	print("String too long.")
else:
	print("Perfect string")

	# 3. Print the first and last characters
	print("First character:", user_string[0])
	print("Last character:", user_string[-1])

	# 4. Build the string character by character
	print("Building the string:")
	current_string = ""

	for character in user_string:
		current_string += character
		print(current_string)

	# 5. Bonus: Jumble the string
	characters = list(user_string)
	random.shuffle(characters)
	jumbled_string = "".join(characters)
	print("Jumbled string:", jumbled_string)

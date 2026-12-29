while True:
	name = input("Please enter your name: ").strip()

	letter_count = sum(character.isalpha() for character in name)

	if not name.isdigit() and letter_count >= 3:
		print("Thank you!")
		break
	else:
		print("Invalid name. Please enter at least 3 letters.")

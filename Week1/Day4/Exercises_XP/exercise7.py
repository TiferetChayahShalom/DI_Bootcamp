favorite_fruits = input(
	"Enter your favorite fruits separated by spaces: "
).lower().split()

fruit = input("Enter a fruit: ").strip().lower()

if fruit in favorite_fruits:
	print("You chose one of your favorite fruits! Enjoy!")
else:
	print("You chose a new fruit. I hope you enjoy it!")

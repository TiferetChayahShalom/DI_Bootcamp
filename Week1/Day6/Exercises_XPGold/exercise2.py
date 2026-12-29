birthdays = {
	"Alice": "1995/03/15",
	"John": "1990/07/22",
	"Maria": "1998/11/05",
	"David": "1987/01/30",
	"Sarah": "2000/09/12",
}

print("Welcome to the Birthday Look-up!")
print("You can look up the birthdays of the people in the list!")

print("\nPeople in the birthday dictionary:")

for name in birthdays:
	print(name)

person = input("\nEnter a person's name: ")

if person in birthdays:
	print(f"{person}'s birthday is {birthdays[person]}.")
else:
	print(f"Sorry, we don't have the birthday information for {person}.")
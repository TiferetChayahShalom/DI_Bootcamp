birthdays = {
	"Alice": "1995/03/15",
	"John": "1990/07/22",
	"Maria": "1998/11/05",
	"David": "1987/01/30",
	"Sarah": "2000/09/12"
}

print("Welcome to the Birthday Look-up!")

print("\nPeople currently in the dictionary:")

for name in birthdays:
	print(name)

new_name = input("\nEnter a person's name to add: ")
new_birthday = input("Enter their birthday (YYYY/MM/DD): ")

birthdays[new_name] = new_birthday

print("\nUpdated birthday list:")

for name in birthdays:
	print(name)

person = input("\nWhose birthday would you like to look up? ")

if person in birthdays:
	print(f"{person}'s birthday is {birthdays[person]}.")
else:
	print(f"Sorry, we don't have the birthday information for {person}.")

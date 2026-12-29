birthdays = {
	"Alice": "1995/03/15",
	"John": "1990/07/22",
	"Maria": "1998/11/05",
	"David": "1987/01/30",
	"Sarah": "2000/09/12",
}

print("Welcome to the Birthday Look-up!")
print("You can look up the birthdays of the people in the list!")

person = input("Enter a person's name: ")

birthday = birthdays[person]

print(f"{person}'s birthday is {birthday}.")

ages = []

number_of_people = int(input("How many family members need tickets? "))

total_cost = 0

for person in range(number_of_people):
	age = int(input(f"Enter age of person {person + 1}: "))
	ages.append(age)

	if age < 3:
		ticket_price = 0
	elif age <= 12:
		ticket_price = 10
	else:
		ticket_price = 15

	total_cost += ticket_price

print(f"Total ticket cost: ${total_cost:.2f}")

# Bonus: Restricted movie (ages 16–21)
attendees = []

for age in ages:
	if 16 <= age <= 21:
		attendees.append(age)

print("Allowed attendees:", attendees)

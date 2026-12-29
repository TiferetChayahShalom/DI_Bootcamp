family = {
	"rick": 43,
	"beth": 13,
	"morty": 5,
	"summer": 8,
}

total_cost = 0

for name, age in family.items():
	if age < 3:
		ticket_price = 0
	elif age <= 12:
		ticket_price = 10
	else:
		ticket_price = 15

	print(f"{name} pays ${ticket_price}")
	total_cost += ticket_price

print("Total cost: $", total_cost)

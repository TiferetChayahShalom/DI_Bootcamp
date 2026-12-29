toppings = []

base_price = 10
topping_price = 2.50

while True:
	topping = input("Enter a pizza topping (or 'quit' to finish): ").strip()

	if topping.lower() == "quit":
		break

	if topping:
		toppings.append(topping)
		print(f"Adding {topping} to your pizza.")

# Calculate total cost
total_cost = base_price + len(toppings) * topping_price

print("\nYour pizza toppings:", toppings)
print(f"Total cost: ${total_cost:.2f}")

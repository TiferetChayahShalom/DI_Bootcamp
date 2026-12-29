# Part 1: Print all items and prices

items = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3
}

print("Fruit Shop Prices:")

for fruit, price in items.items():
    print(f"The price of {fruit} is ${price}.")



# Part 2: Calculate the total value of all stock

items = {
    "banana": {"price": 4, "stock": 10},
    "apple": {"price": 2, "stock": 5},
    "orange": {"price": 1.5, "stock": 24},
    "pear": {"price": 3, "stock": 1}
}

total_cost = 0

for fruit, details in items.items():
    cost = details["price"] * details["stock"]
    total_cost += cost

    print(f"{fruit}: ${cost:.2f}")

print(f"\nTotal cost of all fruit in stock: ${total_cost:.2f}")


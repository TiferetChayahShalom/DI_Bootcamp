import random
from turtle import down

# Generate 20,000 random numbers
list_of_numbers = [random.randint(0, 10000) for _ in range(20000)]

target_number = 3728

# Step 1: Create a set for fast lookup
numbers_seen = set()
pairs_found = set()

# Step 2: Find pairs
for number in list_of_numbers:
    complement = target_number - number

    if complement in numbers_seen:
        pair = tuple(sorted((number, complement)))
        pairs_found.add(pair)

    numbers_seen.add(number)

# Step 3: Display the results
print(f"Target number: {target_number}")
print("Pairs found:")

if pairs_found:
    for first, second in sorted(pairs_found):
        print(f"{first} and {second} = {target_number}")
else:
    print("No pairs found.")
 # Create a tuple
numbers = (1, 2, 3, 4, 5)

print("Original tuple:", numbers)

# Tuples are immutable.
# This operation would cause a TypeError:
# numbers.append(6)

# To add integers, create a new tuple
numbers = numbers + (6, 7)

print("New tuple:", numbers)

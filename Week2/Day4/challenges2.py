# exercise 1

# Pattern 1: Pyramid
for i in range(3):
    spaces = 2 - i
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)

print()

# Pattern 2: Right-aligned triangle
for i in range(1, 6):
    spaces = 5 - i
    stars = i
    print(" " * spaces + "*" * stars)

print()

# Pattern 3: Increasing and decreasing triangle
for i in range(1, 6):
    print("*" * i)

for i in range(5, 0, -1):
    print(" " * (5 - i) + "*" * i)

# exercise 2
# Pattern 1: Pyramid
for i in range(3):
    spaces = 2 - i
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)

print()

# Pattern 2: Right-aligned triangle
for i in range(1, 6):
    spaces = 5 - i
    stars = i
    print(" " * spaces + "*" * stars)

print()

# Pattern 3: Increasing and decreasing triangle
for i in range(1, 6):
    print("*" * i)

for i in range(5, 0, -1):
    print(" " * (5 - i) + "*" * i)
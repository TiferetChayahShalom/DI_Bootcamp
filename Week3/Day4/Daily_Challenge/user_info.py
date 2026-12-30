user_info = []

# Ask the user for information 5 times
for i in range(5):
    print(f"\nUser {i + 1}")

    name = input("Enter name: ")
    age = input("Enter age: ")
    score = input("Enter score: ")

    user_info.append((name, age, score))

# Sort using a lambda function
user_info.sort(key=lambda user: (user[0], int(user[1]), int(user[2])))

# Display the sorted list
print("\nSorted User Information:")
print(user_info)
# Create my favorite numbers
my_fav_numbers = {7, 12, 21, 30}

# Add two new numbers
my_fav_numbers.add(15)
my_fav_numbers.add(25)

print("My favorite numbers:", my_fav_numbers)

# Remove the last number added
my_fav_numbers.remove(25)

# Create friend's favorite numbers
friend_fav_numbers = {5, 12, 18, 27}

# Combine both sets
our_fav_numbers = my_fav_numbers.union(friend_fav_numbers)

print("My numbers:", my_fav_numbers)
print("Friend's numbers:", friend_fav_numbers)
print("Our favorite numbers:", our_fav_numbers)
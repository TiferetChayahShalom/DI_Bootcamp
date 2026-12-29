users = ["Mickey", "Minnie", "Donald", "Ariel", "Pluto"]

# Dictionary: characters as keys, indices as values
characters_to_indices = {
	name: index for index, name in enumerate(users)
}

print(characters_to_indices)

# Dictionary: indices as keys, characters as values
indices_to_characters = {
	index: name for index, name in enumerate(users)
}

print(indices_to_characters)

# Sort characters alphabetically and assign new indices
sorted_characters = sorted(users)

sorted_dictionary = {
	name: index for index, name in enumerate(sorted_characters)
}

print(sorted_dictionary)

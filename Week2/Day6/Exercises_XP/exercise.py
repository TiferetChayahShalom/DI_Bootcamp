# Exercise 1 Cats

from turtle import down

from pyparsing import line


class Cat:
	def __init__(self, cat_name, cat_age):
		self.name = cat_name
		self.age = cat_age


cat1 = Cat("Whiskers", 5)
cat2 = Cat("Mittens", 8)
cat3 = Cat("Luna", 3)


def find_oldest_cat(cat1, cat2, cat3):
	cats = [cat1, cat2, cat3]
	oldest_cat = cats[0]

	for cat in cats:
		if cat.age > oldest_cat.age:
			oldest_cat = cat

	return oldest_cat


oldest = find_oldest_cat(cat1, cat2, cat3)
print(f"The oldest cat is {oldest.name}, and is {oldest.age} years old.")

# Exercise 2 Dogs
# Step 1: Create the Dog class

class Dog:
    def __init__(self, name, height):
        self.name = name
        self.height = height

    def bark(self):
        print(f"{self.name} goes woof!")

    def jump(self):
        print(f"{self.name} jumps {self.height * 2} cm high!")



# Step 2: Create dog objects
davids_dog = Dog("Rex", 50)
sarahs_dog = Dog("Bella", 40)



# Step 3: Print dog details and call methods
print(f"{davids_dog.name} is {davids_dog.height} cm tall.")
davids_dog.bark()
davids_dog.jump()

print()

print(f"{sarahs_dog.name} is {sarahs_dog.height} cm tall.")
sarahs_dog.bark()
sarahs_dog.jump()


# Step 4: Compare dog sizes
if davids_dog.height > sarahs_dog.height:
    print(f"{davids_dog.name} is bigger than {sarahs_dog.name}.")
elif sarahs_dog.height > davids_dog.height:
    print(f"{sarahs_dog.name} is bigger than {davids_dog.name}.")
else:
    print("Both dogs have the same height.")


# Exercise 3: Who's the song producer?
    # Step 1: Create the Song class
class Song:
    def __init__(self, lyrics):
        self.lyrics = lyrics

    def sing_me_a_song(self):
        for line in self.lyrics:
            print(line)



# Step 2: Create a Song object
stairway = Song([
    "There's a lady who's sure",
    "All that glitters is gold",
    "And she's buying a stairway to heaven"
])

# Step 3: Print the lyrics
stairway.sing_me_a_song()


# Exercise 4: Afternoon at the Zoo
# Step 1: Create the Zoo class
class Zoo:
    def __init__(self, zoo_name):
        self.zoo_name = zoo_name
        self.animals = []
        self.groups = {}

    # Add one or more animals
    def add_animal(self, *new_animals):
        for animal in new_animals:
            if animal not in self.animals:
                self.animals.append(animal)

    # Display all animals
    def get_animals(self):
        print(f"Animals in {self.zoo_name}:")
        for animal in self.animals:
            print(animal)

    # Remove an animal
    def sell_animal(self, animal_sold):
        if animal_sold in self.animals:
            self.animals.remove(animal_sold)
            print(f"{animal_sold} has been sold.")
        else:
            print(f"{animal_sold} is not in the zoo.")

    # Sort animals alphabetically and group them
    def sort_animals(self):
        self.animals.sort()

        self.groups = {}

        for animal in self.animals:
            first_letter = animal[0].upper()

            if first_letter not in self.groups:
                self.groups[first_letter] = []

            self.groups[first_letter].append(animal)

        return self.groups

    # Display animal groups
    def get_groups(self):
        for letter, animals in self.groups.items():
            print(f"{letter}: {animals}")



# Step 2: Create a Zoo object
brooklyn_safari = Zoo("Brooklyn Safari")

# Step 3: Add animals using *args
brooklyn_safari.add_animal(
    "Giraffe", "Bear", "Baboon", "Cat",
    "Cougar", "Lion", "Zebra"
)

# Test adding a duplicate
brooklyn_safari.add_animal("Bear")

# Display animals
brooklyn_safari.get_animals()

print()

# Sell an animal
brooklyn_safari.sell_animal("Bear")

print()

# Display remaining animals
brooklyn_safari.get_animals()

print()

# Sort and group animals
brooklyn_safari.sort_animals()

# Display groups
brooklyn_safari.get_groups()




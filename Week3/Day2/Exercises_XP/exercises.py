# Exercise 1 Pets

class Pets:
	def __init__(self, animals):
		self.animals = animals

	def walk(self):
		for animal in self.animals:
			print(animal.walk())


class Cat:
	is_lazy = True

	def __init__(self, name, age):
		self.name = name
		self.age = age

	def walk(self):
		return f"{self.name} is just walking around"


class Bengal(Cat):
	def sing(self, sounds):
		return sounds


class Chartreux(Cat):
	def sing(self, sounds):
		return sounds


class Siamese(Cat):
	pass


bengal_obj = Bengal("Luna", 3)
chartreux_obj = Chartreux("Milo", 5)
siamese_obj = Siamese("Bella", 2)

all_cats = [bengal_obj, chartreux_obj, siamese_obj]
sara_pets = Pets(all_cats)
sara_pets.walk()


###################################################################
# Exercise 2 Dogs
#####################################################################
class Dog:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight

    def bark(self):
        return f"{self.name} is barking"

    def run_speed(self):
        return (self.weight / self.age) * 10

    def fight(self, other_dog):
        my_strength = self.run_speed() * self.weight
        other_strength = other_dog.run_speed() * other_dog.weight

        if my_strength > other_strength:
            return f"{self.name} wins the fight!"

        elif other_strength > my_strength:
            return f"{other_dog.name} wins the fight!"

        else:
            return "It's a tie!"

# Create three dog objects
dog1 = Dog("Buddy", 3, 15)
dog2 = Dog("Max", 5, 20)
dog3 = Dog("Rocky", 2, 12)

# Test bark()
print(dog1.bark())
print(dog2.bark())
print(dog3.bark())

# Test run_speed()
print(dog1.run_speed())
print(dog2.run_speed())
print(dog3.run_speed())

# Test fight()
print(dog1.fight(dog2))
print(dog2.fight(dog3))
print(dog3.fight(dog1))

######################################################################
# Exercise 3 Dogs Domesticated
###################################################################

import random


class PetDog(Dog):
    def __init__(self, name, age, weight):
        super().__init__(name, age, weight)
        self.trained = False

    def train(self):
        print(self.bark())
        self.trained = True

    def play(self, *args):
        dog_names = [self.name]

        for dog in args:
            dog_names.append(dog.name)

        print(" and ".join(dog_names) + " all play together")

    def do_a_trick(self):
        if self.trained:
            tricks = [
                "does a barrel roll",
                "stands on his back legs",
                "shakes your hand",
                "plays dead",
            ]

            print(f"{self.name} {random.choice(tricks)}")
        else:
            print(f"{self.name} needs training first!")



# Create PetDog objects
my_dog = PetDog("Fido", 2, 10)
buddy = PetDog("Buddy", 3, 15)
max_dog = PetDog("Max", 4, 18)

# Test the methods
my_dog.train()
my_dog.play(buddy, max_dog)
my_dog.do_a_trick()

#########################################################
# Exercise 4 Family and Person
#########################################################

class Person:
    def __init__(self, first_name, age):
        self.first_name = first_name
        self.age = age
        self.last_name = ""

    def is_18(self):
        return self.age >= 18



class Family:
    def __init__(self, last_name):
        self.last_name = last_name
        self.members = []

    def born(self, first_name, age):
        person = Person(first_name, age)
        person.last_name = self.last_name

        self.members.append(person)

        print(f"Welcome to the family, {first_name}!")

    def check_majority(self, first_name):
        for person in self.members:
            if person.first_name == first_name:
                if person.is_18():
                    print(
                        f"You are over 18, your parents Jane and John "
                        "accept that you will go out with your friends"
                    )
                else:
                    print(
                        "Sorry, you are not allowed to go out with your friends."
                    )

                return

        print(f"{first_name} was not found in the family.")

    def family_presentation(self):
        print(f"\nThe {self.last_name} Family:")

        for person in self.members:
            print(f"{person.first_name}, age {person.age}")



# Create a family
my_family = Family("Smith")

# Add family members
my_family.born("Jane", 45)
my_family.born("John", 48)
my_family.born("Emma", 20)
my_family.born("Daniel", 15)

# Check majority
my_family.check_majority("Emma")
my_family.check_majority("Daniel")

# Display family members
my_family.family_presentation()
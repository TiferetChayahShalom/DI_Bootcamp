class Farm:
    def __init__(self, farm_name):
        self.name = farm_name
        self.animals = {}

    def add_animal(self, animal_type=None, count=1, **kwargs):
        if animal_type is not None:
            self.animals[animal_type] = self.animals.get(animal_type, 0) + count

        for animal, quantity in kwargs.items():
            self.animals[animal] = self.animals.get(animal, 0) + quantity

    def get_info(self):
        info = f"{self.name}'s farm\n"

        for animal, count in self.animals.items():
            info += f"{animal:<10}: {count}\n"

        info += "E-I-E-I-0!"
        return info

    # Bonus: return sorted animal names
    def get_animal_types(self):
        return sorted(self.animals.keys())

    # Bonus: return a short description
    def get_short_info(self):
        animal_names = []

        for animal in self.get_animal_types():
            count = self.animals[animal]

            if count > 1:
                animal_names.append(animal + "s")
            else:
                animal_names.append(animal)

        if len(animal_names) == 1:
            animals_text = animal_names[0]
        elif len(animal_names) == 2:
            animals_text = " and ".join(animal_names)
        else:
            animals_text = ", ".join(animal_names[:-1])
            animals_text += " and " + animal_names[-1]

        return f"{self.name}'s farm has {animals_text}."



# Test the Farm class
macdonald = Farm("McDonald")

macdonald.add_animal("cow", 5)
macdonald.add_animal("sheep")
macdonald.add_animal("sheep")
macdonald.add_animal("goat", 12)

print(macdonald.get_info())
print()
print(macdonald.get_animal_types())
print(macdonald.get_short_info())
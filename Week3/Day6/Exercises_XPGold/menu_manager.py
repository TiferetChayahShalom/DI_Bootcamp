import json


class MenuManager:
	def __init__(self):
		with open("Week3/Day6/Exercises_XPGold/restaurant_menu.json", "r") as file:
			self.menu = json.load(file)

	def add_item(self, name, price):
		item = {"name": name, "price": price}
		self.menu["items"].append(item)

	def remove_item(self, name):
		for item in self.menu["items"]:
			if item["name"].lower() == name.lower():
				del self.menu["items"][self.menu["items"].index(item)]
				return True
		return False

	def save_to_file(self):
		with open("Week3/Day6/Exercises_XPGold/restaurant_menu.json", "w") as file:
			json.dump(self.menu, file, indent=4)

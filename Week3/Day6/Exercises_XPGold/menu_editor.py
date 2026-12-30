from menu_manager import MenuManager


manager = None


def load_manager():
	global manager
	manager = MenuManager()


def show_user_menu():
	while True:
		print("\n===== RESTAURANT MENU MANAGER =====")
		print("1. Show restaurant menu")
		print("2. Add an item")
		print("3. Remove an item")
		print("4. Exit")

		choice = input("Choose an option (1-4): ")

		if choice == "1":
			show_restaurant_menu()
		elif choice == "2":
			add_item_to_menu()
		elif choice == "3":
			remove_item_from_menu()
		elif choice == "4":
			manager.save_to_file()
			print("Menu saved successfully. Goodbye!")
			break
		else:
			print("Invalid choice. Please try again.")


def add_item_to_menu():
	name = input("Enter item name: ")

	try:
		price = float(input("Enter item price: "))
		if price < 0:
			print("Price cannot be negative.")
			return

		manager.add_item(name, price)
		print("Item was added successfully.")
	except ValueError:
		print("Please enter a valid price.")


def remove_item_from_menu():
	name = input("Enter the name of the item to remove: ")

	if manager.remove_item(name):
		print("Item was deleted successfully.")
	else:
		print("Error: Item was not found.")


def show_restaurant_menu():
	print("\n===== RESTAURANT MENU =====")

	for item in manager.menu["items"]:
		print(f"{item['name']} - {item['price']}")


if __name__ == "__main__":
	load_manager()
	show_user_menu()

names = ['Samus', 'Cortana', 'V', 'Link', 'Mario', 'Cortana', 'Samus']

user_name = input("Enter your name: ")

if user_name in names:
	print("Index:", names.index(user_name))
else:
	print("Your name is not in the list.")

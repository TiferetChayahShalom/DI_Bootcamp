for number in range(1, 21):
	print(number)

print("Numbers at even indexes:")

numbers = list(range(1, 21))

for index, number in enumerate(numbers):
	if index % 2 == 0:
		print(number)

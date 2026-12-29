def calculate_sum(x):
	number = str(x)
	result = int(number) + int(number * 2) + int(number * 3) + int(number * 4)
	return result


number = int(input("Enter a number: "))
print(calculate_sum(number))

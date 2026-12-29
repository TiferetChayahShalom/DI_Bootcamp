number = int(input("Enter the number: "))

divisor_sum = 0

for i in range(1, number):
	if number % i == 0:
		divisor_sum += i

if number > 0 and divisor_sum == number:
	print(True)
else:
	print(False)

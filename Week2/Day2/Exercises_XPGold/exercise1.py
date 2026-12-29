def get_age(year, month, day):
	current_year = 2026
	current_month = 12
	current_day = 29

	age = current_year - year

	if (month, day) > (current_month, current_day):
		age -= 1

	return age


def can_retire(gender, date_of_birth):
	year, month, day = map(int, date_of_birth.split("/"))
	age = get_age(year, month, day)

	if gender == "m":
		retirement_age = 67
	elif gender == "f":
		retirement_age = 60 if (year, month) <= (1947, 4) else 62
	else:
		return False

	return age >= retirement_age


gender = input("Enter your gender (m/f): ").lower()
date_of_birth = input("Enter your date of birth (YYYY/MM/DD): ")

if can_retire(gender, date_of_birth):
	print("You can retire!")
else:
	print("You cannot retire yet.")

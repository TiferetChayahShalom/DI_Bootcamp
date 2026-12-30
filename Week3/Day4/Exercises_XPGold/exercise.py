########################################################
# Exercise 1: Upcoming Holiday
#################################################

import holidays
from datetime import date

from matplotlib import text


def upcoming_holiday():
	today = date.today()
	print("Today's date:", today)

	israel_holidays = holidays.country_holidays(
		"IL",
		years=[today.year, today.year + 1],
	)

	upcoming_dates = [holiday_date for holiday_date in israel_holidays if holiday_date > today]
	if not upcoming_dates:
		print("No upcoming holidays found.")
		return

	next_date = min(upcoming_dates)
	holiday_name = israel_holidays[next_date]
	days_left = (next_date - today).days

	print("Next holiday:", holiday_name)
	print("Date:", next_date)
	print("Time remaining:", days_left, "days")


upcoming_holiday()

################################################################
# Exercise 2 How old are you on Jupiter?
####################################################################

def calculate_planet_age(age_seconds):

    earth_year = 31557600

    planets = {
        "Earth": 1,
        "Mercury": 0.2408467,
        "Venus": 0.61519726,
        "Mars": 1.8808158,
        "Jupiter": 11.862615,
        "Saturn": 29.447498,
        "Uranus": 84.016846,
        "Neptune": 164.79132
    }

    earth_age = age_seconds / earth_year

    for planet, orbital_period in planets.items():
        planet_age = earth_age / orbital_period

        print(f"{planet}: {planet_age:.2f} years")

calculate_planet_age(1000000000)

###################################################################
# EXERCISE 3: Regular Expression #1

import re

def return_numbers(text):
    numbers = re.findall(r"\d", text)

    return "".join(numbers)



print(return_numbers("k5k3q2g5z6x9bn"))

#####################################################################
# EXERCISE 4: Regular Expression #2

import re

def validate_name():

    name = input("Enter your full name: ")

    pattern = r"^[A-Z][A-Za-z]* [A-Z][A-Za-z]*$"

    if re.fullmatch(pattern, name):
        print("Valid name!")
    else:
        print("Invalid name!")

validate_name()

###########################################################
# EXERCISE 5: Python Password Generator

import string
import secrets

# Character collections
digits = string.digits
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
special_characters = "!@#$%^&_"

# Test function
def test_password(password, required_length):

    if len(password) != required_length:
        return False

    if not any(char in digits for char in password):
        return False

    if not any(char in lowercase for char in password):
        return False

    if not any(char in uppercase for char in password):
        return False

    if not any(char in special_characters for char in password):
        return False

    return True



# Generate password
def generate_password(length):

    if length < 6 or length > 30:
        raise ValueError("Password length must be between 6 and 30.")

    all_characters = digits + lowercase + uppercase + special_characters

    # Make sure every password has at least one of each type
    password = [
        secrets.choice(digits),
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(special_characters)
    ]

    # Fill the remaining positions
    for i in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Shuffle the characters
    secrets.SystemRandom().shuffle(password)

    return "".join(password)



# Test 100 passwords
def run_tests():

    for i in range(100):

        # Cycle through different lengths from 6 to 30
        length = 6 + (i % 25)

        password = generate_password(length)

        if not test_password(password, length):
            print("Test failed!")
            return False

    print("All 100 password tests passed!")
    return True



# Run the tests
run_tests()



# Ask the user for password length
while True:
    try:
        length = int(input("Enter password length (6-30): "))

        if 6 <= length <= 30:
            break

        print("Please enter a number between 6 and 30.")

    except ValueError:
        print("Invalid input! Please enter a number.")



# Generate and display password
password = generate_password(length)

print("\nYour generated password is:", password)
print("Keep your password in a safe place!")
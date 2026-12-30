class Currency:
    def __init__(self, currency, amount):
        self.currency = currency
        self.amount = amount

    def __str__(self):
        plural = "s" if self.amount != 1 else ""
        return f"{self.amount} {self.currency}{plural}"

    def __repr__(self):
        return self.__str__()

    def __int__(self):
        return self.amount

    def __add__(self, other):
        if isinstance(other, int):
            return self.amount + other

        if isinstance(other, Currency):
            if self.currency != other.currency:
                raise TypeError(
                    f"Cannot add between Currency type "
                    f"<{self.currency}> and <{other.currency}>"
                )
            return self.amount + other.amount

        return NotImplemented

    def __iadd__(self, other):
        if isinstance(other, int):
            self.amount += other

        elif isinstance(other, Currency):
            if self.currency != other.currency:
                raise TypeError(
                    f"Cannot add between Currency type "
                    f"<{self.currency}> and <{other.currency}>"
                )
            self.amount += other.amount

        else:
            return NotImplemented

        return self



c1 = Currency("dollar", 5)
c2 = Currency("dollar", 10)
c3 = Currency("shekel", 1)
c4 = Currency("shekel", 10)

print(c1)
print(int(c1))
print(repr(c1))

print(c1 + 5)
print(c1 + c2)

print(c1)

c1 += 5
print(c1)

c1 += c2
print(c1)

# Uncomment this line to test the TypeError:
# print(c1 + c3)

##################################################
# Exercise 2
######################################################
# File 1
def sum_numbers(num1, num2):
    result = num1 + num2
    print(result)

# File 2
sum_numbers(10, 20)

#######################################################
# Exercise 3 String Module
##############################################################

import string
import random
from turtle import down

# Get all uppercase and lowercase letters
all_letters = string.ascii_letters

# Generate a random string of 5 characters
random_string = ""

for i in range(5):
    random_string += random.choice(all_letters)

print(random_string)

######################################
# Exercise 4 Current date
################################################
from datetime import datetime

def display_current_date():
    current_date = datetime.now().date()
    print("Today's date:", current_date)

display_current_date()

############################################################
# Exercise 5 Amount of time left
##############################################################

from datetime import datetime

def time_until_new_year():
    now = datetime.now()

    next_year = now.year + 1

    new_year = datetime(next_year, 1, 1)

    time_left = new_year - now

    print("Time left until January 1st:")
    print(time_left)

time_until_new_year()
##################################################
# Exercise 6 Birthday and Minutes
####################################################

from datetime import datetime

def calculate_minutes_lived(birthdate):
    birth_date = datetime.strptime(birthdate, "%Y-%m-%d")

    current_date = datetime.now()

    difference = current_date - birth_date

    minutes_lived = difference.total_seconds() / 60

    print(f"You have lived approximately {int(minutes_lived):,} minutes.")

birthday = input("Enter your birthday (YYYY-MM-DD): ")

calculate_minutes_lived(birthday)

############################################################
# Exercise 7 Faker Module
##################################################################

from faker import Faker

fake = Faker()

users = []

def add_users(number_of_users):
    for i in range(number_of_users):
        user = {
            "name": fake.name(),
            "address": fake.address(),
            "language_code": fake.language_code()
}

    users.append(user)

add_users(5)

for user in users:
    print(user)
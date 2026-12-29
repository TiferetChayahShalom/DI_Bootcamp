# exercise 1
import numbers
from unittest import result

from altair import value
from numpy import number


my_list = [10, 20, 30, 40]

item = 25
index = 2

my_list.insert(index, item)

print(my_list)

# exercise 2
text = "Python is a great language"

space_count = 0

for character in text:
    if character == " ":
        space_count += 1

print(space_count)

# exercise 3
text = "Hello World PYTHON"

uppercase = 0
lowercase = 0

for character in text:
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)

# exercise 5
def find_max(numbers):
    largest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number

    return largest



print(find_max([0, 1, 3, 50]))

# exercise 6
def factorial(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result



print(factorial(4))

# exercise 7
def list_count(items, element):
    total = 0

    for item in items:
        if item == element:
            total += 1

    return total

print(list_count(["a", "a", "t", "o"], "a"))

# exercise 8
def norm(numbers):
    total = 0

    for number in numbers:
        total += number ** 2

    return total ** 0.5

print(norm([1, 2, 2]))

# exercise 9
def is_mono(numbers):
    ascending = True
    descending = True

    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            ascending = False

    for i in range(len(numbers) - 1):
        if numbers[i] < numbers[i + 1]:
            descending = False

    return ascending or descending

print(is_mono([7, 6, 5, 5, 2, 0]))
print(is_mono([2, 3, 3, 3]))
print(is_mono([1, 2, 0, 4]))

# exercise 10
def longest_word(words):
    if not words:
        print("The list is empty.")
        return

    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    print(longest)

longest_word(["Python", "Java", "Programming", "AI"])

# exercise 11
items = [1, "hello", 2, "world", 3, "Python"]

integers = []
strings = []

for item in items:
    if isinstance(item, int) and not isinstance(item, bool):
        integers.append(item)
    elif isinstance(item, str):
        strings.append(item)

print("Integers:", integers)
print("Strings:", strings)

#exercise 12
def is_palindrome(text):
    return text == text[::-1]

print(is_palindrome("radar"))
print(is_palindrome("John"))

#exercise 13
def sum_over_k(sentence, k):
    words = sentence.split()
    total = 0

    for word in words:
        if len(word) > k:
            total += 1

    return total

sentence = "Do or do not there is no try"
k = 2

print(sum_over_k(sentence, k))

# exercise 14
def dict_avg(dictionary):
    if not dictionary:
        return 0

    total = 0

    for value in dictionary.values():
        total += value

    return total / len(dictionary)

print(dict_avg({"a": 1, "b": 2, "c": 8, "d": 1}))

# exercise 15
def common_div(num1, num2):
    divisors = []

    for number in range(1, min(num1, num2) + 1):
        if num1 % number == 0 and num2 % number == 0:
            divisors.append(number)

    return divisors

print(common_div(10, 20))

# exercise 16
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True

print(is_prime(11))

# exercise 17
def weird_print(numbers):
    result = []

    for index, value in enumerate(numbers):
        if index % 2 == 0 and value % 2 == 0:
            result.append(value)

    print(result)

weird_print([1, 2, 2, 3, 4, 5])

# exercise 18
def type_count(**kwargs):
    counts = {}

    for value in kwargs.values():
        type_name = type(value).__name__

        if type_name not in counts:
            counts[type_name] = 0

        counts[type_name] += 1

    for name, count in counts.items():
        print(f"{name}: {count}")

type_count(a=1, b="string", c=1.0, d=True, e=False)

# exercise 19
def my_split(text, separator=None):
    result = []
    word = ""

    if separator == "":
        raise ValueError("Separator cannot be empty.")

    if separator is None:
        text = text.strip()
        separator = " "

        for character in text:
            if character.isspace():
                if word:
                    result.append(word)
                    word = ""
            else:
                word += character

        if word:
            result.append(word)

    else:
        i = 0

        while i < len(text):
            if text.startswith(separator, i):
                result.append(word)
                word = ""
                i += len(separator)
            else:
                word += text[i]
                i += 1

        result.append(word)

    return result

print(my_split("Python is fun"))
print(my_split("apple,banana,orange", ","))

# exercise 20
def password_format(text):
    return "*" * len(text)

print(password_format("mypassword"))

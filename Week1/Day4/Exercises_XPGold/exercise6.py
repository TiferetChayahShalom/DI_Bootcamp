words = []

for i in range(7):
    word = input(f"Enter word {i + 1}: ")
    words.append(word)

letter = input("Enter a single character: ")

for word in words:
    if letter in word:
        print(f"The letter '{letter}' is at index {word.index(letter)} in '{word}'.")
    else:
        print(f"The letter '{letter}' was not found in '{word}'.")

from pydoc import text
from unittest import result

from matplotlib.pylab import character


morse_code = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..",
    "E": ".", "F": "..-.", "G": "--.", "H": "....",
    "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.",
    "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--.."
}

def english_to_morse(text):
    result = []

    for character in text.upper():
        if character == " ":
            result.append("/")
        elif character in morse_code:
            result.append(morse_code[character])

    return " ".join(result)



def morse_to_english(code):
    reverse_code = {value: key for key, value in morse_code.items()}
    words = code.split(" / ")
    result = []

    for word in words:
        letters = word.split()
        decoded_word = "".join(reverse_code[letter] for letter in letters)
        result.append(decoded_word)

    return " ".join(result)



message = "HELLO WORLD"

encrypted = english_to_morse(message)
print("Morse:", encrypted)

decrypted = morse_to_english(encrypted)
print("English:", decrypted)
# Random sentence

import random


def get_words_from_file(file_path):
    try:
        with open(file_path, "r") as file:
            content = file.read()
            words = content.split()
            return words

    except FileNotFoundError:
        print("Error: Word list file not found.")
        return []



def get_random_sentence(length):
    words = get_words_from_file("words.txt")

    if not words:
        return "No words available."

    sentence = [random.choice(words) for _ in range(length)]

    return " ".join(sentence).lower()



def main():
    print("Random Sentence Generator")
    print("Generate a random sentence between 2 and 20 words.")

    try:
        length = int(input("Enter sentence length (2-20): "))

        if length < 2 or length > 20:
            print("Error: Length must be between 2 and 20.")
            return

        sentence = get_random_sentence(length)
        print("\nGenerated sentence:")
        print(sentence)

    except ValueError:
        print("Error: Please enter a valid integer.")



if __name__ == "__main__":
    main()

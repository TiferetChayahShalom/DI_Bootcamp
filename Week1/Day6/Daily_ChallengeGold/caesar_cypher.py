def caesar_cipher(text, shift, mode):
    result = ""

    if mode.lower() == "decrypt":
        shift = -shift

    for character in text:
        if character.isalpha():
            start = ord("A") if character.isupper() else ord("a")
            result += chr((ord(character) - start + shift) % 26 + start)
        else:
            result += character

    return result


action = input("Would you like to encrypt or decrypt a message? ").strip().lower()

while action not in ("encrypt", "decrypt"):
    action = input("Please enter 'encrypt' or 'decrypt': ").strip().lower()

message = input("Enter the message: ")

while True:
    try:
        shift = int(input("Enter the shift: "))
        break
    except ValueError:
        print("Please enter a whole number.")

print(caesar_cipher(message, shift, action))

# challenge 1 sorting
 
# Step 1: Get input from the user
from turtle import down


words = input("Enter words separated by commas: ")

# Step 2: Split the string into a list
word_list = words.split(",")

# Step 3: Sort the list alphabetically
word_list.sort()

# Step 4: Join the sorted words with commas
sorted_words = ",".join(word_list)

# Step 5: Print the result
print(sorted_words)

# challenge 2 longest word
# Step 1: Define the function
def longest_word(sentence):

# Step 2: Split the sentence into words
    words = sentence.split()

    # Step 3: Initialize variables
    longest = ""

    # Step 4: Iterate through the words
    for word in words:

        # Step 5: Compare word lengths
        if len(word) > len(longest):
            longest = word

    # Step 6: Return the longest word
    return longest


# Test the function
print(longest_word("Margaret's toy is a pretty doll."))
print(longest_word("A thing of beauty is a joy forever."))
print(longest_word("Forgetfulness is by all means powerless!"))



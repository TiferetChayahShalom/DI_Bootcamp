import re

MATRIX_STR = """
7ir
Tsi
h%x
i ?
sM#
$a
#t%
"""

# Step 1: Convert the string into a 2D list
rows = MATRIX_STR.strip().split("\n")

# Make all rows the same length
max_cols = max(len(row) for row in rows)
matrix = [list(row.ljust(max_cols)) for row in rows]

# Step 2: Read the matrix column by column
decoded = ""

for col in range(max_cols):
    for row in range(len(matrix)):
        character = matrix[row][col]

        # Step 3: Collect characters
        if character.isalpha():
            decoded += character
        else:
            decoded += " "

# Step 4: Replace groups of symbols with spaces
decoded_message = re.sub(r"[^a-zA-Z]+", " ", decoded).strip()

# Step 5: Print the secret message
print(decoded_message)
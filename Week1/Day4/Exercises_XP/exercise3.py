basket = ["Banana", "Apples", "Oranges", "Blueberries"]

# Remove Banana
basket.remove("Banana")

# Remove Blueberries
basket.remove("Blueberries")

# Add Kiwi to the end
basket.append("Kiwi")

# Add Apples to the beginning
basket.insert(0, "Apples")

# Count Apples
print("Apples count:", basket.count("Apples"))

# Empty the list
basket.clear()

# Print final list
print("Final basket:", basket)

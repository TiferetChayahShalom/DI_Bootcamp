brand = {
	"name": "Zara",
	"creation_date": 1975,
	"creator_name": "Amancio Ortega Gaona",
	"type_of_clothes": ["men", "women", "children", "home"],
	"international_competitors": ["Gap", "H&M", "Benetton"],
	"number_stores": 7000,
	"major_color": {
		"France": "blue",
		"Spain": "red",
		"US": ["pink", "green"],
	},
}

# Change number of stores
brand["number_stores"] = 2

# Print Zara's clients
print("Zara serves:", ", ".join(brand["type_of_clothes"]))

# Add country of creation
brand["country_creation"] = "Spain"

# Add Desigual to competitors
if "international_competitors" in brand:
	brand["international_competitors"].append("Desigual")

# Delete creation date
brand.pop("creation_date")

# Print last competitor
print("Last competitor:", brand["international_competitors"][-1])

# Print US major colors
print("US colors:", brand["major_color"]["US"])

# Print number of keys
print("Number of keys:", len(brand))

# Print all keys
print("All keys:", brand.keys())

# Bonus
more_on_zara = {
	"creation_date": 1975,
	"number_stores": 7000,
}

brand.update(more_on_zara)

print("Updated brand dictionary:", brand)

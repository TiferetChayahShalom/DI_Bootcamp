manufacturers = "Volkswagen, Toyota, Ford Motor, Honda, Chevrolet"
manufacturers_list = manufacturers.split(", ")

print("Number of manufacturers:", len(manufacturers_list))

print("\nManufacturers (Z-A):")
print(sorted(manufacturers_list, reverse=True))

count_o = sum(1 for name in manufacturers_list if "o" in name.lower())
print("\nManufacturers containing 'o':", count_o)

count_no_i = sum(1 for name in manufacturers_list if "i" not in name.lower())
print("Manufacturers without 'i':", count_no_i)

companies = [
	"Honda",
	"Volkswagen",
	"Toyota",
	"Ford Motor",
	"Honda",
	"Chevrolet",
	"Toyota",
]

unique_companies = sorted(set(companies))
print("\nCompanies without duplicates:")
print(", ".join(unique_companies))
print("Number of unique companies:", len(unique_companies))

print("\nManufacturers A-Z with reversed names:")
for name in sorted(manufacturers_list):
	print(name[::-1])

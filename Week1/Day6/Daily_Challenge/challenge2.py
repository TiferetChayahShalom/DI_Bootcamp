items_purchase = {
	"Water": "$1",
	"Bread": "$3",
	"TV": "$1,000",
	"Fertilizer": "$20",
}

wallet = "$300"

# Clean the wallet amount
wallet = int(wallet.replace("$", "").replace(",", ""))

basket = []

# Check each item in dictionary order
for item, price in items_purchase.items():
	# Clean the item price
	price = int(price.replace("$", "").replace(",", ""))

	if price <= wallet:
		basket.append(item)
		wallet -= price

# Print the result
if not basket:
	print("Nothing")
else:
	print(sorted(basket))

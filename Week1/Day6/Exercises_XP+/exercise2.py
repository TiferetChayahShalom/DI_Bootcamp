sales_data = [
	{"customer_id": 1, "product": "Smartphone", "price": 600, "quantity": 1, "date": "2023-04-03"},
	{"customer_id": 2, "product": "Laptop", "price": 1200, "quantity": 1, "date": "2023-04-04"},
	{"customer_id": 1, "product": "Laptop", "price": 1000, "quantity": 1, "date": "2023-04-05"},
	{"customer_id": 2, "product": "Smartphone", "price": 500, "quantity": 2, "date": "2023-04-06"},
	{"customer_id": 3, "product": "Headphones", "price": 150, "quantity": 4, "date": "2023-04-07"},
	{"customer_id": 3, "product": "Smartphone", "price": 550, "quantity": 1, "date": "2023-04-08"},
	{"customer_id": 1, "product": "Headphones", "price": 100, "quantity": 2, "date": "2023-04-09"},
]

# 1. Total sales per product
total_sales = {}
for transaction in sales_data:
	product = transaction["product"]
	total_price = transaction["price"] * transaction["quantity"]
	total_sales[product] = total_sales.get(product, 0) + total_price

# 2. Customer spending
customer_spending = {}
for transaction in sales_data:
	customer_id = transaction["customer_id"]
	total_price = transaction["price"] * transaction["quantity"]
	customer_spending[customer_id] = customer_spending.get(customer_id, 0) + total_price

# 3. Add total_price to every transaction
for transaction in sales_data:
	transaction["total_price"] = transaction["price"] * transaction["quantity"]

# 4. High-value transactions
high_value_transactions = [
	transaction for transaction in sales_data
	if transaction["total_price"] > 500
]
high_value_transactions.sort(
	key=lambda transaction: transaction["total_price"],
	reverse=True,
)

# 5. Count purchases per customer
purchase_counts = {}
for transaction in sales_data:
	customer_id = transaction["customer_id"]
	purchase_counts[customer_id] = purchase_counts.get(customer_id, 0) + 1

# More than one purchase
loyal_customers = [
	customer_id
	for customer_id, count in purchase_counts.items()
	if count > 1
]

# BONUS 1: Average transaction value per product
product_transactions = {}
for transaction in sales_data:
	product = transaction["product"]
	product_transactions.setdefault(product, []).append(transaction["total_price"])

average_transaction_value = {
	product: sum(amounts) / len(amounts)
	for product, amounts in product_transactions.items()
}

# BONUS 2: Most popular product by quantity
product_quantities = {}
for transaction in sales_data:
	product = transaction["product"]
	product_quantities[product] = product_quantities.get(product, 0) + transaction["quantity"]

most_popular_product = max(product_quantities, key=product_quantities.get)

# Print results
print("Total Sales:", total_sales)
print("Customer Spending:", customer_spending)
print("Sales Data:", sales_data)
print("High Value Transactions:", high_value_transactions)
print("Purchase Counts:", purchase_counts)
print("Loyal Customers:", loyal_customers)
print("Average Transaction Value:", average_transaction_value)
print("Product Quantities:", product_quantities)
print("Most Popular Product:", most_popular_product)

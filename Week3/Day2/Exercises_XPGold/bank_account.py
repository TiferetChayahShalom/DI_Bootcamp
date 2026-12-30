"""Bank account exercise with authenticated transactions and a simple ATM."""


class BankAccount:
	def __init__(self, balance, username, password):
		self.balance = balance
		self.username = username
		self.password = password
		self.authenticated = False

	def authenticate(self, username, password):
		if username == self.username and password == self.password:
			self.authenticated = True
			return True
		return False

	def deposit(self, amount):
		if not self.authenticated:
			raise Exception("Please authenticate first.")
		if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
			raise Exception("Deposit amount must be a positive integer.")
		self.balance += amount
		print(f"Deposit successful! New balance: {self.balance}")

	def withdraw(self, amount):
		if not self.authenticated:
			raise Exception("Please authenticate first.")
		if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
			raise Exception("Withdrawal amount must be a positive integer.")
		self.balance -= amount
		print(f"Withdrawal successful! New balance: {self.balance}")


class MinimumBalanceAccount(BankAccount):
	def __init__(self, balance, username, password, minimum_balance=0):
		super().__init__(balance, username, password)
		self.minimum_balance = minimum_balance

	def withdraw(self, amount):
		if not self.authenticated:
			raise Exception("Please authenticate first.")
		if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
			raise Exception("Withdrawal amount must be a positive integer.")
		if self.balance - amount < self.minimum_balance:
			raise Exception("Minimum balance requirement not met.")
		self.balance -= amount
		print(f"Withdrawal successful! New balance: {self.balance}")


class ATM:
	def __init__(self, account_list, try_limit):
		if not isinstance(account_list, list):
			raise Exception("Account list must be a list.")
		if any(not isinstance(account, BankAccount) for account in account_list):
			raise Exception("Invalid account in account list.")
		self.account_list = account_list

		if (not isinstance(try_limit, (int, float)) or isinstance(try_limit, bool)
				or try_limit <= 0):
			print("Invalid try limit. Setting try limit to 2.")
			self.try_limit = 2
		else:
			self.try_limit = try_limit

		self.current_tries = 0
		self.show_main_menu()

	def show_main_menu(self):
		while self.current_tries < self.try_limit:
			print("\n===== ATM MAIN MENU =====")
			print("1. Log in")
			print("2. Exit")
			choice = input("Choose an option: ")

			if choice == "1":
				username = input("Enter username: ")
				password = input("Enter password: ")
				self.log_in(username, password)
			elif choice == "2":
				print("Thank you for using the ATM!")
				return
			else:
				print("Invalid option. Try again.")

	def log_in(self, username, password):
		for account in self.account_list:
			if account.authenticate(username, password):
				print(f"\nWelcome, {username}!")
				self.show_account_menu(account)
				return

		self.current_tries += 1
		remaining = self.try_limit - self.current_tries
		if remaining > 0:
			print(f"Incorrect login. Attempts remaining: {remaining}")
		else:
			print("Maximum login attempts reached. ATM shutting down.")

	def show_account_menu(self, account):
		while True:
			print("\n===== ACCOUNT MENU =====")
			print("1. Deposit")
			print("2. Withdraw")
			print("3. Exit")
			choice = input("Choose an option: ")

			if choice == "1":
				self._process_transaction(account, "deposit")
			elif choice == "2":
				self._process_transaction(account, "withdraw")
			elif choice == "3":
				account.authenticated = False
				print("You have logged out.")
				return
			else:
				print("Invalid option. Try again.")

	@staticmethod
	def _process_transaction(account, action):
		try:
			amount = int(input(f"Enter {action} amount: "))
			getattr(account, action)(amount)
		except (ValueError, Exception) as error:
			print(f"Error: {error}")


if __name__ == "__main__":
	account1 = BankAccount(1000, "alice", "1234")
	account2 = MinimumBalanceAccount(2000, "bob", "5678", minimum_balance=500)

	account1.authenticate("alice", "1234")
	account1.deposit(200)
	account1.withdraw(100)
	print("Alice's balance:", account1.balance)

	account2.authenticate("bob", "5678")
	account2.withdraw(500)
	print("Bob's balance:", account2.balance)

	ATM([account1, account2], 3)

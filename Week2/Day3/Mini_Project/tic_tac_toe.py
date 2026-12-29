"""A two-player command-line Tic Tac Toe game."""


def create_board():
	"""Return an empty 3-by-3 game board."""
	return [[" " for _ in range(3)] for _ in range(3)]


def display_board(board):
	"""Print the current board."""
	print()
	for row in range(3):
		print(" " + " | ".join(board[row]))
		if row < 2:
			print("---+---+---")
	print()


def player_input(board, player):
	"""Prompt until the player selects an unoccupied cell."""
	while True:
		try:
			row = int(input(f"Player {player}, enter row (1-3): ")) - 1
			col = int(input(f"Player {player}, enter column (1-3): ")) - 1

			if row not in range(3) or col not in range(3):
				print("Invalid position! Choose numbers from 1 to 3.")
				continue

			if board[row][col] != " ":
				print("That position is already taken. Try again.")
				continue

			return row, col
		except ValueError:
			print("Please enter numbers only.")


def check_win(board, player):
	"""Return True if the player has three marks in a line."""
	for row in board:
		if all(cell == player for cell in row):
			return True

	for col in range(3):
		if all(board[row][col] == player for row in range(3)):
			return True

	if all(board[i][i] == player for i in range(3)):
		return True

	if all(board[i][2 - i] == player for i in range(3)):
		return True

	return False


def check_tie(board):
	"""Return True when the board is full."""
	return all(cell != " " for row in board for cell in row)


def play():
	"""Run a complete two-player game."""
	board = create_board()
	current_player = "X"

	print("Welcome to Tic Tac Toe!")
	print("Player X and Player O take turns.")
	print("Enter row and column numbers from 1 to 3.")

	while True:
		display_board(board)
		row, col = player_input(board, current_player)
		board[row][col] = current_player

		if check_win(board, current_player):
			display_board(board)
			print(f"Congratulations! Player {current_player} wins!")
			break

		if check_tie(board):
			display_board(board)
			print("It's a tie!")
			break

		current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
	play()

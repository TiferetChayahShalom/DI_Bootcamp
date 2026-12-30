class GameOfLife:
    def __init__(self, rows, cols, initial_state):
        if len(initial_state) != rows:
            raise ValueError("initial_state must contain rows rows")
        if any(len(row) != cols for row in initial_state):
            raise ValueError("Each initial_state row must contain cols columns")

        self.rows = rows
        self.cols = cols
        self.grid = [row[:] for row in initial_state]

    # Display the current generation
    def display(self):
        for row in self.grid:
            print(" ".join("■" if cell == 1 else "." for cell in row))
        print()

    # Count the eight neighbouring cells
    def count_neighbors(self, row, col):
        neighbors = 0

        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):

            # Ignore the cell itself
                if r == row and c == col:
                    continue

                # Check grid boundaries
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbors += self.grid[r][c]

        return neighbors

    # Create the next generation
    def next_generation(self):
        new_grid = []

        for row in range(self.rows):
            new_row = []

            for col in range(self.cols):
                neighbors = self.count_neighbors(row, col)
                cell = self.grid[row][col]

                # Game of Life rules
                if cell == 1:
                    new_row.append(1 if 2 <= neighbors <= 3 else 0)
                else:
                    new_row.append(1 if neighbors == 3 else 0)

            new_grid.append(new_row)

        self.grid = new_grid

    # Run the game
    def run(self, generations):
        for generation in range(generations):
            print(f"Generation {generation + 1}:")
            self.display()
            self.next_generation()



# =====================================
# TEST 1: BLINKER PATTERN
# =====================================

blinker = [
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0]
]

game1 = GameOfLife(5, 5, blinker)

print("BLINKER PATTERN")
game1.run(4)



# =====================================
# TEST 2: BLOCK PATTERN
# =====================================

block = [
    [0, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 0]
]

game2 = GameOfLife(4, 4, block)

print("BLOCK PATTERN")
game2.run(3)



# =====================================
# TEST 3: GLIDER PATTERN
# =====================================

glider = [
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

game3 = GameOfLife(5, 5, glider)

print("GLIDER PATTERN")
game3.run(5)
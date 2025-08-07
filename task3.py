def print_grid(grid):
    """
    Prints the Sudoku grid in a readable format.
    """
    for i in range(9):
        row = ""
        for j in range(9):
            row += str(grid[i][j]) + " "
            if (j + 1) % 3 == 0 and j < 8:
                row += "| "
        print(row)
        if (i + 1) % 3 == 0 and i < 8:
            print("-" * 21)

def find_empty(grid):
    """
    Finds the next empty cell (returns row, col), or None if full.
    """
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None

def is_valid(grid, row, col, num):
    """
    Checks if num can be placed at grid[row][col].
    """
    # Check row
    if num in grid[row]:
        return False

    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check 3x3 square
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if grid[i][j] == num:
                return False

    return True

def solve_sudoku(grid):
    """
    Solves the Sudoku puzzle using backtracking.
    """
    empty = find_empty(grid)
    if not empty:
        return True  # Puzzle solved

    row, col = empty

    for num in range(1, 10):  # Try digits 1 to 9
        if is_valid(grid, row, col, num):
            grid[row][col] = num

            if solve_sudoku(grid):
                return True

            # Backtrack
            grid[row][col] = 0

    return False

def main():
    # 0 denotes empty cells
    sudoku_grid = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    print(" Unsolved Sudoku:")
    print_grid(sudoku_grid)

    if solve_sudoku(sudoku_grid):
        print("\n Solved Sudoku:")
        print_grid(sudoku_grid)
    else:
        print("No solution exists.")

if __name__ == "__main__":
    main()


# A6: Sudoku Solver using Backtracking and Constraint Propagation

# 0 represents an empty cell
board = [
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


# Display Sudoku Board
def print_board():
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("---------------------")

        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")

            print(board[i][j] if board[i][j] != 0 else ".", end=" ")

        print()


# Check whether a number is valid
def is_valid(row, col, num):

    # Check row
    for j in range(9):
        if board[row][j] == num:
            return False

    # Check column
    for i in range(9):
        if board[i][col] == num:
            return False

    # Check 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True


# Constraint Propagation
def get_candidates(row, col):

    candidates = set(range(1, 10))

    candidates -= set(board[row])

    candidates -= {
        board[i][col] for i in range(9)
    }

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            candidates.discard(board[i][j])

    return candidates


# Backtracking with constraint propagation
def solve_sudoku():

    best_cell = None
    best_candidates = None

    # Find empty cell with minimum candidates
    for i in range(9):
        for j in range(9):

            if board[i][j] == 0:

                candidates = get_candidates(i, j)

                if not candidates:
                    return False

                if (best_candidates is None or
                        len(candidates) < len(best_candidates)):

                    best_cell = (i, j)
                    best_candidates = candidates

    # All cells filled
    if best_cell is None:
        return True

    row, col = best_cell

    # Try possible candidates
    for num in sorted(best_candidates):

        board[row][col] = num

        if solve_sudoku():
            return True

        # Backtrack
        board[row][col] = 0

    return False


# Main Program
print("SUDOKU SOLVER")
print("Using Backtracking and Constraint Propagation")

print("\nInitial Sudoku Board:")
print_board()

if solve_sudoku():

    print("\nSolved Sudoku Board:")
    print_board()

    print("\nSudoku Solved Successfully!")

else:
    print("\nNo Solution Exists!")

print("\nSudoku Solver Execution Completed!")

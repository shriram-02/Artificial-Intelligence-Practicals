
# B3: 8-Queens Problem using Backtracking Search

N = 8

# Create chessboard
board = [[0 for _ in range(N)] for _ in range(N)]


# Check whether a queen can be placed safely
def is_safe(board, row, col):

    # Check left side of current row
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower diagonal
    i = row
    j = col

    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


# Backtracking function
def solve_queens(board, col):

    # All queens are placed
    if col >= N:
        return True

    # Try each row
    for row in range(N):

        if is_safe(board, row, col):

            # Place queen
            board[row][col] = 1

            # Recur for next column
            if solve_queens(board, col + 1):
                return True

            # Backtrack
            board[row][col] = 0

    return False


# Main Program
print("8-Queens Problem using Backtracking Search")

if solve_queens(board, 0):

    print("\nSolution Found!\n")

    for row in board:
        print(" ".join("Q" if cell == 1 else "." for cell in row))

    print("\nTotal Queens Placed:", sum(row.count(1) for row in board))

else:
    print("\nNo Solution Exists!")

print("\nBacktracking Search Completed Successfully!")

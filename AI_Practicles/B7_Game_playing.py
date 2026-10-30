
# B7: Tic-Tac-Toe using Minimax Algorithm

import math

# Initialize game board
board = [" "] * 9

HUMAN = "X"
AI = "O"


# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()


# Check winning condition
def check_winner(player):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


# Check whether the board is full
def is_draw():
    return " " not in board


# Minimax Algorithm
def minimax(is_maximizing):

    if check_winner(AI):
        return 1

    if check_winner(HUMAN):
        return -1

    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score


# Find the best move for AI
def best_move():

    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move


# Main Game
print("TIC-TAC-TOE USING MINIMAX ALGORITHM")
print("You are X and AI is O")

while True:

    display_board()

    # Human move
    try:
        position = int(input("Enter position (1-9): ")) - 1

        if position < 0 or position >= 9 or board[position] != " ":
            print("Invalid position! Try again.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    board[position] = HUMAN

    if check_winner(HUMAN):
        display_board()
        print("Congratulations! You win!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break

    # AI move
    print("\nAI is thinking...")

    move = best_move()
    board[move] = AI

    print("AI selected position:", move + 1)

    if check_winner(AI):
        display_board()
        print("AI Wins!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break

print("\nMinimax Game Completed Successfully!")

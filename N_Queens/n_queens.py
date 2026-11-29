# N-Queens Problem

N = 4

# Create chessboard
board = [[0 for i in range(N)] for j in range(N)]


# Print chessboard
def print_board(board):
    for row in board:
        for cell in row:
            if cell == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Check whether Queen can be placed safely
def is_safe(board, row, col):

    # Check same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


# Solve N-Queens using Backtracking
def solve_n_queens(board, row):

    if row == N:
        print_board(board)
        print()
        return

    for col in range(N):

        if is_safe(board, row, col):

            board[row][col] = 1

            solve_n_queens(board, row + 1)

            board[row][col] = 0


# Main Program
print("N-Queens Solutions:")
solve_n_queens(board, 0)
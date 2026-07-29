import math

# Sample board
board = [
    ['X', 'O', 'X'],
    [' ', '', ' '],
    [' ', ' ', '']
]

# Check if moves are left
def moves_left(board):
    for row in board:
        if ' ' in row:
            return True
    return False

# Evaluate board
def evaluate(board):
    for row in board:
        if row[0] == row[1] == row[2]:
            if row[0] == 'O':
                return 10
            elif row[0] == 'X':
                return -10
    return 0

# Minimax
def minimax(board, isMax):
    score = evaluate(board)

    if score == 10 or score == -10:
        return score

    if not moves_left(board):
        return 0

    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    best = max(best, minimax(board, False))
                    board[i][j] = ' '
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    best = min(best, minimax(board, True))
                    board[i][j] = ' '
        return best

# Find best move
best = -math.inf
row, col = -1, -1

for i in range(3):
    for j in range(3):
        if board[i][j] == ' ':
            board[i][j] = 'O'
            value = minimax(board, False)
            board[i][j] = ' '
            if value > best:
                best = value
                row, col = i, j

print("Best Move:", row, col)
import math

# Sample board
board = [
    ['X', 'O', 'X'],
    [' ', 'O', ' '],
    [' ', ' ', 'X']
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



2.import math

board = [' ' for _ in range(9)]

# Display board
def print_board():
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

# Check winner
def winner():
    win = [(0,1,2),(3,4,5),(6,7,8),
           (0,3,6),(1,4,7),(2,5,8),
           (0,4,8),(2,4,6)]

    for a,b,c in win:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return None

# Minimax
def minimax(is_ai):
    if winner() == 'O':
        return 1
    if winner() == 'X':
        return -1
    if ' ' not in board:
        return 0

    if is_ai:
        best = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = max(best, minimax(False))
                board[i] = ' '
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = min(best, minimax(True))
                board[i] = ' '
        return best

# AI best move
def ai_move():
    best = -math.inf
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best:
                best = score
                move = i

    board[move] = 'O'

# Main
while True:
    print_board()

    pos = int(input("Enter position (0-8): "))
    if board[pos] == ' ':
        board[pos] = 'X'
    else:
        print("Invalid Move")
        continue

    if winner():
        print_board()
        print("You Win!")
        break

    if ' ' not in board:
        print("Draw")
        break

    ai_move()

    if winner():
        print_board()
        print("AI Wins!")
        break

    if ' ' not in board:
        print_board()
        print("Draw")
        break

import pygame
import sys
import math

# 1. Initialize Pygame Window
pygame.init()
screen = pygame.display.set_mode((300, 300))
pygame.display.set_caption("Minimax Tic-Tac-Toe")

# 2. Setup Font for rendering X and O text
pygame.font.init()
FONT = pygame.font.SysFont("Arial", 60, bold=True)

# 3. Global Game State
board = [' ' for _ in range(9)]
player_turn = True  # True for Human (X), False for AI (O)

# 4. Your Core Tic-Tac-Toe Logic Functions
def winner():
    win = [(0,1,2),(3,4,5),(6,7,8),
           (0,3,6),(1,4,7),(2,5,8),
           (0,4,8),(2,4,6)]

    for a,b,c in win:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return None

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

    if move != -1:
        board[move] = 'O'

# 5. Graphical Render Function
def draw_game_elements():
    screen.fill((255, 255, 255)) # Clear screen with white background
    
    # Draw Grid Lines
    pygame.draw.line(screen, (0,0,0), (100,0), (100,300), 4)
    pygame.draw.line(screen, (0,0,0), (200,0), (200,300), 4)
    pygame.draw.line(screen, (0,0,0), (0,100), (300,100), 4)
    pygame.draw.line(screen, (0,0,0), (0,200), (300,200), 4)
    
    # Render Letters
    for i, symbol in enumerate(board):
        if symbol != ' ':
            text_surface = FONT.render(symbol, True, (255, 0, 0) if symbol == 'X' else (0, 0, 255))
            # Calculate center positioning for text inside the 100x100 box
            x = (i % 3) * 100 + 50 - text_surface.get_width() // 2
            y = (i // 3) * 100 + 50 - text_surface.get_height() // 2
            screen.blit(text_surface, (x, y))

# 6. Main Pygame Event Loop
while True:
    draw_game_elements()
    pygame.display.flip()

    # AI Process Turn
    if not player_turn and ' ' in board and not winner():
        pygame.time.wait(300) # Slight delay so AI move doesn't look instantly jarring
        ai_move()
        player_turn = True

    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        # Human Clicks a Grid Square
        if event.type == pygame.MOUSEBUTTONDOWN and player_turn and not winner():
            x, y = pygame.mouse.get_pos()
            col, row = x // 100, y // 100
            pos = row * 3 + col
            
            if board[pos] == ' ':
                board[pos] = 'X'
                player_turn = False # Pass turn to AI

import pygame
from board import Board
from minimax import best_move

WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 5

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Tic-Tac-Toe")

font = pygame.font.SysFont(None, 120)

board = Board()

def draw_board():
screen.fill((255, 255, 255))

```
pygame.draw.line(screen, (0, 0, 0), (200, 0), (200, 600), LINE_WIDTH)
pygame.draw.line(screen, (0, 0, 0), (400, 0), (400, 600), LINE_WIDTH)
pygame.draw.line(screen, (0, 0, 0), (0, 200), (600, 200), LINE_WIDTH)
pygame.draw.line(screen, (0, 0, 0), (0, 400), (600, 400), LINE_WIDTH)

for row in range(3):
    for col in range(3):
        mark = board.board[row][col]

        if mark != " ":
            text = font.render(mark, True, (0, 0, 0))
            screen.blit(
                text,
                (col * 200 + 65, row * 200 + 35)
            )
```

def run_game():
running = True
player_turn = True

```
while running:
    draw_board()

    winner = board.winner()

    if winner or board.is_full():
        pygame.display.update()
        pygame.time.wait(3000)
        running = False

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and player_turn
        ):
            x, y = pygame.mouse.get_pos()

            row = y // 200
            col = x // 200

            if board.make_move(row, col, "X"):
                player_turn = False

    if not player_turn and not winner:
        move = best_move(board)

        if move:
            board.make_move(move[0], move[1], "O")

        player_turn = True

    pygame.display.update()

pygame.quit()
```

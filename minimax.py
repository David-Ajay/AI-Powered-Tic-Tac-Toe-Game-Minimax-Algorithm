from board import Board

def minimax(board, depth, maximizing):
winner = board.winner()

```
if winner == "O":
    return 1

if winner == "X":
    return -1

if board.is_full():
    return 0

if maximizing:
    best_score = -float("inf")

    for row, col in board.available_moves():
        board.board[row][col] = "O"
        score = minimax(board, depth + 1, False)
        board.board[row][col] = " "
        best_score = max(score, best_score)

    return best_score

else:
    best_score = float("inf")

    for row, col in board.available_moves():
        board.board[row][col] = "X"
        score = minimax(board, depth + 1, True)
        board.board[row][col] = " "
        best_score = min(score, best_score)

    return best_score
```

def best_move(board):
best_score = -float("inf")
move = None

```
for row, col in board.available_moves():
    board.board[row][col] = "O"
    score = minimax(board, 0, False)
    board.board[row][col] = " "

    if score > best_score:
        best_score = score
        move = (row, col)

return move
```

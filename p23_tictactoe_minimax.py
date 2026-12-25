WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]

def minimax(b, player):
    w = winner(b)
    if w:
        return (1 if w == "X" else -1), None
    if " " not in b:
        return 0, None
    results = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            score, _ = minimax(b, "O" if player == "X" else "X")
            b[i] = " "
            results.append((score, i))
    return (max if player == "X" else min)(results)

def show(b):
    for r in (0, 3, 6):
        print(" | ".join(b[r:r+3]))

board = [" "] * 9
while not winner(board) and " " in board:
    show(board)
    move = input("Your move (1-9): ")
    if not move.isdigit() or not 1 <= int(move) <= 9 or board[int(move)-1] != " ":
        print("Invalid move")
        continue
    board[int(move)-1] = "O"
    ai = minimax(board, "X")[1]
    if ai is not None and not winner(board):
        board[ai] = "X"
show(board)
print("Winner:", winner(board) or "Draw")

import math

board = [" "]*9

def show():
    print()
    for i in range(0,9,3):
        print(board[i], "|", board[i+1], "|", board[i+2])
    print()

def winner(p):
    win = [(0,1,2),(3,4,5),(6,7,8),
           (0,3,6),(1,4,7),(2,5,8),
           (0,4,8),(2,4,6)]
    for a,b,c in win:
        if board[a]==board[b]==board[c]==p:
            return True
    return False

def draw():
    return " " not in board

def minimax(ai):
    if winner("O"): return 1
    if winner("X"): return -1
    if draw(): return 0

    if ai:
        best = -math.inf
        for i in range(9):
            if board[i]==" ":
                board[i]="O"
                best = max(best, minimax(False))
                board[i]=" "
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i]==" ":
                board[i]="X"
                best = min(best, minimax(True))
                board[i]=" "
        return best

def ai_move():
    best = -math.inf
    move = 0
    for i in range(9):
        if board[i]==" ":
            board[i]="O"
            score = minimax(False)
            board[i]=" "
            if score > best:
                best = score
                move = i
    board[move]="O"

while True:
    show()
    pos = int(input("Enter position (1-9): ")) - 1
    board[pos]="X"

    if winner("X"):
        show()
        print("You Win!")
        break

    if draw():
        show()
        print("Draw!")
        break

    ai_move()

    if winner("O"):
        show()
        print("AI Wins!")
        break
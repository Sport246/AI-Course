import random
def display_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
def win(board, s):
    wins = [(0,1,2), (3,4,5), (6,7,8), 
            (0,3,6), (1,4,7), (2,5,8), 
            (0,4,8), (2,4,6)]
    return any(board [a] == board[b] == board[c] == s for a,b,c in wins)
def player_move(board, s):
    while True:
        try:
            move = int(input("Enter position: ")) -1
            if move in range(9) and board[move].isdigit():
                board[move] = s
                break
            print("Invalid!")
        except ValueError:
            print("Enter a number!")
def ai_move(board, ai, player):
    for s in [ai, player]:
        for i in range(9):
            if board[i].isdigit():
                temp = board.copy()
                temp[i] = s
                if win(temp, s):
                    board[i] = ai
                    return
    board[random.choice([i for i in range(9) if board[i].isdigit()])] = ai

def tic_tac_toe():
    name = input("Enter your name: ")
    while True:
        board = list("123456789")
        player = input("Choose X or O: ").upper()
        while player not in ["X", "O"]:
            player = input("Choose X or O: ").upper()

        ai = "O" if player == "X" else "X"

        while True:
            display_board(board)
            player_move(board, player)
            if win(board, player):
                display_board(board)
                print(name, "won!")
                break
            if all(not x.isdigit() for x in board):
                print("It is a tie!")
                break
            ai_move(board, ai, player)
            if win(board, ai):
                display_board(board)
                print("AI won!")
                break
            if all(not x.isdigit() for x in board):
                print("It is a tie!")
                break
        if input("PLay again? (yes/no): ").lower() != "yes":
            print("Too scared to play?")
            break
tic_tac_toe()
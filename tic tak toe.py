# Simple Tic-Tac-Toe Game

board = [" " for _ in range(9)]

def print_board():
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for cond in win_conditions:
        if all(board[i] == player for i in cond):
            return True
    return False

def tic_tac_toe():
    current_player = "X"

    for _ in range(9):
        print_board()
        move = int(input(f"Player {current_player}, choose a position (1-9): ")) - 1

        if board[move] != " ":
            print("That spot is taken! Try again.")
            continue

        board[move] = current_player

        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            return

        current_player = "O" if current_player == "X" else "X"

    print_board()
    print("It's a tie!")

tic_tac_toe()


board = [" "] * 9

wins = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
]

def show_board():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")
    print()

def check_winner():
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

def minimax(is_max):
    winner = check_winner()

    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if " " not in board:
        return 0

    if is_max:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "
        return best

    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "
        return best

def computer_move():
    best = -100
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best:
                best = score
                move = i

    board[move] = "O"
    print("Computer played!")

def play_game():
    print("Welcome to Tic-Tac-Toe!")
    print("You are X and the computer is O.")

    while True:
        show_board()

        try:
            move = int(input("Enter position (1-9): ")) - 1

            if move < 0 or move > 8 or board[move] != " ":
                print("Invalid position! Try again.")
                continue

        except ValueError:
            print("Enter a valid number!")
            continue

        board[move] = "X"

        if check_winner() == "X":
            show_board()
            print("Congratulations! You won!")
            break

        if " " not in board:
            show_board()
            print("It's a draw!")
            break

        computer_move()

        if check_winner() == "O":
            show_board()
            print("Computer wins! Better luck next time.")
            break

        if " " not in board:
            show_board()
            print("It's a draw!")
            break

play_game()

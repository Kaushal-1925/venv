
def print_board(board):
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")


def check_winner(board):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


def minimax(board, is_max, alpha, beta):
    winner = check_winner(board)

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
                score = minimax(board, False, alpha, beta)
                board[i] = " "

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:
        best = 100

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True, alpha, beta)
                board[i] = " "

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


def computer_move(board):
    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False, -100, 100)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"


def play_game():
    board = [" "] * 9

    print("Positions:")
    print("1 | 2 | 3")
    print("---------")
    print("4 | 5 | 6")
    print("---------")
    print("7 | 8 | 9")

    while True:
        print("\nCurrent Board:")
        print_board(board)

        move = int(input("\nEnter your position (1-9): ")) - 1

        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move! Try again.")
            continue

        board[move] = "X"

        print("\nAfter Human Move:")
        print_board(board)

        if check_winner(board) == "X":
            print("Result: Win")
            break

        if " " not in board:
            print("Result: Draw")
            break

        computer_move(board)

        print("\nAfter Computer Move:")
        print_board(board)

        if check_winner(board) == "O":
            print("Result: Lose")
            break

        if " " not in board:
            print("Result: Draw")
            break


play_game()

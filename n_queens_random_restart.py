
import random

def heuristic(board):
    n = len(board)
    attacks = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks


def hill_climbing(board):
    n = len(board)

    while True:
        current = heuristic(board)

        print("Board:", board, "Heuristic:", current)

        if current == 0:
            return board

        found = False

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    new_board = board.copy()
                    new_board[col] = row

                    if heuristic(new_board) < current:
                        board = new_board
                        found = True
                        break

            if found:
                break

        if not found:
            return None


def random_restart(n):
    for restart in range(100):
        print("\nRestart:", restart + 1)

        board = [random.randint(0, n - 1) for i in range(n)]

        result = hill_climbing(board)

        if result is not None:
            print("\nSolution Found:", result)
            return

    print("Solution Not Found!")


n = int(input("Enter N: "))
random_restart(n)


import random

def heuristic(board):
    n = len(board)
    attacks = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks


def stochastic_hill_climbing(board):
    n = len(board)

    while True:
        current = heuristic(board)
        print("Board:", board, "Heuristic:", current)

        if current == 0:
            print("Solution Found!")
            return

        neighbours = []

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    new_board = board.copy()
                    new_board[col] = row

                    if heuristic(new_board) < current:
                        neighbours.append(new_board)

        if not neighbours:
            print("Local Minimum Reached!")
            return

        board = random.choice(neighbours)


n = int(input("Enter N: "))
board = [random.randint(0, n - 1) for i in range(n)]

stochastic_hill_climbing(board)

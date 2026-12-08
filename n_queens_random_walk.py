
import random

def heuristic(board):
    n = len(board)
    attacks = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks


def random_walk(board):
    n = len(board)
    max_steps = 10000

    for step in range(max_steps):
        current = heuristic(board)

        print("Step:", step, "Board:", board, "Heuristic:", current)

        if current == 0:
            print("Solution Found!")
            return

        col = random.randint(0, n - 1)
        row = random.randint(0, n - 1)

        board[col] = row

    print("Solution Not Found!")


n = int(input("Enter N: "))
board = [random.randint(0, n - 1) for i in range(n)]

random_walk(board)

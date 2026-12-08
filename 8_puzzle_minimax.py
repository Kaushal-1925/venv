
def heuristic(state, goal):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            j = goal.index(state[i])
            distance += abs(i//3 - j//3) + abs(i%3 - j%3)

    return distance


def get_moves(state):
    moves = []
    pos = state.index(0)

    for move in [-3, 3, -1, 1]:
        new_pos = pos + move

        if 0 <= new_pos < 9:
            if move == -1 and pos % 3 == 0:
                continue
            if move == 1 and pos % 3 == 2:
                continue

            new_state = state.copy()
            new_state[pos], new_state[new_pos] = new_state[new_pos], new_state[pos]
            moves.append(new_state)

    return moves


def minimax(state, depth, is_max, goal):
    if state == goal:
        return 100

    if depth == 0:
        return -heuristic(state, goal)

    moves = get_moves(state)

    if is_max:
        best = -1000

        for move in moves:
            score = minimax(move, depth-1, False, goal)
            best = max(best, score)

        return best

    else:
        best = 1000

        for move in moves:
            score = minimax(move, depth-1, True, goal)
            best = min(best, score)

        return best


def solve(start, goal):
    state = start.copy()
    path = [state.copy()]
    depth = 3
    iterations = 0

    while state != goal and iterations < 100:
        best_score = -1000
        best_move = None

        for move in get_moves(state):
            score = minimax(move, depth-1, False, goal)

            if score > best_score:
                best_score = score
                best_move = move

        if best_move is None:
            break

        state = best_move
        path.append(state.copy())
        iterations += 1

        print("Iteration:", iterations)
        print("Heuristic:", heuristic(state, goal))

    if state == goal:
        print("\nGoal Reached!")
        print("Number of moves:", len(path)-1)

        for i, s in enumerate(path):
            print("\nStep", i)
            for j in range(0, 9, 3):
                print(s[j:j+3])
    else:
        print("Goal not reached. Search limit exceeded.")

    print("Iterations:", iterations)


start = []

print("Enter initial state (0 for blank):")
for i in range(3):
    start.extend(map(int, input().split()))

goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

print("\nInitial State:")
for i in range(0, 9, 3):
    print(start[i:i+3])

print("\nGoal State:")
for i in range(0, 9, 3):
    print(goal[i:i+3])

solve(start, goal)


def heuristic(state, goal):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            j = goal.index(state[i])

            distance += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)

    return distance


def get_neighbours(state):
    neighbours = []
    pos = state.index(0)

    moves = [-3, 3, -1, 1]

    for move in moves:
        new_pos = pos + move

        if 0 <= new_pos < 9:
            if move == -1 and pos % 3 == 0:
                continue
            if move == 1 and pos % 3 == 2:
                continue

            new_state = state.copy()
            new_state[pos], new_state[new_pos] = new_state[new_pos], new_state[pos]

            neighbours.append(new_state)

    return neighbours


def print_state(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def local_beam_search(start, goal, k):
    beam = [start]
    visited = {tuple(start)}
    iterations = 0
    parents = {tuple(start): None}

    while beam:
        iterations += 1
        print("Iteration:", iterations)

        candidates = []

        for state in beam:
            print("Current State:", state)
            print("Heuristic:", heuristic(state, goal))

            if state == goal:
                path = []
                current = tuple(state)

                while current is not None:
                    path.append(list(current))
                    current = parents[current]

                path.reverse()

                print("\nSolution Found!")
                print("Number of Iterations:", iterations)
                print("Solution Path:")

                for s in path:
                    print_state(s)

                return

            for neighbour in get_neighbours(state):
                t = tuple(neighbour)

                if t not in visited:
                    visited.add(t)
                    parents[t] = tuple(state)
                    candidates.append(neighbour)

        candidates.sort(key=lambda x: heuristic(x, goal))
        beam = candidates[:k]

    print("Goal not reachable!")
    print("Number of Iterations:", iterations)


start = []

print("Enter Initial State (0 represents blank):")

for i in range(3):
    row = list(map(int, input().split()))
    start.extend(row)

goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

k = int(input("Enter beam width (k): "))

print("\nInitial State:")
print_state(start)

print("Goal State:")
print_state(goal)

local_beam_search(start, goal, k)

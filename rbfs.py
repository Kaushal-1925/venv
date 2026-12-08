
def rbfs(graph, h, node, goal, g, path, f_limit, f_node, count):

    count[0] += 1

    print("\nIteration:", count[0])
    print("Current Node:", node)
    print("Path:", path)
    print("g:", g, "h:", h[node], "f:", f_node)
    print("F Limit:", f_limit)

    if node == goal:
        return (path, g), f_node

    successors = []

    for neighbour, cost in graph[node]:
        if neighbour not in path:
            new_g = g + cost
            new_f = max(new_g + h[neighbour], f_node)

            successors.append(
                (new_f, neighbour, new_g, path + [neighbour])
            )

            print("Generated:", neighbour, "g:", new_g,
                  "h:", h[neighbour], "f:", new_f)

    if not successors:
        return None, float('inf')

    while True:
        successors.sort()

        best = successors[0]

        if best[0] > f_limit:
            print("Backtracking from", node)
            return None, best[0]

        alternative = successors[1][0] if len(successors) > 1 else float('inf')

        print("Best Node:", best[1])
        print("Alternative Cost:", alternative)

        result, new_f = rbfs(
            graph, h, best[1], goal,
            best[2], best[3],
            min(f_limit, alternative), best[0], count
        )

        if result is not None:
            return result, new_f

        successors[0] = (new_f, best[1], best[2], best[3])


def rbfs_start(graph, h, start, goal):

    count = [0]

    result, cost = rbfs(
        graph, h, start, goal,
        0, [start], float('inf'), h[start], count
    )

    if result is not None:
        path, total_cost = result
        print("\nOptimal Path:", path)
        print("Total Cost:", total_cost)
    else:
        print("Goal not reachable")


graph = {}

n = int(input("Enter number of vertices: "))

for i in range(n):
    node = input("Enter vertex: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    u, v, w = input("Enter edge (u v cost): ").split()
    w = int(w)

    graph[u].append((v, w))
    graph[v].append((u, w))

h = {}

print("\nEnter heuristic values:")

for node in graph:
    h[node] = int(input("h(" + node + "): "))

start = input("Enter source: ")
goal = input("Enter goal: ")

rbfs_start(graph, h, start, goal)

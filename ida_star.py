
def ida_search(graph, h, node, goal, g, limit, path):

    f = g + h[node]

    print("Visiting:", node, "Path:", path,
          "g:", g, "h:", h[node], "f:", f)

    if f > limit:
        print("Pruned:", node, "f =", f, "> limit =", limit)
        return None, f

    if node == goal:
        return (path, g), f

    minimum = float('inf')

    for neighbour, cost in graph[node]:
        if neighbour not in path:
            result, new_f = ida_search(
                graph, h, neighbour, goal,
                g + cost, limit, path + [neighbour]
            )

            if result is not None:
                return result, new_f

            minimum = min(minimum, new_f)

    return None, minimum


def ida_star(graph, h, start, goal):

    limit = h[start]

    while True:
        print("\nThreshold:", limit)

        result, new_limit = ida_search(
            graph, h, start, goal, 0, limit, [start]
        )

        if result is not None:
            path, cost = result
            print("\nOptimal Path:", path)
            print("Total Cost:", cost)
            return

        if new_limit == float('inf'):
            print("Goal not reachable")
            return

        print("Increasing Threshold:", new_limit)
        limit = new_limit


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

ida_star(graph, h, start, goal)

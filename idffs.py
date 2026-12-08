
def dls(graph, node, goal, limit, path):
    print("Visiting:", node, "Depth:", limit)

    if node == goal:
        print("Path Found:", path)
        return True

    if limit <= 0:
        return False

    for neighbour in graph[node]:
        if neighbour not in path:
            if dls(graph, neighbour, goal, limit - 1, path + [neighbour]):
                return True

    return False


def iddfs(graph, start, goal):
    for depth in range(len(graph)):
        print("\nDepth Limit:", depth)

        if dls(graph, start, goal, depth, [start]):
            return

    print("Goal not reachable")


graph = {}

n = int(input("Enter number of vertices: "))

for i in range(n):
    node = input("Enter vertex: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    u, v = input("Enter edge (u v): ").split()

    graph[u].append(v)
    graph[v].append(u)

start = input("Enter start node: ")
goal = input("Enter goal node: ")

iddfs(graph, start, goal)

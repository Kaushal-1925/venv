
def ucs(graph, start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        pq.sort()
        cost, node, path = pq.pop(0)

        print("Current Path:", path, "Cost:", cost)

        if node == goal:
            print("Optimal Path:", path)
            print("Total Cost:", cost)
            return

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    pq.append((cost + weight, neighbour, path + [neighbour]))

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

start = input("Enter start node: ")
goal = input("Enter goal node: ")

ucs(graph, start, goal)

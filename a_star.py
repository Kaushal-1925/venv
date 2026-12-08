
def astar(graph, h, start, goal):
    pq = [(h[start], 0, start, [start])]
    visited = {}
    iteration = 0

    while pq:
        pq.sort()
        f, g, node, path = pq.pop(0)

        if node in visited and visited[node] <= g:
            continue

        visited[node] = g
        iteration += 1

        print("\nIteration:", iteration)
        print("Current Node:", node)
        print("Path:", path)
        print("g(n):", g, "h(n):", h[node], "f(n):", f)

        if node == goal:
            print("\nOptimal Path:", path)
            print("Total Cost:", g)
            return

        for neighbour, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + h[neighbour]

            if neighbour not in visited or new_g < visited[neighbour]:
                pq.append((new_f, new_g, neighbour, path + [neighbour]))

                print("Updated:", neighbour,
                      "g =", new_g,
                      "h =", h[neighbour],
                      "f =", new_f)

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

astar(graph, h, start, goal)

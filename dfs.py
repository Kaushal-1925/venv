def dfs(graph, start, visited):
    if start not in visited:
        print(start, end=" ")
        visited.add(start)

        for neighbour in graph[start]:
            dfs(graph, neighbour, visited)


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

start = input("Enter starting vertex: ")

visited = set()

print("DFS Traversal:")
dfs(graph, start, visited)

def dfs(graph, node, visited):

    visited.add(node)

    print(node, end=" ")

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)


graph = {}

n = int(input("Enter number of vertices: "))

for i in range(n):
    vertex = input("Enter vertex name: ")
    graph[vertex] = []

e = int(input("Enter number of edges: "))

print("Enter edges (vertex1 vertex2):")

for i in range(e):
    v1, v2 = input().split()

    graph[v1].append(v2)
    graph[v2].append(v1)

start = input("Enter starting vertex for DFS: ")

visited = set()

print("DFS Traversal:")
dfs(graph, start, visited)
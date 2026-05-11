from collections import deque

def bfs(graph, start):

    visited = set()

    queue = deque([start])

    visited.add(start)

    while queue:

        node = queue.popleft()

        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(neighbour)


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


start = input("Enter starting vertex for BFS: ")

print("BFS Traversal:")

bfs(graph, start)
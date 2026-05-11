graph = {}

vertices = int(input("Enter number of vertices: "))

for i in range(vertices):

    vertex = input("Enter vertex name: ")

    graph[vertex] = {}


edges = int(input("Enter number of edges: "))

for i in range(edges):

    u, v, w = input("Enter edge and weight: ").split()

    graph[u][v] = int(w)

    graph[v][u] = int(w)


start = input("Enter starting vertex: ")

visited = [start]

total = 0

print("Minimum Spanning Tree:")

while len(visited) < len(graph):

    minEdge = None

    for v in visited:

        for nbr in graph[v]:

            if nbr not in visited:

                if minEdge is None or graph[v][nbr] < minEdge[2]:

                    minEdge = (v, nbr, graph[v][nbr])

    print(minEdge[0], "-", minEdge[1], "=", minEdge[2])

    total += minEdge[2]

    visited.append(minEdge[1])


print("Total Cost =", total)
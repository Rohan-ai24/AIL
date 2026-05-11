graph = {}

vertices = int(input("Enter number of vertices: "))

for i in range(vertices):

    vertex = input("Enter vertex name: ")

    graph[vertex] = []


edges = int(input("Enter number of edges: "))

for i in range(edges):

    u, v, w = input("Enter edge and weight: ").split()

    graph[u].append((v, int(w)))

    graph[v].append((u, int(w)))


source = input("Enter source vertex: ")

distance = {}

visited = []

for vertex in graph:

    distance[vertex] = 9999

distance[source] = 0


while len(visited) < vertices:

    min_vertex = None

    for vertex in graph:

        if vertex not in visited:

            if min_vertex is None or distance[vertex] < distance[min_vertex]:

                min_vertex = vertex

    visited.append(min_vertex)

    for neighbour, weight in graph[min_vertex]:

        if distance[min_vertex] + weight < distance[neighbour]:

            distance[neighbour] = distance[min_vertex] + weight


print("Shortest Distances from Source:")

for vertex in distance:

    print(source, "to", vertex, "=", distance[vertex])
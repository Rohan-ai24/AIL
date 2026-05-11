parent = {}

def find(i):

    while parent[i] != i:

        i = parent[i]

    return i


def union(x, y):

    a = find(x)

    b = find(y)

    parent[a] = b


vertices = int(input("Enter number of vertices: "))

edges = int(input("Enter number of edges: "))

graph = []

for i in range(edges):

    u, v, w = input("Enter edge and weight: ").split()

    graph.append((int(w), u, v))

    if u not in parent:
        parent[u] = u

    if v not in parent:
        parent[v] = v


graph.sort()

mst_cost = 0

print("Minimum Spanning Tree:")

for edge in graph:

    w, u, v = edge

    if find(u) != find(v):

        union(u, v)

        print(u, "-", v, "=", w)

        mst_cost += w


print("Total Cost =", mst_cost)

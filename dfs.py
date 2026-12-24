
graph = {}

n = int(input("Enter number of vertices: "))

for i in range(n):
    vertex = input("Enter vertex name: ")
    graph[vertex] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    u, v = input("Enter edge: ").split()

    graph[u].append(v)
    graph[v].append(u)

start = input("Enter starting vertex: ")

visited = set()
stack = [start]

print("DFS Traversal:")

while stack:
    vertex = stack.pop()

    if vertex not in visited:
        visited.add(vertex)
        print(vertex, end=" ")

        for neighbour in reversed(graph[vertex]):
            if neighbour not in visited:
                stack.append(neighbour)

print()

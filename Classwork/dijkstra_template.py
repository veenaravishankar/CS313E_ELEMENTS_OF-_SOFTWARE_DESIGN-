import heapq


def relax(u, v, weight, distance, predecessor, queue):
	pass

def dijkstra(graph, source):
	pass


# For example, (2, 10) means there is an edge from vertex 1 to vertex 2
# with weight 10. Vertex 2 has no outgoing edges.
graph = {
    "s": [
        ("t", 10),
        ("y", 5),
    ],
    "t": [
        ("x", 1),
        ("y", 2),
    ],
    "x": [
        ("z", 4),
    ],
    "y": [
        ("t", 3),
        ("x", 9),
        ("z", 2),
    ],
    "z": [
        ("s", 7),
        ("x", 6),
    ],
}

distance, predecessor = dijkstra(graph, "s")

print(distance)
print(predecessor)
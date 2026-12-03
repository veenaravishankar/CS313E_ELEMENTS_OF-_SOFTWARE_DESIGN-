import heapq


def relax(u, v, weight, distance, predecessor, queue):
    # Find the distance from the source to v if we go through u.
    new_distance = distance[u]+weight

    if new_distance < distance[v]:
        distance[v] = new_distance
        predecessor[v] = u

    #reupdate the heap-min priority queue
    new_entry = (new_distance,v)
    heapq.heappush(queue,new_entry)



def dijkstra(graph, source):
    # graph[u] is a list of (neighbor, edge_weight) pairs.
    # Use integer vertex labels and include every vertex as a key.
    # All edge weights must be nonnegative.

    # INITIALIZE-SINGLE-SOURCE
    # distance stores the best distance found so far for each vertex.
    # predecessor stores the previous vertex on that route.
    distance = {}
    predecessor = {}

    for vertex in graph:
        distance[vertex] = float('inf')
        predecessor[vertex] = None

    distance[source] = 0

    #init our set and queue
    queue = [(0,source)]

    while queue:
        popped_distance,u = heapq.heappop(queue)

        if popped_distance> distance[u]:
            continue

        for v,weight in graph[u]:
            relax(u,v,weight,distance,predecessor,queue)

    return distance,predecessor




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
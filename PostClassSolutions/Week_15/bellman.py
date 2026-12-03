def relax(u, v, weight, distance, predecessor):
    #calculate the distance from the source to v through u
    new_distance = distance[u] + weight

    if new_distance < distance[v]:
        distance[v] = new_distance
        predecessor[v] = u


def bellman_ford(graph, source):
    # INITIALIZE-SINGLE-SOURCE
    distance = {}
    predecessor = {}

    for vertex in graph:
        distance[vertex] = float('inf')
        predecessor[vertex] = None

    #init distance to src as 0
    distance[source] = 0

    num_of_passes = len(graph) - 1

    for pass_num in range(1, num_of_passes+1):
        for u in graph:
            for v,weight in graph[u]:
                relax(u,v,weight,distance,predecessor)

    for u in graph:
        for v, weight in graph[u]:
            new_dist = distance[u] + weight

            if new_dist < distance[v]:
                return False,distance,predecessor

    return True,distance,predecessor






graph = {
    "s": [
        ("t", 6),
        ("y", 7),
    ],
    "t": [
        ("x", 5),
        ("y", 8),
        ("z", -4),
    ],
    "x": [
        ("t", -2),
    ],
    "y": [
        ("x", -3),
        ("z", 9),
    ],
    "z": [
        ("s", 2),
        ("x", 7),
    ],
}

success, distance, predecessor = bellman_ford(graph, "s")

print(success)

if success:
    print(distance)
    print(predecessor)
else:
    print("A negative-weight cycle is reachable from the source.")
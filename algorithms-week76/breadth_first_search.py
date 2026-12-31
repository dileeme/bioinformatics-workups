from collections import defaultdict, deque

def bfs_distances(n, edges):
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)

    dist = [-1] * (n + 1)
    dist[1] = 0
    queue = deque([1])
    while queue:
        node = queue.popleft()
        for neighbor in adj[node]:
            if dist[neighbor] == -1:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist[1:]

n = 6
edges = [(4, 6), (6, 5), (4, 3), (3, 5), (2, 1), (1, 4), (4, 2)]

print(" ".join(str(d) for d in bfs_distances(n, edges)))

from collections import deque

def apply_reversal(perm, i, j):
    new_perm = list(perm)
    new_perm[i:j + 1] = reversed(new_perm[i:j + 1])
    return tuple(new_perm)

def sort_by_reversals(start, target):
    start, target = tuple(start), tuple(target)
    if start == target:
        return []
    n = len(start)
    visited = {start: None}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for i in range(n):
            for j in range(i + 1, n):
                nxt = apply_reversal(current, i, j)
                if nxt not in visited:
                    visited[nxt] = (current, i, j)
                    if nxt == target:
                        queue.clear()
                        break
                    queue.append(nxt)
            else:
                continue
            break

    path = []
    node = target
    while visited[node] is not None:
        prev, i, j = visited[node]
        path.append((i + 1, j + 1))
        node = prev
    path.reverse()
    return path

start = [1, 3, 4, 2, 5]
target = [1, 2, 3, 4, 5]

reversals = sort_by_reversals(start, target)
print(len(reversals))
for i, j in reversals:
    print(i, j)

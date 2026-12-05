from collections import Counter

def solve_turnpike(distances):
    multiset = Counter(distances)
    width = max(multiset)
    points = {0, width}
    multiset[width] -= 1
    if multiset[width] == 0:
        del multiset[width]

    def place(remaining):
        if not remaining:
            return True
        y = max(remaining)
        for candidate in (y, width - y):
            deltas = [abs(candidate - p) for p in points]
            if all(remaining[d] > 0 for d in deltas):
                for d in deltas:
                    remaining[d] -= 1
                    if remaining[d] == 0:
                        del remaining[d]
                points.add(candidate)
                if place(remaining):
                    return True
                points.discard(candidate)
                for d in deltas:
                    remaining[d] += 1
        return False

    place(multiset)
    return sorted(points)

true_points = [0, 2, 4, 7]
distances = [abs(a - b) for i, a in enumerate(true_points) for b in true_points[i + 1:]]

reconstructed = solve_turnpike(distances)
print(" ".join(map(str, reconstructed)))

def find_zero_triple(values):
    indexed = sorted(range(len(values)), key=lambda i: values[i])
    for pos, i in enumerate(indexed):
        target = -values[i]
        lo, hi = pos + 1, len(indexed) - 1
        while lo < hi:
            j, k = indexed[lo], indexed[hi]
            total = values[j] + values[k]
            if total == target:
                return sorted([i + 1, j + 1, k + 1])
            if total < target:
                lo += 1
            else:
                hi -= 1
    return None

arrays = [
    [1, 4, -5, 2, -3],
    [10, -3, -7, 2, 1],
    [1, 2, 3, 4, 5],
]

for values in arrays:
    triple = find_zero_triple(values)
    print(" ".join(map(str, triple)) if triple else -1)

def expected_dominant_offspring(counts):
    probabilities = [1, 1, 1, 0.75, 0.5, 0]
    return 2 * sum(c * p for c, p in zip(counts, probabilities))

counts = [1, 0, 0, 1, 0, 1]

print(expected_dominant_offspring(counts))

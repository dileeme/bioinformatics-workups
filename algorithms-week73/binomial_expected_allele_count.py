def expected_allele_counts(n, probabilities):
    return [n * p for p in probabilities]

n = 7
probabilities = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]

result = expected_allele_counts(n, probabilities)

print(" ".join(f"{value:.3f}" for value in result))

def prob_dominant_phenotype(k, m, n):
    total = k + m + n
    pairs = total * (total - 1)
    prob_recessive = (n * (n - 1) + n * m + 0.25 * m * (m - 1)) / pairs
    return 1 - prob_recessive

k, m, n = 2, 2, 2

print(f"{prob_dominant_phenotype(k, m, n):.5f}")

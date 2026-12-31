from math import comb, log10

def sibling_log_probabilities(n):
    total = 2 * n
    p = 0.5
    probs = []
    for k in range(1, total + 1):
        tail = sum(comb(total, i) * p ** total for i in range(k, total + 1))
        probs.append(log10(tail))
    return probs

n = 1

print(" ".join(f"{x:.3f}" for x in sibling_log_probabilities(n)))

from math import perm

def partial_permutations_mod(n, k, mod=1_000_000):
    return perm(n, k) % mod

n, k = 21, 7

print(partial_permutations_mod(n, k))

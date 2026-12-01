from itertools import product

def enumerate_kmers(alphabet, n):
    return ["".join(p) for p in product(alphabet, repeat=n)]

alphabet = ["A", "C", "G", "T"]
n = 2

for kmer in enumerate_kmers(alphabet, n):
    print(kmer)

from itertools import product

def kmer_composition(text, k=4):
    kmers = ["".join(p) for p in product("ACGT", repeat=k)]
    counts = {kmer: 0 for kmer in kmers}
    for i in range(len(text) - k + 1):
        sub = text[i:i + k]
        if sub in counts:
            counts[sub] += 1
    return [counts[kmer] for kmer in kmers]

text = "CTTCGAAAGTTTGGGCCGAGTCTTACAGTCGGT"

print(" ".join(str(c) for c in kmer_composition(text)))

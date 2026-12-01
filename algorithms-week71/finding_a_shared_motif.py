def parse_fasta(text):
    sequences = []
    for line in text.strip().splitlines():
        if line.startswith(">"):
            sequences.append("")
        else:
            sequences[-1] += line.strip()
    return sequences

def longest_common_substring(sequences):
    shortest = min(sequences, key=len)
    best = ""
    for i in range(len(shortest)):
        for j in range(i + len(best) + 1, len(shortest) + 1):
            candidate = shortest[i:j]
            if all(candidate in seq for seq in sequences):
                best = candidate
    return best

fasta = """
>Rosalind_1
GATTACA
>Rosalind_2
TAGACCA
>Rosalind_3
ATACA
"""

sequences = parse_fasta(fasta)

print(longest_common_substring(sequences))

def parse_fasta(text):
    sequences = {}
    label = None
    for line in text.strip().splitlines():
        if line.startswith(">"):
            label = line[1:].strip()
            sequences[label] = ""
        else:
            sequences[label] += line.strip()
    return sequences

def longest_common_substring(s, t):
    dp = [[0] * (len(t) + 1) for _ in range(len(s) + 1)]
    best_len, best_end = 0, 0
    for i in range(1, len(s) + 1):
        for j in range(1, len(t) + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                if dp[i][j] > best_len:
                    best_len, best_end = dp[i][j], i
    return s[best_end - best_len:best_end]

def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

def count_occurrences(sequence, repeat, max_mismatches=3):
    length = len(repeat)
    return sum(
        1 for i in range(len(sequence) - length + 1)
        if hamming(sequence[i:i + length], repeat) <= max_mismatches
    )

fasta = """
>Rosalind_12
TATAGGCAACGACATGTGCGAAGCCCAATAAACCACTCTGACTGGCCGAATAGGCGACCCTTGCGACAAAGCCCAATAAACCACGCTGACAGGCCGAATAGGTGACGCTTTCGCCGTTGCC
>Rosalind_37
TAAACCTATTTGAAGGAGTCTAGCAAAGCCCAATAAACCACTCTGACTGGCCGAATAGGCCGCAGTAAGGCACAATACCTCGTCCGTG
"""

sequences = list(parse_fasta(fasta).values())
s, t = sequences

repeat = longest_common_substring(s, t)
print(count_occurrences(s, repeat), count_occurrences(t, repeat))

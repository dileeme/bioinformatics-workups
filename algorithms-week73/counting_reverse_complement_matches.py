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

def reverse_complement(dna):
    complement_map = {"A": "T", "T": "A", "C": "G", "G": "C"}
    return "".join(complement_map[base] for base in reversed(dna))

def count_self_reverse_complements(sequences):
    return sum(1 for dna in sequences if dna == reverse_complement(dna))

fasta = """
>Rosalind_1
ATAT
>Rosalind_2
GCATA
"""

sequences = list(parse_fasta(fasta).values())
print(count_self_reverse_complements(sequences))

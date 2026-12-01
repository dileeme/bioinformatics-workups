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

def overlap_graph(sequences, k=3):
    edges = []
    labels = list(sequences)
    for s in labels:
        for t in labels:
            if s == t:
                continue
            if sequences[s][-k:] == sequences[t][:k]:
                edges.append((s, t))
    return edges

fasta = """
>Rosalind_0498
AAATAAA
>Rosalind_2391
AAATTTT
>Rosalind_2323
AAATTTT
>Rosalind_0442
TTTTCCC
>Rosalind_5013
AAATCCC
"""

sequences = parse_fasta(fasta)

for s, t in overlap_graph(sequences):
    print(f"{s} {t}")

from collections import defaultdict

def build_debruijn_edges(reads):
    edges = defaultdict(list)
    for read in reads:
        edges[read[:-1]].append(read[1:])
    return edges

def eulerian_circuit(edges, start):
    remaining = {node: list(targets) for node, targets in edges.items()}
    stack = [start]
    circuit = []
    while stack:
        node = stack[-1]
        if remaining.get(node):
            stack.append(remaining[node].pop())
        else:
            circuit.append(stack.pop())
    circuit.reverse()
    return circuit

def assemble_circular_genome(reads):
    edges = build_debruijn_edges(reads)
    circuit = eulerian_circuit(edges, reads[0][:-1])
    return "".join(node[0] for node in circuit[:-1])

reads = ["AGC", "GCA", "CAG", "AGT", "GTA", "TAG", "AGC", "GCA", "CAT", "ATT", "TTA", "TAG"]

print(assemble_circular_genome(reads))

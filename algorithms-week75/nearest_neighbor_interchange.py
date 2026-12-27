def parse_edges(lines):
    adjacency = {}
    for line in lines:
        u, v = line.split("->")
        adjacency.setdefault(u, []).append(v)
    return adjacency

def nearest_neighbor_interchange(a, b, adjacency):
    w, x = [n for n in adjacency[a] if n != b]
    y, z = [n for n in adjacency[b] if n != a]

    def build_tree(moved_to_a, stayed_with_b):
        tree = {node: list(neighbors) for node, neighbors in adjacency.items()}
        tree[a] = [w, moved_to_a, b]
        tree[b] = [x, stayed_with_b, a]
        tree[x] = [b if n == a else n for n in tree[x]]
        tree[moved_to_a] = [a if n == b else n for n in tree[moved_to_a]]
        return tree

    return build_tree(y, z), build_tree(z, y)

def format_tree(tree):
    return [f"{u}->{v}" for u in tree for v in tree[u]]

edge = "5 4"
edges = [
    "TCGGTAATTAAG->4",
    "CCTGCTTCCTCG->4",
    "CATCATAGTCTC->5",
    "ATAGAGGACCTA->5",
    "4->TCGGTAATTAAG",
    "4->CCTGCTTCCTCG",
    "4->5",
    "5->CATCATAGTCTC",
    "5->ATAGAGGACCTA",
    "5->4",
]

a, b = edge.split()
adjacency = parse_edges(edges)
tree1, tree2 = nearest_neighbor_interchange(a, b, adjacency)

for tree in (tree1, tree2):
    for line in format_tree(tree):
        print(line)
    print()

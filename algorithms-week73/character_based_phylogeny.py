def canonical_side(row, taxa, reference):
    ones = frozenset(taxa[i] for i, bit in enumerate(row) if bit == "1")
    return ones if reference not in ones else frozenset(taxa) - ones

def build_tree(taxa, rows):
    universe = frozenset(taxa)
    reference = taxa[0]
    clusters = {frozenset([t]) for t in taxa}
    clusters.add(universe)
    for row in rows:
        clusters.add(canonical_side(row, taxa, reference))

    ordered = sorted(clusters, key=len, reverse=True)
    children = {c: [] for c in ordered}
    inserted = []
    for cluster in ordered:
        parent = None
        for candidate in inserted:
            if cluster < candidate and (parent is None or len(candidate) < len(parent)):
                parent = candidate
        if parent is not None:
            children[parent].append(cluster)
        inserted.append(cluster)

    def to_newick(cluster):
        if len(cluster) == 1:
            return next(iter(cluster))
        return "(" + ",".join(to_newick(child) for child in children[cluster]) + ")"

    return to_newick(universe) + ";"

taxa = ["cat", "dog", "elephant", "mouse", "rabbit", "rat"]
rows = [
    "100010",
    "001101",
    "001100",
]

print(build_tree(taxa, rows))

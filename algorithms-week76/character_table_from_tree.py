def parse_newick(s):
    s = s.strip().rstrip(";")
    pos = 0

    def parse_clade():
        nonlocal pos
        if s[pos] == "(":
            pos += 1
            children = [parse_clade()]
            while s[pos] == ",":
                pos += 1
                children.append(parse_clade())
            pos += 1
            return children
        start = pos
        while pos < len(s) and s[pos] not in ",()":
            pos += 1
        return s[start:pos]

    return parse_clade()

def leaves_of(node):
    if isinstance(node, str):
        return {node}
    result = set()
    for child in node:
        result |= leaves_of(child)
    return result

def character_table(tree):
    all_leaves = sorted(leaves_of(tree))
    n = len(all_leaves)
    rows = []

    def collect(node):
        if isinstance(node, str):
            return
        for child in node:
            clade = leaves_of(child)
            if 2 <= len(clade) <= n - 2:
                row = "".join("1" if leaf in clade else "0" for leaf in all_leaves)
                rows.append(row)
            collect(child)

    collect(tree)
    return rows

newick = "(dog,((elephant,mouse),robot),cat);"
tree = parse_newick(newick)

for row in character_table(tree):
    print(row)

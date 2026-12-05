def color_tree(n, edges, colors):
    children = {i: [] for i in range(n)}
    for parent, child in edges:
        children[parent].append(child)

    node_color = dict(colors)

    def is_ripe(node):
        if node in node_color:
            return False
        return all(child in node_color for child in children[node])

    gray_nodes = [node for node in range(n) if node not in node_color]
    while gray_nodes:
        ripe = [node for node in gray_nodes if is_ripe(node)]
        for node in ripe:
            child_colors = {node_color[child] for child in children[node]}
            node_color[node] = child_colors.pop() if len(child_colors) == 1 else "purple"
        gray_nodes = [node for node in gray_nodes if node not in node_color]

    return node_color

edges = [
    (3, 0), (3, 1), (4, 2), (4, 3), (5, 4),
]
leaf_colors = {0: "red", 1: "red", 2: "blue"}

colors = color_tree(6, edges, leaf_colors)
for node in range(6):
    print(node, colors[node])

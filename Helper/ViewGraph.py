def save():
    from graphviz import Source

    src = Source.from_file("../lldgraph.dot")
    src.view()

def view():
    import networkx as nx
    from pyvis.network import Network
    import math

    # --- Circular layout helper ---
    def circular_layout(nodes, radius=300, center=(0, 0)):
        n = len(nodes)
        cx, cy = center
        positions = {}
        for i, node in enumerate(nodes):
            angle = 2 * math.pi * i / n
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            positions[node] = (x, y)
        return positions

    # Load full graph
    full_graph = nx.drawing.nx_pydot.read_dot("../lldgraph.dot")

    # Build directed graph with node labels
    G = nx.DiGraph()
    for node, data in full_graph.nodes(data=True):
        G.add_node(int(node), label=data.get('label', str(node)).strip('"'))

    for u, v, data in full_graph.edges(data=True):
        weight = int(data.get('label', '0').strip('"'))
        G.add_edge(int(u), int(v), weight=weight)

    # --- Filter subset of nodes ---
    colors = [
        "#FF9568",
        "#FD5F5F",
        "#62D2FB",
        "#FFDE4C",
        "#FFA750",
        "#6BFE58",
        "#6557FD"
    ]
    selected_nodes = [1, 2, 4, 7, 10, 15, 16]
    H = G.subgraph(selected_nodes).copy()

    # --- Circular positions ---
    positions = circular_layout(H.nodes(), radius=300)

    # Attach color and positions to nodes
    for i, node in enumerate(H.nodes()):
        color = colors[i % len(colors)]
        x, y = positions[node]
        H.nodes[node]['pos'] = f"{x},{y}!"
        H.nodes[node]['color'] = color  # outline
        H.nodes[node]['fillcolor'] = color
        H.nodes[node]['style'] = 'filled'

    for u, v, data in H.edges(data=True):
        source_color = H.nodes[u]['color']
        data['color'] = source_color

    # Optional: scale edge width for DOT
    for u, v, data in H.edges(data=True):
        data['label'] = str(data.get('weight', 0))

    # --- Export to DOT ---
    nx.drawing.nx_pydot.write_dot(H, "graph_subgraph.dot")

    # --- Interactive PyVis view ---
    net = Network(height="800px", width="100%", directed=True)
    net.toggle_physics(False)

    # Add nodes
    for i, (node, data) in enumerate(H.nodes(data=True)):
        x, y = positions[node]
        net.add_node(node, label=data['label'], title=data['label'],
                     color=data['color'], size=25, x=x, y=y)

    # Add edges
    for u, v, data in H.edges(data=True):
        w = data.get('weight', 0)
        net.add_edge(u, v, label=str(w), title=str(w), width=max(1, w / 1000))

    # Show HTML
    net.show("graph_subgraph.html", notebook=False)




view()
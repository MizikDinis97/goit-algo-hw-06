import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

station = [
    "Central", "North", "South", "East", "West",
    "Park", "Museum", "University"
    ]

G.add_nodes_from(station)

edges = [
    ("Central", "North"),
    ("Central", "South"),
    ("Central", "East"),
    ("Central", "West"),
    ("North", "Park"),
    ("South", "Museum"),
    ("East", "University"),
    ("West", "Park"),
    ("University", "Museum")
]

G.add_edges_from(edges)


plt.figure(figsize=(8, 6))

pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=2000,
    font_size=10,
    edge_color="gray"
)

plt.title("Транспортна мережа міста (метро)")
plt.show()

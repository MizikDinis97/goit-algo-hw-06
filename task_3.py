import networkx as nx


def build_weighted_metro_graph() -> nx.Graph:
    G = nx.Graph()

    # Вершини (станції)
    stations = [
        "Central", "North", "South", "East", "West",
        "Park", "Museum", "University"
    ]
    G.add_nodes_from(stations)

    # Ребра з вагами (умовний час у хвилинах)
    weighted_edges = [
        ("Central", "North", 4),
        ("Central", "South", 6),
        ("Central", "East", 5),
        ("Central", "West", 5),
        ("North", "Park", 3),
        ("West", "Park", 4),
        ("South", "Museum", 4),
        ("East", "University", 3),
        ("University", "Museum", 2),
    ]

    for u, v, w in weighted_edges:
        G.add_edge(u, v, weight=w)

    return G


def all_pairs_dijkstra(G: nx.Graph, weight: str = "weight"):
    """
    Для кожної вершини запускаємо Дейкстру і отримуємо:
    - distances[src][dst] = найкоротша відстань
    - paths[src][dst] = найкоротший шлях (список вершин)
    """
    distances = {}
    paths = {}

    for src in G.nodes:
        dist, path = nx.single_source_dijkstra(G, source=src, weight=weight)
        distances[src] = dist
        paths[src] = path

    return distances, paths


if __name__ == "__main__":
    G = build_weighted_metro_graph()
    distances, paths = all_pairs_dijkstra(G)

    # Приклад: вивести найкоротші шляхи з "North" до всіх
    src = "North"
    print(f"Найкоротші шляхи з {src}:\n")
    for dst in sorted(G.nodes):
        if dst == src:
            continue
        d = distances[src].get(dst)
        p = paths[src].get(dst)
        print(f"{src} -> {dst}: distance={d}, path={' -> '.join(p)}")

    # Якщо треба: вивести матрицю відстаней (усі пари)
    print("\nМатриця найкоротших відстаней (усі пари):\n")
    nodes = sorted(G.nodes)
    print(" " * 12 + " ".join(f"{n:>11}" for n in nodes))
    for a in nodes:
        row = []
        for b in nodes:
            val = distances[a].get(b, float("inf"))
            row.append(f"{val:>11}")
        print(f"{a:>11} " + " ".join(row))

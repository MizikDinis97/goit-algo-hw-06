import networkx as nx
import heapq


# Побудова зваженого графа (метро)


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


# РУЧНА реалізація алгоритму Дейкстри


def dijkstra_manual(G: nx.Graph, start: str, weight: str = "weight"):
    """
    Реалізація алгоритму Дейкстри з однієї вершини.
    Повертає:
      - dist: найкоротші відстані
      - parent: попередники для відновлення шляхів
    """
    dist = {v: float("inf") for v in G.nodes}
    parent = {v: None for v in G.nodes}

    dist[start] = 0
    priority_queue = [(0, start)]  

    while priority_queue:
        current_dist, u = heapq.heappop(priority_queue)

        # Ігноруємо застарілі значення
        if current_dist > dist[u]:
            continue

        for v in G.neighbors(u):
            edge_weight = G[u][v].get(weight, 1)
            new_dist = current_dist + edge_weight

            # Релаксація
            if new_dist < dist[v]:
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(priority_queue, (new_dist, v))

    return dist, parent

# Відновлення шляху


def reconstruct_path(parent: dict, start: str, goal: str):
    path = []
    cur = goal

    while cur is not None:
        path.append(cur)
        cur = parent[cur]

    path.reverse()

    if path[0] == start:
        return path
    return None

# Дейкстра для всіх вершин (all-pairs)


def all_pairs_dijkstra_manual(G: nx.Graph, weight: str = "weight"):
    distances = {}
    paths = {}

    for src in G.nodes:
        dist, parent = dijkstra_manual(G, src, weight)
        distances[src] = dist
        paths[src] = {}

        for dst in G.nodes:
            paths[src][dst] = reconstruct_path(parent, src, dst)

    return distances, paths

# 5 Запуск і вивід результатів


if __name__ == "__main__":
    G = build_weighted_metro_graph()
    distances, paths = all_pairs_dijkstra_manual(G)

    # Найкоротші шляхи з конкретної вершини
    source = "North"
    print(f"\nНайкоротші шляхи з вершини {source}:\n")

    for target in sorted(G.nodes):
        if target == source:
            continue
        print(
            f"{source} -> {target}: "
            f"distance = {distances[source][target]}, "
            f"path = {' -> '.join(paths[source][target])}"
        )

    # Матриця найкоротших відстаней
    print("\nМатриця найкоротших відстаней (усі пари):\n")
    nodes = sorted(G.nodes)

    print(" " * 12 + " ".join(f"{n:>11}" for n in nodes))
    for a in nodes:
        row = [f"{distances[a][b]:>11}" for b in nodes]
        print(f"{a:>11} " + " ".join(row))

import networkx as nx
from collections import deque


def build_metro_graph() -> nx.Graph:
    G = nx.Graph()

    stations = [
        "Central", "North", "South", "East", "West",
        "Park", "Museum", "University"
    ]
    G.add_nodes_from(stations)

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
    return G


def bfs_path(G: nx.Graph, start: str, goal: str):
    q = deque([start])
    parent = {start: None}
    iterations = 0

    while q:
        iterations += 1
        v = q.popleft()

        if v == goal:
            break

        for nei in sorted(G.neighbors(v)):
            if nei not in parent:
                parent[nei] = v
                q.append(nei)

    if goal not in parent:
        return iterations, None

    # відновлення шляху
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    return iterations, path


def dfs_path(G: nx.Graph, start: str, goal: str):
    """
    DFS знаходить будь-який шлях; він залежить від порядку обходу сусідів.
    """
    stack = [start]
    parent = {start: None}
    iterations = 0

    while stack:
        iterations += 1
        v = stack.pop()

        if v == goal:
            break

        # Щоб DFS ішов "у глибину" у стабільному порядку:
        # додаємо сусідів у стек у зворотньому відсортованому порядку
        for nei in sorted(G.neighbors(v), reverse=True):
            if nei not in parent:
                parent[nei] = v
                stack.append(nei)

    if goal not in parent:
        return iterations, None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    return iterations, path


if __name__ == "__main__":
    G = build_metro_graph()

    start, goal = "North", "Museum"

    bfs_iters, bfs_p = bfs_path(G, start, goal)
    dfs_iters, dfs_p = dfs_path(G, start, goal)


print(f"Пошук шляху: {start} -> {goal}\n")

print("BFS:")
print("  ітерацій:", bfs_iters)
print("  шлях:", " -> ".join(bfs_p) if bfs_p else None)
print("  довжина (кількість ребер):", len(bfs_p) - 1 if bfs_p else None, "\n")
print("DFS:")
print("  ітерацій:", dfs_iters)
print("  шлях:", " -> ".join(dfs_p) if dfs_p else None)
print("  довжина (кількість ребер):", len(dfs_p) - 1 if dfs_p else None)
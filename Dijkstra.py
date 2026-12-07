
def dijkstra(graph, start, trace=False):
    if any(weight < 0 for neighbors in graph.values() for _, weight in neighbors):
        raise ValueError("Dijkstra에는 음수 가중치 간선을 사용할 수 없음.")

    d = {v: float("inf") for v in graph}
    prev = {v: None for v in graph}
    selected = set()
    order = []
    d[start] = 0

    while len(selected) < len(graph):
        u = None
        for v in graph:
            if v not in selected and (u is None or d[v] < d[u]):
                u = v

        if d[u] == float("inf"):
            break               # 남은 정점은 시작점에서 도달 불가

        selected.add(u)          # u의 최단 거리 확정
        order.append(u)
        for v, weight in graph[u]:
            if v not in selected and d[u] + weight < d[v]:
                d[v] = d[u] + weight  # 시작점부터의 누적 거리
                prev[v] = u

        if trace:
            print(f"\n{len(order)}회: {u} 선택 및 이웃 갱신 후")
            print("d   :", d)
            print("prev:", prev)

    return d, prev, order


def restore_path(prev, start, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        if current == start:
            return path[::-1]
        current = prev[current]
    return []                   # 도달 불가


if __name__ == "__main__":
    vertices = list("ABCDEFGHI")
    edges = [("A", "B", 35), ("E", "F", 82), ("E", "H", 98),
             ("G", "I", 106), ("C", "D", 117), ("F", "H", 120),
             ("B", "C", 126), ("B", "F", 150), ("F", "G", 154),
             ("C", "F", 162), ("C", "G", 220), ("A", "E", 247)]
    graph = {v: [] for v in vertices}
    for u, v, weight in edges:
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    start = "B"
    d, prev, order = dijkstra(graph, start, trace=True)
    print("\n확정 순서:", order)  # B A C F E D H G I
    print("최단 거리:", d)
    for target in graph:
        path = restore_path(prev, start, target)
        print(f"{start} -> {target}: 거리 {d[target]}, 경로 {path}")
    # A:35, B:0, C:126, D:243, E:232, F:150, G:304, H:270, I:410

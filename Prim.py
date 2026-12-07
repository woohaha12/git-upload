
def prim(graph, start, trace=False):
    d = {v: float("inf") for v in graph}
    tree = {v: None for v in graph}
    mst_vertices = set()
    order = []
    d[start] = 0

    while len(mst_vertices) < len(graph):
        u = None
        for v in graph:         # MST 밖에서 d가 가장 작은 정점 선택
            if v not in mst_vertices and (u is None or d[v] < d[u]):
                u = v

        if d[u] == float("inf"):
            raise ValueError("연결되지 않은 그래프이므로 전체 MST가 없습니다.")

        mst_vertices.add(u)
        order.append(u)
        for v, weight in graph[u]:
            if v not in mst_vertices and weight < d[v]:
                d[v] = weight   
                tree[v] = u

        if trace:
            print(f"\n{len(order)}회: {u} 선택 및 이웃 갱신 후")
            print("d   :", d)
            print("tree:", tree)

    mst = [(tree[v], v, d[v]) for v in graph if tree[v] is not None]
    return d, tree, order, mst, sum(d.values())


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

    d, tree, order, mst, total = prim(graph, "B", trace=True)
    print("\n선택 순서:", order)  # B A C D F E H G I
    print("MST 간선:", mst)
    print("전체 비용:", total)  



import heapq


def prim_heap(graph, start, trace=False):
    d = {v: float("inf") for v in graph}
    tree = {v: None for v in graph}
    visited = set()
    order = []
    d[start] = 0
    heap = [(0, start)]          # (MST와 연결하는 간선 비용, 정점)

    while heap:
        cost, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        order.append(u)

        for v, weight in graph[u]:
            if v not in visited and weight < d[v]:
                d[v] = weight
                tree[v] = u
                heapq.heappush(heap, (d[v], v))

        if trace:
            print(f"{u} 처리 후 d: {d}")
            print("tree:", tree)

    if len(visited) != len(graph):
        raise ValueError("연결되지 않은 그래프이므로 전체 MST가 없습니다.")
    mst = [(tree[v], v, d[v]) for v in graph if tree[v] is not None]
    return d, tree, order, mst, sum(d.values())


if __name__ == "__main__":

    graph = {
        "A": [("B", 100), ("C", 89), ("D", 77)],
        "B": [("A", 100), ("D", 55), ("E", 111)],
        "C": [("A", 89), ("D", 32)],
        "D": [("A", 77), ("B", 55), ("C", 32), ("E", 99)],
        "E": [("B", 111), ("D", 99)],
    }
    d, tree, order, mst, total = prim_heap(graph, "A", trace=True)
    print("\n선택 순서:", order)  # A D C B E
    print("MST 간선:", mst)
    print("전체 비용:", total)  # 263


import heapq


def dijkstra_heap(graph, start, trace=False):
    if any(weight < 0 for neighbors in graph.values() for _, weight in neighbors):
        raise ValueError("Dijkstra에는 음수 가중치 간선을 사용할 수 없습니다.")

    d = {v: float("inf") for v in graph}
    prev = {v: None for v in graph}
    order = []
    d[start] = 0
    heap = [(0, start)]          # (시작점에서의 누적 거리, 정점)

    while heap:
        distance, u = heapq.heappop(heap)
        if distance > d[u]:     
            continue
        order.append(u)

        for v, weight in graph[u]:
            candidate = d[u] + weight
            if candidate < d[v]:
                d[v] = candidate
                prev[v] = u
                heapq.heappush(heap, (d[v], v))

        if trace:
            print(f"{u} 처리 후 d: {d}")
            print("prev:", prev)

    return d, prev, order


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

    d, prev, order = dijkstra_heap(graph, "B", trace=True)
    print("\n확정 순서:", order)
    print("최단 거리:", d)
    print("이전 정점:", prev)
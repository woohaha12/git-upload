
from collections import deque


def bfs(graph, start, trace=False):
    visited = {start}
    queue = deque([start])
    order = []
    distance = {start: 0}        # 가중치 없는 그래프의 최단 간선 수
    prev = {start: None}

    while queue:
        u = queue.popleft()    
        order.append(u)

        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                distance[v] = distance[u] + 1
                prev[v] = u
                queue.append(v)

        if trace:
            print(f"{u} 처리 후 큐: {list(queue)}, 방문 순서: {order}")

    return order, distance, prev


if __name__ == "__main__":
    graph = {1: [2, 3], 2: [4, 5], 3: [4, 6],
             4: [5, 7], 5: [7], 6: [7], 7: []}
    start = 1
    order, distance, prev = bfs(graph, start, trace=True)
    print("\nBFS 순서:", order)  # [1, 2, 3, 4, 5, 6, 7]
    print("시작점에서의 간선 수:", distance)
    print("이전 정점:", prev)

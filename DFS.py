
def dfs_recursive(graph, start):
    visited = set()
    order = []

    def visit(u):
        visited.add(u)           # 재귀 호출 전에 방문 표시
        order.append(u)
        for v in graph[u]:
            if v not in visited:
                visit(v)       

    visit(start)
    return order


def dfs_stack(graph, start):
    visited = set()
    order = []
    stack = [start]

    while stack:
        u = stack.pop()         
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        
        for v in reversed(graph[u]):
            if v not in visited:
                stack.append(v)
    return order


if __name__ == "__main__":
    
    graph = {1: [2, 3], 2: [4, 5], 3: [4, 6],
             4: [5, 7], 5: [7], 6: [7], 7: []}
    start = 1
    print("재귀 DFS:", dfs_recursive(graph, start))
    print("스택 DFS:", dfs_stack(graph, start))
    # [1, 2, 4, 5, 7, 3, 6]
    

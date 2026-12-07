
class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            self.parent[rootY] = rootX


def kruskal(vertices, edges, trace=False):
    index = {vertex: i for i, vertex in enumerate(vertices)}
    ds = DisjointSet(len(vertices))
    mst = []
    total = 0

    for u, v, weight in sorted(edges, key=lambda edge: edge[2]):
        if ds.find(index[u]) != ds.find(index[v]):
            mst.append((u, v, weight))  # 실제로 선택한 간선
            total += weight
            ds.union(index[u], index[v])
            if trace:
                parents = {x: vertices[ds.parent[index[x]]] for x in vertices}
                print(f"선택 {u}-{v} ({weight}), parent: {parents}")
            if len(mst) == len(vertices) - 1:
                break
        elif trace:
            print(f"제외 {u}-{v} ({weight}): 사이클 발생")

    if vertices and len(mst) != len(vertices) - 1:
        raise ValueError("연결되지 않은 그래프이므로 전체 MST가 없습니다.")
    return mst, total


if __name__ == "__main__":
    vertices = list("ABCDEFGHI").
    edges = [("A", "B", 35), ("E", "F", 82), ("E", "H", 98),
             ("G", "I", 106), ("C", "D", 117), ("F", "H", 120),
             ("B", "C", 126), ("B", "F", 150), ("F", "G", 154),
             ("C", "F", 162), ("C", "G", 220), ("A", "E", 247)]

    mst, total = kruskal(vertices, edges, trace=True)
    print(mst)
    print(total)  # 868
  

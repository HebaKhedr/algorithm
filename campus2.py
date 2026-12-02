import heapq


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        return True


def kruskal(nodes, edges):
    uf = UnionFind(nodes)
    chosen = []
    total = 0

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if uf.union(u, v):
            chosen.append((u, v, w))
            total += w
            if len(chosen) == len(nodes) - 1:
                break

    if len(chosen) != len(nodes) - 1:
        return None, None
    return chosen, total


def prim(nodes, edges, start=None):
    adjacency = {n: [] for n in nodes}
    for u, v, w in edges:
        adjacency[u].append((w, u, v))
        adjacency[v].append((w, v, u))

    start = start if start is not None else nodes[0]
    visited = {start}
    heap = list(adjacency[start])
    heapq.heapify(heap)
    chosen = []
    total = 0

    while heap and len(visited) < len(nodes):
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        chosen.append((u, v, w))
        total += w
        for edge in adjacency[v]:
            if edge[2] not in visited:
                heapq.heappush(heap, edge)

    if len(visited) != len(nodes):
        return None, None
    return chosen, total
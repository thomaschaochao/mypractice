import sys
from collections import deque
from idlelib.debugger_r import restart_subprocess_debugger
from tokenize import group


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if x != y:
            self.parent[x] = y

def solve(loads, edges):
    # 在这里写核心逻辑
    # loads: List[int]
    # edges: List[List[int]]
    # 返回最大不均衡度，若无有效供电区返回 -1
    n = len(loads)
    if n < 2 or len(edges) == 0:
        return -1
    uf = UnionFind(n)

    for u,v in edges:
        uf.union(v, u)

    groups = {}

    for i in range(n):
        root = uf.find(i)
        if root not in groups:
            groups[root] = []
        groups[root].append(i)

    result = -1
    for nodes in groups.values():
        if len(nodes) < 2:
            continue
        max_load = max(loads[i] for i in nodes)
        min_load = min(loads[i] for i in nodes)
        imbalance = (max_load - min_load) * len(nodes)

        result = max(result, imbalance)

    return result

def main():
    n, m = map(int, sys.stdin.readline().split())

    loads = list(map(int, sys.stdin.readline().split()))

    edges = []
    for _ in range(m):
        u, v = map(int, sys.stdin.readline().split())
        edges.append([u, v])

    print(solve(loads, edges))


if __name__ == "__main__":
    main()
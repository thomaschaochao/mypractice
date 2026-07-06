import sys
from collections import deque

class UnionFind:
    def __init__(self, n):
        self.parent =
def solve(loads, edges):
    # 在这里写核心逻辑
    # loads: List[int]
    # edges: List[List[int]]
    # 返回最大不均衡度，若无有效供电区返回 -1

    return -1


def main():
    data = sys.stdin.read().strip().split()

    if not data:
        return

    idx = 0

    N = int(data[idx])
    idx += 1

    M = int(data[idx])
    idx += 1

    loads = []
    for _ in range(N):
        loads.append(int(data[idx]))
        idx += 1

    edges = []
    for _ in range(M):
        u = int(data[idx])
        v = int(data[idx + 1])
        idx += 2
        edges.append([u, v])

    ans = solve(loads, edges)

    print(ans)


if __name__ == "__main__":
    main()
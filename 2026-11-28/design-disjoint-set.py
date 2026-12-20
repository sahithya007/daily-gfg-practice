# Design Disjoint Set (Medium)
# https://www.geeksforgeeks.org/problems/disjoint-set-union-find/1
# Solved 2026-11-28 — Python 3

class MyDSU:
    # define your DSU
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != x:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root
    def unionSet(self, x: int, y: int) -> None:
        rx = self.find(x)
        ry = self.find(y)
        if rx != ry:
            self.parent[rx] = ry

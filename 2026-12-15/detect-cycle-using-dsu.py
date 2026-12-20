# Detect Cycle using DSU (Medium)
# https://www.geeksforgeeks.org/problems/detect-cycle-using-dsu/1

class Solution:
    def detectCycle(self, adj):
        parent = list(range(len(adj)))
        rank = [0] * len(adj)
        seen_edges = set()
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for u in range(len(adj)):
            for v in adj[u]:
                if u == v:
                    return True
                if u < v:
                    if (u, v) in seen_edges:
                        return True
                    seen_edges.add((u, v))
                    ru, rv = find(u), find(v)
                    if ru == rv:
                        return True
                    if rank[ru] < rank[rv]:
                        parent[ru] = rv
                    elif rank[ru] > rank[rv]:
                        parent[rv] = ru
                    else:
                        parent[rv] = ru
                        rank[ru] += 1
        return False

# Number of Connected Components
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/number-of-provinces/1
# Solved: 2026-11-16 | Status: Accepted, 1011/1011 tests | Language: Python 3

class Solution:
    def countConnected(self, V, edges):
        parent = list(range(V))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
        return len({find(i) for i in range(V)})

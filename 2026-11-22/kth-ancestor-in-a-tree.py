# Kth Ancestor in a Tree
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/kth-ancestor-in-a-tree/1
# Tests passed: 1120/1120

class Solution:
    def kthAncestor(self, root, k, node):
        path = []
        def dfs(u):
            if not u:
                return False
            path.append(u.data)
            if u.data == node:
                return True
            if dfs(u.left) or dfs(u.right):
                return True
            path.pop()
            return False
        dfs(root)
        if len(path) <= k:
            return -1
        return path[-k - 1]

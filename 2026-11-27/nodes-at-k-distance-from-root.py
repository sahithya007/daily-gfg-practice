# Nodes at K Distance from Root (Easy)
# https://www.geeksforgeeks.org/problems/k-distance-from-root/1

class Solution:
    def kdistance(self, root, k):
        res = []
        def dfs(node, d):
            if not node:
                return
            if d == k:
                res.append(node.data)
                return
            dfs(node.left, d + 1)
            dfs(node.right, d + 1)
        dfs(root, 0)
        return res

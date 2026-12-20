# Node and Ancestor Max Diff (Medium)
# https://www.geeksforgeeks.org/problems/maximum-difference-between-node-and-its-ancestor/1
# Solved 2026-12-04 — Python 3

class Solution:
    def maxDiff(self, root):
        ans = [float('-inf')]
        def dfs(node, max_anc):
            if not node:
                return
            if max_anc is not None:
                ans[0] = max(ans[0], max_anc - node.data)
            new_max = node.data if max_anc is None else max(max_anc, node.data)
            dfs(node.left, new_max)
            dfs(node.right, new_max)
        dfs(root, None)
        return ans[0]

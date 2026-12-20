# BST with Dead End (Medium)
# https://www.geeksforgeeks.org/problems/check-whether-bst-contains-dead-end/1
# Solved 2026-12-02 — Python 3

class Solution:
    def isDeadEnd(self, root):
        def dfs(node, low, high):
            if node is None:
                return False
            if node.left is None and node.right is None:
                return low == high
            return dfs(node.left, low, node.data - 1) or dfs(node.right, node.data + 1, high)
        return dfs(root, 1, float('inf'))

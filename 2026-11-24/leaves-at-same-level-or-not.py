# Leaves at Same Level or Not — Easy
# https://www.geeksforgeeks.org/problems/leaf-at-same-level/1
# Accepted 2026-11-24 (1111/1111 tests), Python 3
'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def check(self, root):
        # code here
        self.leaf_level = -1

        def dfs(node, level):
            if not node:
                return True
            if not node.left and not node.right:
                if self.leaf_level == -1:
                    self.leaf_level = level
                return level == self.leaf_level
            return dfs(node.left, level + 1) and dfs(node.right, level + 1)

        return dfs(root, 0)

# Root to Leaf Paths
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/root-to-leaf-paths/1
# Solved: 2026-11-15 | Status: Accepted, 1115/1115 tests | Language: Python 3

"""
Definition of Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""


class Solution:
    def paths(self, root):
        if root is None:
            return []
        res = []
        stack = [(root, [root.data])]
        while stack:
            node, path = stack.pop()
            if node.left is None and node.right is None:
                res.append(path)
            if node.right is not None:
                stack.append((node.right, path + [node.right.data]))
            if node.left is not None:
                stack.append((node.left, path + [node.left.data]))
        return res

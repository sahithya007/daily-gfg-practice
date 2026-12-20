# Reverse Level Order Traversal
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/reverse-level-order-traversal/1
# Solved: 2026-11-19 | Status: Accepted, 1111/1111 tests | Language: Python 3

'''
    Structure of Tree Node
    class Node:
        def __init__(self, val):
            self.data = val
            self.left = None
            self.right = None
'''

from collections import deque


class Solution:
    def reverseLevelOrder(self, root):
        if root is None:
            return []
        levels = []
        q = deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.data)
                if node.left is not None:
                    q.append(node.left)
                if node.right is not None:
                    q.append(node.right)
            levels.append(level)
        ans = []
        for level in reversed(levels):
            ans.extend(level)
        return ans

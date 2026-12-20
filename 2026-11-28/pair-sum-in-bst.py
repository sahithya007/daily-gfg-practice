# Pair Sum in BST (Medium)
# https://www.geeksforgeeks.org/problems/find-a-pair-with-given-target-in-bst/1
# Solved 2026-11-28 — Python 3

''' Binary Tree Node Structure
# Tree Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''

class Solution:
    def findTarget(self, root: 'Node', target: int) -> bool:
        seen = set()
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            if node is None:
                continue
            if (target - node.data) in seen:
                return True
            seen.add(node.data)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return False

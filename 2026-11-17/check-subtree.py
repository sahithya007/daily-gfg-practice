# Check Subtree
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/check-if-subtree/1
# Solved: 2026-11-17 | Status: Accepted, 1116/1116 tests | Language: Python 3

'''
Structure of binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def isSubTree(self, root1, root2):
        def serialize(root):
            tokens = []
            stack = [root]
            while stack:
                node = stack.pop()
                if node is None:
                    tokens.append('#')
                else:
                    tokens.append(str(node.data))
                    stack.append(node.right)
                    stack.append(node.left)
            return ',' + ','.join(tokens) + ','
        if not root2:
            return True
        if not root1:
            return False
        return serialize(root2) in serialize(root1)

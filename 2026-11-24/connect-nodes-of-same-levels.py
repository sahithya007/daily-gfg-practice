# Connect Nodes of Same Levels — Medium
# https://www.geeksforgeeks.org/problems/connect-nodes-at-same-level/1
# Accepted 2026-11-24 (225/225 tests), Python 3
from collections import deque

''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
        self.nextRight = None
'''
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        # code here
        if not root:
            return root
        q = deque([root])
        while q:
            size = len(q)
            prev = None
            for _ in range(size):
                node = q.popleft()
                if prev:
                    prev.nextRight = node
                prev = node
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            prev.nextRight = None
        return root

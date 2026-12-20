# LCA in Binary Tree
# Difficulty: Medium | Topic: Binary Tree
# GFG: https://www.geeksforgeeks.org/problems/lowest-common-ancestor-in-a-binary-tree/1
# Solved: 2026-11-14 | Status: Accepted, 1112/1112 tests | Language: Python 3

'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def lca(self, root, n1, n2):
        nodes = {root.data: root}
        parent = {root: None}
        stack = [root]
        while stack and (n1 not in nodes or n2 not in nodes):
            node = stack.pop()
            if node.left:
                parent[node.left] = node
                nodes[node.left.data] = node.left
                stack.append(node.left)
            if node.right:
                parent[node.right] = node
                nodes[node.right.data] = node.right
                stack.append(node.right)
        ancestors = set()
        cur = nodes[n1]
        while cur is not None:
            ancestors.add(cur)
            cur = parent[cur]
        cur = nodes[n2]
        while cur not in ancestors:
            cur = parent[cur]
        return cur

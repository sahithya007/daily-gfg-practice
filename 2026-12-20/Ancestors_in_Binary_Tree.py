# Ancestors in Binary Tree (Medium)
# https://www.geeksforgeeks.org/problems/ancestors-in-binary-tree/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def ancestors(self, root, target):
        stack = [(root, [])]
        while stack:
            node, path = stack.pop()
            if not node:
                continue
            if node.data == target:
                return path[::-1]
            stack.append((node.left, path + [node.data]))
            stack.append((node.right, path + [node.data]))
        return []

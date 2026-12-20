# Count BST Nodes in Range (Medium)
# https://www.geeksforgeeks.org/problems/count-bst-nodes-that-lie-in-a-given-range/1
# Solved 2026-11-30 — Python 3

class Solution:
    def getCount(self, root: 'Node', l: int, h: int) -> int:
        count = 0
        stack = [root] if root is not None else []
        while stack:
            node = stack.pop()
            if node is None:
                continue
            if l <= node.data <= h:
                count += 1
            if node.data > l:
                stack.append(node.left)
            if node.data < h:
                stack.append(node.right)
        return count

# BST Keys in Range (Easy)
# https://www.geeksforgeeks.org/problems/print-bst-elements-in-given-range/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def nodesInRange(self, root, low, high):
        ans = []
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue
            if low <= node.data <= high:
                ans.append(node.data)
            if node.data > low:
                stack.append(node.left)
            if node.data < high:
                stack.append(node.right)
        return sorted(ans)

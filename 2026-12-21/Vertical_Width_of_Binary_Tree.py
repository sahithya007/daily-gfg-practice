# Vertical Width of Binary Tree (Medium)
# https://www.geeksforgeeks.org/problems/vertical-width-of-a-binary-tree/1
class Solution:
    def verticalWidth(self, root):
        if root is None:
            return 0
        lo = hi = 0
        stack = [(root, 0)]
        while stack:
            node, hd = stack.pop()
            lo = min(lo, hd)
            hi = max(hi, hd)
            if node.left:
                stack.append((node.left, hd - 1))
            if node.right:
                stack.append((node.right, hd + 1))
        return hi - lo + 1

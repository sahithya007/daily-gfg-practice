# Normal BST to Balanced BST (Medium)
# https://www.geeksforgeeks.org/problems/normal-bst-to-balanced-bst/1
class Solution:
    def balanceBST(self, root):
        nodes = []
        stack = []
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            nodes.append(cur)
            cur = cur.right
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = nodes[mid]
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node
        return build(0, len(nodes) - 1)

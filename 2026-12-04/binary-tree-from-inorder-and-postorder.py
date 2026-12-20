# Binary Tree from Inorder and Postorder (Medium)
# https://www.geeksforgeeks.org/problems/tree-from-postorder-and-inorder/1
# Solved 2026-12-04 — Python 3

class Solution:
    def buildTree(self, inorder, postorder):
        index = {v: i for i, v in enumerate(inorder)}
        post = [len(postorder) - 1]
        def build(l, r):
            if l > r:
                return None
            val = postorder[post[0]]
            post[0] -= 1
            node = Node(val)
            mid = index[val]
            node.right = build(mid + 1, r)
            node.left = build(l, mid - 1)
            return node
        return build(0, len(inorder) - 1)

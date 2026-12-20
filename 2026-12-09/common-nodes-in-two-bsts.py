# Common Nodes in Two BSTs (Medium)
# https://www.geeksforgeeks.org/problems/print-common-nodes-in-bst/1
# Solved 2026-12-09 — Python 3

class Solution:
    def findCommon(self, r1, r2):
        def inorder(root):
            values = []
            stack = []
            cur = root
            while stack or cur:
                while cur:
                    stack.append(cur)
                    cur = cur.left
                cur = stack.pop()
                values.append(cur.data)
                cur = cur.right
            return values
        a = inorder(r1)
        b = inorder(r2)
        i = j = 0
        ans = []
        while i < len(a) and j < len(b):
            if a[i] == b[j]:
                ans.append(a[i])
                i += 1
                j += 1
            elif a[i] < b[j]:
                i += 1
            else:
                j += 1
        return ans

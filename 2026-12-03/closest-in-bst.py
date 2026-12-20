# Closest in BST (Easy)
# https://www.geeksforgeeks.org/problems/find-the-closest-element-in-bst/1
# Solved 2026-12-03 — Python 3

class Solution:
    def minDiff(self, root, k):
        ans = float('inf')
        cur = root
        while cur:
            ans = min(ans, abs(cur.data - k))
            if k < cur.data:
                cur = cur.left
            elif k > cur.data:
                cur = cur.right
            else:
                break
        return ans

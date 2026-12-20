# Maximum Non-Adjacent Nodes Sum (Medium)
# https://www.geeksforgeeks.org/problems/maximum-sum-of-non-adjacent-nodes/1
# Solved 2026-11-30 — Python 3

class Solution:
    def getMaxSum(self, root):
        if root is None:
            return 0
        dp = {}
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if node is None:
                continue
            if not visited:
                stack.append((node, True))
                if node.right is not None:
                    stack.append((node.right, False))
                if node.left is not None:
                    stack.append((node.left, False))
            else:
                left_inc, left_exc = dp.get(id(node.left), (0, 0)) if node.left is not None else (0, 0)
                right_inc, right_exc = dp.get(id(node.right), (0, 0)) if node.right is not None else (0, 0)
                inc = node.data + left_exc + right_exc
                exc = max(left_inc, left_exc) + max(right_inc, right_exc)
                dp[id(node)] = (inc, exc)
        inc, exc = dp[id(root)]
        return max(inc, exc)

# Vertical Sum (Medium)
# https://www.geeksforgeeks.org/problems/vertical-sum/1
class Solution:
    def verticalSum(self, root):
        sums = {}
        stack = [(root, 0)]
        while stack:
            node, hd = stack.pop()
            if node is None:
                continue
            sums[hd] = sums.get(hd, 0) + node.data
            stack.append((node.left, hd - 1))
            stack.append((node.right, hd + 1))
        return [sums[k] for k in sorted(sums)]

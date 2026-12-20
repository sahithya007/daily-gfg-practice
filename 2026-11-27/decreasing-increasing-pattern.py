# Decreasing Increasing Pattern (Easy)
# https://www.geeksforgeeks.org/problems/print-pattern3549/1

class Solution:
    def pattern(self, n: int) -> list:
        res = []
        x = n
        while x > 0:
            res.append(x)
            x -= 5
        res.append(x)
        if n <= 0:
            return [n]
        x += 5
        while x <= n:
            res.append(x)
            x += 5
        return res

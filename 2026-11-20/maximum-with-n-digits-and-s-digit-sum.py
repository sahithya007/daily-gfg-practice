# Maximum with n Digits and s Digit Sum
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/largest-number-possible5028/1
# Topic: Greedy, Mathematics
# Tests passed: 1111/1111

class Solution:
    def findLargest(self, n: int, s: int) -> str:
        if s > 9 * n:
            return "-1"
        if s == 0:
            return "0" if n == 1 else "-1"
        res = []
        for _ in range(n):
            d = min(9, s)
            res.append(str(d))
            s -= d
        return "".join(res)

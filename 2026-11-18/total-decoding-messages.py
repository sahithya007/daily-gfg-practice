# Total Decoding Messages
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/total-decoding-messages1235/1
# Solved: 2026-11-18 | Status: Accepted, 1125/1125 tests | Language: Python 3

class Solution:
    def countWays(self, digits):
        if not digits or digits[0] == '0':
            return 0
        prev2 = 1
        prev1 = 1
        for i in range(1, len(digits)):
            cur = 0
            if digits[i] != '0':
                cur += prev1
            two = int(digits[i - 1:i + 1])
            if 10 <= two <= 26:
                cur += prev2
            prev2, prev1 = prev1, cur
        return prev1

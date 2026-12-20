# Minimum Coins of 1, 2, 5 and 10
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/-minimum-number-of-coins4426/1
# Solved: 2026-11-23 (accepted, 1120/1120 test cases)

class Solution:
    def findMin(self, n: int) -> int:
        count = 0
        for coin in (10, 5, 2, 1):
            count += n // coin
            n %= coin
        return count

# Divide Array into Pairs with Sum Divisible by K
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/array-pair-sum-divisibility-problem3257/1
# Tests passed: 1112/1112

from collections import Counter

class Solution:
    def canPairs(self, arr, k):
        if len(arr) % 2 != 0:
            return False
        freq = Counter(x % k for x in arr)
        if freq[0] % 2 != 0:
            return False
        for r in range(1, k):
            if r > k - r:
                break
            if r == k - r:
                if freq[r] % 2 != 0:
                    return False
            elif freq[r] != freq[k - r]:
                return False
        return True

# All Pairs with Sum from 2 Arrays
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/find-all-pairs-whose-sum-is-x5808/1
# Solved: 2026-11-15 | Status: Accepted, 1113/1113 tests | Language: Python 3

from collections import Counter


class Solution:
    def allPairs(self, target, arr1, arr2):
        freq = Counter(arr2)
        res = []
        for a in sorted(arr1):
            need = target - a
            for _ in range(freq.get(need, 0)):
                res.append([a, need])
        return res

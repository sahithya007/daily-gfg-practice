# Sort in Specific Order
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/sort-in-specific-order2422/1
# Solved: 2026-11-19 | Status: Accepted, 1116/1116 tests | Language: Python 3
# Note: Problem of the Day (19 Nov 2026), solved in the evening as an extra problem beyond the day's 10.

class Solution:
    def sortIt(self, arr):
        odds = sorted((x for x in arr if x % 2 != 0), reverse=True)
        evens = sorted(x for x in arr if x % 2 == 0)
        arr[:] = odds + evens

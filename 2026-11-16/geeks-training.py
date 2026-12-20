# Geek's Training
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/geeks-training/1
# Solved: 2026-11-16 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def maximumPoints(self, mat):
        prev = mat[0][:]
        for row in mat[1:]:
            cur = [0, 0, 0]
            for j in range(3):
                cur[j] = row[j] + max(prev[k] for k in range(3) if k != j)
            prev = cur
        return max(prev)

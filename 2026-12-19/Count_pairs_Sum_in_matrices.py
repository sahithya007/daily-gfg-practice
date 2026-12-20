# Count pairs Sum in matrices (Medium)
# https://www.geeksforgeeks.org/problems/count-pairs-sum-in-matrices4332/1

class Solution:
    def countPairs(self, mat1, mat2, x):
        seen = set()
        for row in mat2:
            seen.update(row)
        return sum(1 for row in mat1 for a in row if x - a in seen)

# Fitting an Array into Another (Easy)
# https://www.geeksforgeeks.org/problems/fitting-the-array1514/1

class Solution:
    def isFit(self, a: list[int], b: list[int]) -> bool:
        return all(x <= y for x, y in zip(sorted(a), sorted(b)))

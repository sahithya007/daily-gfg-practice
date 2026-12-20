# Sort According to Another Array
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/relative-sorting4323/1
# Solved: 2026-11-23 (accepted, 1115/1115 test cases; note: the driver checks a1 in place, so a1[:] = res is required)

class Solution:
    def relativeSort(self,a1,a2):
        from collections import Counter
        freq = Counter(a1)
        res = []
        for x in a2:
            if x in freq:
                res.extend([x] * freq.pop(x))
        res.extend(sorted(freq.elements()))
        a1[:] = res
        return a1

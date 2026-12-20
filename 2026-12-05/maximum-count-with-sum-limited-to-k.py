# Maximum Count with Sum Limited to K (Easy)
# https://www.geeksforgeeks.org/problems/maximize-toys0331/1
# Solved 2026-12-05 — Python 3

class Solution:
    def toyCount(self, arr: list[int], k: int) -> int:
        arr.sort()
        count = 0
        total = 0
        for cost in arr:
            if total + cost <= k:
                total += cost
                count += 1
            else:
                break
        return count

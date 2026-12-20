# Longest Subarray with Atmost Two Distinct
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/longest-subarray-with-atmost-two-distinct-integers/1
# Solved: 2026-11-18 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def totalElements(self, arr):
        freq = {}
        left = 0
        best = 0
        for right, x in enumerate(arr):
            freq[x] = freq.get(x, 0) + 1
            while len(freq) > 2:
                freq[arr[left]] -= 1
                if freq[arr[left]] == 0:
                    del freq[arr[left]]
                left += 1
            best = max(best, right - left + 1)
        return best

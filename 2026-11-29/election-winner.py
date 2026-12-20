# Election Winner (Easy)
# https://www.geeksforgeeks.org/problems/winner-of-an-election-where-votes-are-represented-as-candidate-names-1587115621/1
# Solved 2026-11-29 — Python 3

class Solution:
    def winner(self, arr):
        freq = {}
        for name in arr:
            freq[name] = freq.get(name, 0) + 1
        best_name = None
        best_count = -1
        for name in sorted(freq.keys()):
            if freq[name] > best_count:
                best_count = freq[name]
                best_name = name
        return [best_name, best_count]

# Reaching End with Jumps (Medium)
# https://www.geeksforgeeks.org/problems/jump-game/1
# Solved 2026-12-08 — Python 3

class Solution:
    def canReach(self, arr):
        # Greedy: track the farthest index reachable so far
        max_reach = 0
        n = len(arr)
        for i in range(n):
            if i > max_reach:
                return False
            max_reach = max(max_reach, i + arr[i])
            if max_reach >= n - 1:
                return True
        return True

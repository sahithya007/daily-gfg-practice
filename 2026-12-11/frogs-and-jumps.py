# Frogs and Jumps (Easy)
# https://www.geeksforgeeks.org/problems/frogs-and-jumps--170647/1

class Solution:
    def unvisitedLeaves(self, arr, k):
        visited = bytearray(k + 1)
        for strength in set(arr):
            if strength <= 0 or strength > k:
                continue
            for leaf in range(strength, k + 1, strength):
                visited[leaf] = 1
        return k - sum(visited[1:])

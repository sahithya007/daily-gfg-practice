# Shortest Job first (Medium)
# https://www.geeksforgeeks.org/problems/shortest-job-first/1
class Solution:
    def solve(self, bt):
        bt.sort()
        waiting = 0
        total = 0
        for burst in bt:
            total += waiting
            waiting += burst
        return total // len(bt)

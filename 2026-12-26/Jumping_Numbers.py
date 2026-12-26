# Jumping Numbers (Medium)
# https://www.geeksforgeeks.org/problems/jumping-numbers3805/1
class Solution:
    def jumpingNums(self, n):
        best = 0
        queue = list(range(1, 10))
        while queue:
            cur = queue.pop(0)
            if cur > n:
                continue
            best = max(best, cur)
            last = cur % 10
            if last > 0:
                queue.append(cur * 10 + last - 1)
            if last < 9:
                queue.append(cur * 10 + last + 1)
        return best

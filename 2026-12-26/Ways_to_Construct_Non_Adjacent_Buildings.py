# Ways to Construct Non-Adjacent Buildings (Medium)
# https://www.geeksforgeeks.org/problems/count-possible-ways-to-construct-buildings5007/1
class Solution:
    def totalWays(self, n: int) -> int:
        mod = 10 ** 9 + 7
        a, b = 1, 2
        for _ in range(n):
            a, b = b, (a + b) % mod
        return (a * a) % mod

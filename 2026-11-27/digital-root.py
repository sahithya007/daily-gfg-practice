# Digital Root (Easy)
# https://www.geeksforgeeks.org/problems/digital-root/1

class Solution:
    def digitalRoot(self, n: int) -> int:
        while n >= 10:
            s = 0
            x = n
            while x:
                s += x % 10
                x //= 10
            n = s
        return n

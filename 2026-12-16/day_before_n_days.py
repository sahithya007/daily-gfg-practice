# Day Before n Days (Easy)
# https://www.geeksforgeeks.org/problems/days-before-n-days/1

class Solution:
    def nthDay(self, d: int, n: int) -> int:
        return (d - n) % 7

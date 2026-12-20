# Last Digit of a^b — Medium
# https://www.geeksforgeeks.org/problems/find-last-digit-of-ab-for-large-numbers1936/1
# Accepted 2026-11-26 (1113/1113 tests), Python 3
class Solution:
    def getLastDigit(self, a, b):
        if b == "0":
            return 1
        last = int(a[-1])
        if last in (0, 1, 5, 6):
            return last
        e = int(b[-2:]) % 4
        if e == 0:
            e = 4
        return pow(last, e, 10)

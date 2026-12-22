# Smallest with d Digits and s Sum (Medium)
# https://www.geeksforgeeks.org/problems/smallest-number5829/1
class Solution:
    def smallestNumber(self, s: int, d: int) -> str:
        if s > 9 * d:
            return "-1"
        if s == 0:
            return "0" if d == 1 else "-1"
        digits = [0] * d
        remaining = s - 1
        for i in range(d - 1, 0, -1):
            take = min(9, remaining)
            digits[i] = take
            remaining -= take
        digits[0] = remaining + 1
        return ''.join(map(str, digits))

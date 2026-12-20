# Divisibility by 8 (Easy)
# https://www.geeksforgeeks.org/problems/check-if-a-number-is-divisible-by-83957/1
# Solved 2026-12-08 — Python 3

class Solution:
    def isDivBy8(self, s):
        # A number is divisible by 8 iff its last three digits are
        return int(s[-3:]) % 8 == 0

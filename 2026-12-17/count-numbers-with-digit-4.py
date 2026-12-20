# Count Numbers with Digit 4 (Easy)
# https://www.geeksforgeeks.org/problems/count-numbers-containing-43022/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def countNumberswith4(self, n: int) -> int:
        return sum(1 for i in range(1, n + 1) if '4' in str(i))

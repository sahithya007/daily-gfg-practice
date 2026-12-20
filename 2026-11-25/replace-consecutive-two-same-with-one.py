# Replace Consecutive Two Same with One — Easy
# https://www.geeksforgeeks.org/problems/consecutive-elements2306/1
# Accepted 2026-11-25 (1111/1111 tests), Python 3
class Solution:
    def removeDuplicates(self, s):
        return ''.join(ch for i, ch in enumerate(s) if i == 0 or ch != s[i - 1])

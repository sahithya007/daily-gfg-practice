# Substring with Max Zero-One Diff (Medium)
# https://www.geeksforgeeks.org/problems/maximum-difference-of-zeros-and-ones-in-binary-string4111/1
class Solution:
    def maxSubstring(self, s):
        best = -1
        current = 0
        for ch in s:
            current += 1 if ch == '0' else -1
            best = max(best, current)
            if current < 0:
                current = 0
        return best

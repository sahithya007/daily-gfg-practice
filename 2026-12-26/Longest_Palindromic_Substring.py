# Longest Palindromic Substring (Medium)
# https://www.geeksforgeeks.org/problems/longest-palindrome-in-a-string1956/1
class Solution:
    def getLongestPal(self, s):
        best_start = 0
        best_len = 1 if s else 0
        for centre in range(len(s)):
            for left, right in ((centre, centre), (centre, centre + 1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    if right - left + 1 > best_len:
                        best_start = left
                        best_len = right - left + 1
                    left -= 1
                    right += 1
        return s[best_start:best_start + best_len]

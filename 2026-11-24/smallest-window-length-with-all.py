# Smallest Window Length with All — Medium
# https://www.geeksforgeeks.org/problems/smallest-distant-window3132/1
# Accepted 2026-11-24 (1116/1116 tests), Python 3
class Solution:
    def findSubString(self, s):
        # code here
        distinct = len(set(s))
        n = len(s)
        freq = {}
        have = 0
        ans = n
        left = 0
        for right, ch in enumerate(s):
            freq[ch] = freq.get(ch, 0) + 1
            if freq[ch] == 1:
                have += 1
            while have == distinct:
                ans = min(ans, right - left + 1)
                freq[s[left]] -= 1
                if freq[s[left]] == 0:
                    have -= 1
                left += 1
        return ans

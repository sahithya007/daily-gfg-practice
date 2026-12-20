# Same Character Frequencies with One Removal
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/check-frequencies4211/1
# Topic: Hash, Strings
# Tests passed: 1123/1123

from collections import Counter

class Solution:
    def sameFreq(self, s: str) -> bool:
        cnt = Counter(s)
        if len(set(cnt.values())) == 1:
            return True
        for ch in list(cnt.keys()):
            cnt2 = cnt.copy()
            cnt2[ch] -= 1
            if cnt2[ch] == 0:
                del cnt2[ch]
            if len(set(cnt2.values())) == 1:
                return True
        return False

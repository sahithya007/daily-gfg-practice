# Count Occurences of Anagrams (Medium)
# https://www.geeksforgeeks.org/problems/count-occurences-of-anagrams5839/1

from collections import Counter
class Solution:
    def search(self, pat, txt):
        k = len(pat)
        if k > len(txt):
            return 0
        need = Counter(pat)
        window = Counter(txt[:k])
        ans = 1 if window == need else 0
        for i in range(k, len(txt)):
            window[txt[i]] += 1
            old = txt[i - k]
            window[old] -= 1
            if window[old] == 0:
                del window[old]
            if window == need:
                ans += 1
        return ans

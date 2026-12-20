# Make Anagram with Removals (Easy)
# https://www.geeksforgeeks.org/problems/anagram-of-string/1

class Solution:
    def remAnagram(self, s1, s2):
        from collections import Counter
        c1 = Counter(s1)
        c2 = Counter(s2)
        return sum((c1 - c2).values()) + sum((c2 - c1).values())

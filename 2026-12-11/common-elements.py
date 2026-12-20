# Common Elements (Easy)
# https://www.geeksforgeeks.org/problems/common-elements5420/1

from collections import Counter

class Solution:
    def commonElements(self, a, b):
        counts_a = Counter(a)
        counts_b = Counter(b)
        result = []
        for value in sorted(counts_a.keys() & counts_b.keys()):
            result.extend([value] * min(counts_a[value], counts_b[value]))
        return result

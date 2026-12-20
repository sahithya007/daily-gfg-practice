# Distinct Pairs with Diff K (Medium)
# https://www.geeksforgeeks.org/problems/count-distinct-pairs-with-difference-k1233/1

from typing import List

class Solution:
    def countPairs(self, arr: List[int], k: int) -> int:
        from collections import Counter
        freq = Counter(arr)
        if k == 0:
            return sum(1 for c in freq.values() if c > 1)
        return sum(1 for x in freq if x + k in freq)

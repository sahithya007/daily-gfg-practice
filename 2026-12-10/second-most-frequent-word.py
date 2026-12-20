# Second Most Frequent Word (Easy)
# https://www.geeksforgeeks.org/problems/second-most-repeated-string-in-a-sequence0534/1

from collections import Counter

class Solution:
    def secFrequent(self, arr):
        frequencies = sorted(set(Counter(arr).values()), reverse=True)
        return frequencies[1] if len(frequencies) > 1 else -1

# Distinct Frequencies Check (Easy)
# https://www.geeksforgeeks.org/problems/unique-frequencies-of-not/1

from collections import Counter


class Solution:
    def isFrequencyUnique(self, arr):
        frequencies = list(Counter(arr).values())
        return len(frequencies) == len(set(frequencies))

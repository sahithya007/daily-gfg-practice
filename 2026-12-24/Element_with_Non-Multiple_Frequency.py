# Element with Non-Multiple Frequency (Easy)
# https://www.geeksforgeeks.org/problems/find-unique-element2632/1
from collections import Counter

class Solution:
    def uniqueElement(self, arr: list[int], k: int) -> int:
        for value, count in Counter(arr).items():
            if count % k != 0:
                return value
        return -1

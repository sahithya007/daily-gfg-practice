# Shuffle Integers (Medium)
# https://www.geeksforgeeks.org/problems/shuffle-integers2401/1

class Solution:
    def shuffleArray(self, arr):
        half = len(arr) // 2
        arr[:] = [x for pair in zip(arr[:half], arr[half:]) for x in pair]
        return arr

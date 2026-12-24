# Suffix Increment Updates (Easy)
# https://www.geeksforgeeks.org/problems/adding-ones3628/1
class Solution:
    def update(self, n: int, updates: list[int]) -> list[int]:
        diff = [0] * n
        for j in updates:
            diff[j] += 1
        arr = []
        running = 0
        for value in diff:
            running += value
            arr.append(running)
        return arr

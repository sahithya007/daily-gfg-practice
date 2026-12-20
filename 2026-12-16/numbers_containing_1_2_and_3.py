# Numbers Containing 1, 2 and 3 (Easy)
# https://www.geeksforgeeks.org/problems/numbers-containing-1-2-and-32555/1

class Solution:
    def filterByDigits(self, arr):
        result = [x for x in arr if set(str(x)) <= {'1', '2', '3'}]
        return result if result else [-1]

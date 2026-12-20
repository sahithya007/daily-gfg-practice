# Generate Binary Numbers (Easy)
# https://www.geeksforgeeks.org/problems/generate-binary-numbers-1587115620/1

class Solution:
    def generateBinary(self, n):
        result = ['1']
        index = 0
        while len(result) < n:
            result.append(result[index] + '0')
            if len(result) < n:
                result.append(result[index] + '1')
            index += 1
        return result[:n]

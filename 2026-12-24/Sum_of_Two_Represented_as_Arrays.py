# Sum of Two Represented as Arrays (Easy)
# https://www.geeksforgeeks.org/problems/sum-of-two-numbers-represented-as-arrays3110/1
class Solution:
    def addArrays(self, arr1: list[int], arr2: list[int]) -> list[int]:
        i = len(arr1) - 1
        j = len(arr2) - 1
        carry = 0
        result = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += arr1[i]
                i -= 1
            if j >= 0:
                total += arr2[j]
                j -= 1
            result.append(total % 10)
            carry = total // 10
        result.reverse()
        return result

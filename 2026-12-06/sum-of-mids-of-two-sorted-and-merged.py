# Sum of Mids of Two Sorted and Merged (Medium)
# https://www.geeksforgeeks.org/problems/sum-of-middle-elements-of-two-sorted-arrays2305/1
# Solved 2026-12-06 — Python 3

class Solution:
    def findMidSum(self, arr1, arr2):
        n = len(arr1)
        i = 0
        j = 0
        count = 0
        first = 0
        second = 0
        while i < n and j < n:
            if arr1[i] < arr2[j]:
                val = arr1[i]
                i += 1
            else:
                val = arr2[j]
                j += 1
            count += 1
            if count == n:
                first = val
            if count == n + 1:
                second = val
                break
        while count < n + 1 and i < n:
            val = arr1[i]
            i += 1
            count += 1
            if count == n:
                first = val
            if count == n + 1:
                second = val
        while count < n + 1 and j < n:
            val = arr2[j]
            j += 1
            count += 1
            if count == n:
                first = val
            if count == n + 1:
                second = val
        return first + second

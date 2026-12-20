# Maximum Triplet product (Medium)
# https://www.geeksforgeeks.org/problems/maximum-triplet-product--170647/1

from heapq import nlargest, nsmallest

class Solution:
    def maxTripletProduct(self, arr):
        largest = nlargest(3, arr)
        smallest = nsmallest(2, arr)
        return max(largest[0] * largest[1] * largest[2], smallest[0] * smallest[1] * largest[0])

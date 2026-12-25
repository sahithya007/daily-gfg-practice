# Triplet Family (Medium)
# https://www.geeksforgeeks.org/problems/triplet-family/1
class Solution:
    def findTriplet(self, arr):
        a = sorted(arr)
        for k in range(len(a) - 1, 1, -1):
            i, j = 0, k - 1
            while i < j:
                s = a[i] + a[j]
                if s == a[k]:
                    return True
                elif s < a[k]:
                    i += 1
                else:
                    j -= 1
        return False

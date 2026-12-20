# Replace with XOR of Adjacent (Easy)
# https://www.geeksforgeeks.org/problems/replace-with-xor-of-adjacent/1

class Solution:
    def replaceElements(self, arr):
        orig = arr[:]
        n = len(arr)
        arr[:] = [orig[0] ^ orig[1]] + [orig[i - 1] ^ orig[i + 1] for i in range(1, n - 1)] + [orig[n - 2] ^ orig[n - 1]]
        return arr

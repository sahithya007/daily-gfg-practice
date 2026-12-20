# Count Pairs Divisible By K (Medium)
# https://www.geeksforgeeks.org/problems/count-pairs-in-array-divisible-by-k/1

class Solution:
    def countKdivPairs(self, arr, k):
        freq = {}
        ans = 0
        for a in arr:
            r = a % k
            ans += freq.get((k - r) % k, 0)
            freq[r] = freq.get(r, 0) + 1
        return ans

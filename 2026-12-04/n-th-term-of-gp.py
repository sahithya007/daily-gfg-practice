# N-th Term of GP (Easy)
# https://www.geeksforgeeks.org/problems/series-gp4646/1
# Solved 2026-12-04 — Python 3

class Solution:
    def nthTerm(self, a, r, n):
        MOD = 1000000007
        return (a % MOD) * pow(r, n - 1, MOD) % MOD

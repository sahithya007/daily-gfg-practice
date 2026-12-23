# All Prime Factors in Sorted Order (Easy)
# https://www.geeksforgeeks.org/problems/prime-factorization/1
class Solution:
    def printPrimeFactorization(self, n):
        factors = []
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        if n > 1:
            factors.append(n)
        print(*factors, end="")

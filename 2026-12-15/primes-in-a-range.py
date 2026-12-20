# Primes in a Range (Medium)
# https://www.geeksforgeeks.org/problems/find-prime-numbers-in-a-range4718/1

class Solution:
    def primeRange(self, l, r):
        if r < 2:
            return []
        is_prime = [True] * (r + 1)
        is_prime[0] = is_prime[1] = False
        p = 2
        while p * p <= r:
            if is_prime[p]:
                for multiple in range(p * p, r + 1, p):
                    is_prime[multiple] = False
            p += 1
        return [n for n in range(max(l, 2), r + 1) if is_prime[n]]

# Sum of 2 Primes (Medium)
# https://www.geeksforgeeks.org/problems/sum-of-prime4751/1
# Solved 2026-12-09 — Python 3

class Solution:
    def getPrimes(self, n: int) -> list[int]:
        if n < 4:
            return [-1, -1]
        is_prime = bytearray(b'\x01') * (n + 1)
        is_prime[0:2] = b'\x00\x00'
        for i in range(2, int(n ** 0.5) + 1):
            if is_prime[i]:
                step = i
                start = i * i
                is_prime[start:n + 1:step] = b'\x00' * ((n - start) // step + 1)
        for a in range(2, n // 2 + 1):
            if is_prime[a] and is_prime[n - a]:
                return [a, n - a]
        return [-1, -1]

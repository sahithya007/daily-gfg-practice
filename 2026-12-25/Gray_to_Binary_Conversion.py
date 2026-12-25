# Gray to Binary Conversion (Medium)
# https://www.geeksforgeeks.org/problems/gray-to-binary-equivalent-1587115620/1
class Solution:
    def grayToBinary(self, n: int) -> int:
        ans = n
        while n:
            n >>= 1
            ans ^= n
        return ans

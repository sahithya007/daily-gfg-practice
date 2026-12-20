# Check Sum String (Medium)
# https://www.geeksforgeeks.org/problems/additive-sequence/1

class Solution:
    def isSumString(self, s):
        n = len(s)
        for i in range(1, n):
            for j in range(i + 1, n):
                a = int(s[:i])
                b = int(s[i:j])
                pos = j
                count = 2
                while pos < n:
                    nxt = str(a + b)
                    if not s.startswith(nxt, pos):
                        break
                    pos += len(nxt)
                    a, b = b, a + b
                    count += 1
                if pos == n and count >= 3:
                    return True
        return False

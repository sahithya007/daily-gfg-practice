# Largest Smaller on Left (Medium)
# https://www.geeksforgeeks.org/problems/smaller-on-left20360700/1

class Solution:
    def prevSmaller(self, arr):
        vals = sorted(set(arr))
        comp = {v: i + 1 for i, v in enumerate(vals)}
        bit = [0] * (len(vals) + 2)
        def add(i):
            while i < len(bit):
                bit[i] += 1
                i += i & -i
        def prefix(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
        def kth(k):
            i = 0
            step = 1 << (len(vals).bit_length())
            while step:
                nxt = i + step
                if nxt < len(bit) and bit[nxt] < k:
                    k -= bit[nxt]
                    i = nxt
                step //= 2
            return i + 1
        ans = []
        for x in arr:
            idx = comp[x]
            cnt = prefix(idx - 1)
            ans.append(vals[kth(cnt) - 1] if cnt else -1)
            add(idx)
        return ans

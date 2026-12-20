# Possible Words From Phone Digits (Medium)
# https://www.geeksforgeeks.org/problems/possible-words-from-phone-digits-1587115620/1
# Solved 2026-12-01 — Python 3

class Solution:
    def possibleWords(self, arr: list[int]) -> list[str]:
        mapping = {2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz"}
        digits = [d for d in arr if d in mapping]
        if not digits:
            return []
        res = [""]
        for d in digits:
            res = [prefix + ch for prefix in res for ch in mapping[d]]
        return res

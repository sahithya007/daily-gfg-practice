# Check Consonants and Vowels (Easy)
# https://www.geeksforgeeks.org/problems/consonants-and-vowels-check-java/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def checkString(self, s: str) -> int:
        vowels = sum(c in 'aeiou' for c in s)
        consonants = len(s) - vowels
        if vowels > consonants:
            return 1
        if vowels < consonants:
            return -1
        return 0
